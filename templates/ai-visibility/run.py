#!/usr/bin/env python3
"""AI answer-engine visibility tracker. Stdlib only.

Asks a fixed query set of the answer engines, scores every answer the same way, and
reports per-segment rates against the previous round. See skills/ai-visibility/SKILL.md.

  run.py run    --dir docs/seo/ai-visibility [--engines openai,gemini] [--runs 3] [--limit N]
  run.py run    --dir ... --engines perplexity --redo-errors --workers 1   # fill a round's gaps
  run.py rescore --dir ...    # re-score saved answers after changing brand/competitor patterns
  run.py ingest --dir ... --engine copilot --query-id t01 --run 1 --text-file answer.txt [--url U ...]
  run.py report --dir ... [--file results/2026-10-28.jsonl] [--against results/2026-10-21.jsonl]
  run.py spend  --dir ... [--month 2026-12]   # monthly cost per engine, for billing the client

Keys come from $AI_VISIBILITY_KEYS, else ~/.config/ai-visibility/<site>.env (site = "site" in
queries.json), else ~/.config/ai-visibility/keys.env. KEY=value lines. One key per client per
provider, so each client's spend shows separately for billing. Keys live on the developer's
machine, never in a repo, and are never printed.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

KEYS_DIR = Path("~/.config/ai-visibility").expanduser()

# Dated rate cards, keyed by model prefix: USD per 1M input/output tokens, per billed search,
# and the monthly free-search allowance. A card applies from its date, so a price change
# never reprices a month already billed. Engines that report their own cost (Perplexity) use
# that. Override per site with engines.<e>.pricing (a list of cards) in queries.json.
# Aggregator figures, 2026-12-11 — confirm on the provider's page when you add a card.
PRICING = {
    "gpt-5.4-mini": [{"from": "2026-01-01", "in": 0.75, "out": 4.50, "search": 0.010}],
    # Grounding: 5,000 searches a month free across Gemini 3.x, then $14 per 1,000.
    "gemini-3.8-flash": [
        {"from": "2026-01-01", "in": 0.75, "out": 3.75, "search": 0.014, "free_searches": 5000},
        {"from": "2027-01-01", "in": 1.50, "out": 7.50, "search": 0.014, "free_searches": 5000}],
}


def keys_file(site):
    if os.environ.get("AI_VISIBILITY_KEYS"):
        return Path(os.environ["AI_VISIBILITY_KEYS"]).expanduser()
    per_site = KEYS_DIR / f"{site}.env"
    return per_site if site and per_site.exists() else KEYS_DIR / "keys.env"


def load_keys(site):
    keys = {}
    f = keys_file(site)
    if f.exists():
        for line in f.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                keys[k.strip()] = v.strip().strip("'\"")
    # The environment wins, so CI or a one-off run can override the file.
    for k in ("OPENAI_API_KEY", "GEMINI_API_KEY", "PERPLEXITY_API_KEY"):
        if os.environ.get(k):
            keys[k] = os.environ[k]
    return keys


def post(url, body, headers, timeout=300, attempts=4):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", **headers})
    for i in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            try:
                msg = json.load(e).get("error", {})
                msg = msg.get("message", str(msg)) if isinstance(msg, dict) else str(msg)
            except Exception:
                msg = e.reason
            # 503 "high demand" and rate limits are transient; a quota 429 is not, but
            # retrying it costs nothing and the final error still says which it was.
            if e.code in (429, 500, 502, 503) and i < attempts - 1:
                time.sleep(5 * 2 ** i)
                continue
            raise RuntimeError(f"HTTP {e.code}: {str(msg)[:200]}") from None
        except (urllib.error.URLError, TimeoutError) as e:
            if i < attempts - 1:
                time.sleep(5 * 2 ** i)
                continue
            raise RuntimeError(f"network: {e}") from None


# --- Engines. Each returns {text, urls, searches, model, tokens, tokens_in, tokens_out,
# search_calls}: tokens split in/out because they bill at different rates, and the billed
# search count, which isn't always len(searches). ---

def ask_openai(cfg, keys, q):
    # Responses API with the hosted web_search tool: the same retrieval ChatGPT search uses.
    body = {"model": cfg["model"], "input": q,
            "tools": [{"type": "web_search", "user_location": {"type": "approximate", "country": cfg.get("country", "US")}}]}
    d = post("https://api.openai.com/v1/responses", body, {"Authorization": f"Bearer {keys['OPENAI_API_KEY']}"})
    text, urls, searches, calls = "", [], [], 0
    for o in d.get("output", []):
        if o.get("type") == "web_search_call":
            calls += 1  # billed per call, query or not
            s = (o.get("action") or {}).get("query")
            if s:
                searches.append(s)
        elif o.get("type") == "message":
            for c in o.get("content", []):
                text += c.get("text", "")
                urls += [a["url"] for a in c.get("annotations", []) if a.get("type") == "url_citation"]
    u = d.get("usage") or {}
    return {"text": text, "urls": urls, "searches": searches, "model": d.get("model"),
            "tokens": u.get("total_tokens"), "tokens_in": u.get("input_tokens"),
            "tokens_out": u.get("output_tokens"), "search_calls": calls}


def ask_gemini(cfg, keys, q):
    body = {"contents": [{"parts": [{"text": q}]}]}
    if cfg.get("grounded"):
        # Google Search grounding: needs billing on the key; a free key gets a 429.
        body["tools"] = [{"google_search": {}}]
    # ⚠ The key goes in the query string. Google's newer keys (AQ.…) are refused
    # on v1beta in the x-goog-api-key header with a bare 404 and no body, while
    # ?key= works for both key formats (DMX, 2026-11-25).
    d = post(f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['model']}:generateContent"
             f"?key={keys['GEMINI_API_KEY']}", body, {})
    c = (d.get("candidates") or [{}])[0]
    text = "".join(p.get("text", "") for p in (c.get("content") or {}).get("parts", []) if not p.get("thought"))
    g = c.get("groundingMetadata") or {}
    # Grounding URLs are vertexaisearch redirects; the chunk title carries the real domain.
    urls = [ch["web"].get("title", "") for ch in g.get("groundingChunks", []) if ch.get("web")]
    u = d.get("usageMetadata") or {}
    searches = g.get("webSearchQueries", [])
    # Thinking bills as output; the grounding results fed back in bill as input.
    return {"text": text, "urls": urls, "searches": searches, "model": d.get("modelVersion"),
            "tokens": u.get("totalTokenCount"),
            "tokens_in": u.get("promptTokenCount", 0) + u.get("toolUsePromptTokenCount", 0),
            "tokens_out": u.get("candidatesTokenCount", 0) + u.get("thoughtsTokenCount", 0),
            "search_calls": len(searches)}


def ask_perplexity(cfg, keys, q):
    # Agent API (Sonar chat/completions ended 2026-09-27). Without a model it routes to a
    # third-party model, so pin perplexity/sonar; without the web_search tool Sonar
    # answers from training only.
    d = post("https://api.perplexity.ai/v1/agent",
             {"model": cfg["model"], "input": q, "tools": [{"type": "web_search"}]},
             {"Authorization": f"Bearer {keys['PERPLEXITY_API_KEY']}"})
    if d.get("error"):
        raise RuntimeError(str(d["error"])[:200])
    text, urls, searches = "", [], []
    for o in d.get("output", []):
        if o.get("type") == "search_results":
            searches += o.get("queries", [])
            urls += [r.get("url") for r in o.get("results", []) if r.get("url")]
        elif o.get("type") == "message":
            text += "".join(c.get("text", "") for c in o.get("content", []))
    u = d.get("usage") or {}
    return {"text": text, "urls": urls, "searches": searches, "model": d.get("model"),
            "tokens": u.get("total_tokens"), "tokens_in": u.get("input_tokens"),
            "tokens_out": u.get("output_tokens"), "search_calls": len(searches),
            "cost_usd": (u.get("cost") or {}).get("total_cost")}


ENGINES = {"openai": (ask_openai, "OPENAI_API_KEY"),
           "gemini": (ask_gemini, "GEMINI_API_KEY"),
           "perplexity": (ask_perplexity, "PERPLEXITY_API_KEY")}


# --- Scoring: one function for API and browser answers alike, so rounds compare. ---

def domain(u):
    u = u.strip()
    host = urlparse(u if "://" in u else "https://" + u).netloc.lower()
    return host[4:] if host.startswith("www.") else host


def first_hit(patterns, text):
    hits = [m.start() for p in patterns for m in [re.search(p, text, re.I)] if m]
    return min(hits) if hits else None


def score(cfg, query, ans):
    text = ans.get("text") or ""
    brand = cfg["brand"]
    former = brand.get("former") or {}
    order = []  # brands by first appearance; position = how early DMX is recommended
    names = [(brand["name"], brand["patterns"])] + [(c["name"], c["patterns"]) for c in cfg["competitors"]]
    if former:
        names.append((former["name"], former["patterns"]))
    for name, pats in names:
        at = first_hit(pats, text)
        if at is not None:
            order.append((at, name))
    order = [n for _, n in sorted(order)]
    domains = sorted({domain(u) for u in ans.get("urls", []) if u})
    row = {"brand_mentioned": brand["name"] in order,
           "brand_rank": order.index(brand["name"]) + 1 if brand["name"] in order else None,
           "brands": order,
           "cited_domains": domains,
           "site_cited": any(d == s or d.endswith("." + s) for d in domains for s in brand["domains"])}
    if former:
        # The brand's own products under a name it has since replaced (an acquired line, a
        # rename). Scored apart, never as a competitor: an engine recommending them is
        # recommending the client, under a name that no longer leads to the client.
        row["former_mentioned"] = former["name"] in order
        row["former_cited"] = any(d == s or d.endswith("." + s) for d in domains for s in former.get("domains", []))
    if query.get("expect") or query.get("reject"):
        exp = query.get("expect", [])
        row["accuracy"] = {"expect_hit": [p for p in exp if re.search(p, text, re.I)],
                           "expect_miss": [p for p in exp if not re.search(p, text, re.I)],
                           "reject_hit": [p for p in query.get("reject", []) if re.search(p, text, re.I)]}
        row["accurate"] = not row["accuracy"]["expect_miss"] and not row["accuracy"]["reject_hit"]
    return row


def load_cfg(d):
    cfg = json.loads((d / "queries.json").read_text())
    queries = []
    for seg, items in cfg["segments"].items():
        for q in items:
            # A retired query stays in the file for its history but is no longer asked,
            # and drops out of both sides of every comparison (see active()).
            if not q.get("retired"):
                queries.append({**q, "segment": seg})
    return cfg, queries


def phrasing(q, run):
    """The wording asked on this run: the query, then each of its `variants`, in turn.

    Buyers ask the same thing in different words, and an engine can answer one wording
    and miss another. Rotating by run number (not at random) asks every round the same
    mix, so rounds still compare like for like and the answer count doesn't change.
    """
    texts = [q["q"]] + q.get("variants", [])
    i = (run - 1) % len(texts)
    return i, texts[i]


def active(rows, queries):
    """Rows for queries still in the set, so a round compares like for like."""
    ids = {q["id"] for q in queries}
    return [r for r in rows if r.get("query_id") in ids]


def cmd_run(a):
    d = Path(a.dir)
    cfg, queries = load_cfg(d)
    keys = load_keys(cfg.get("site"))
    engines = a.engines.split(",") if a.engines else [e for e, c in cfg["engines"].items() if c.get("api")]
    usable = []
    for e in engines:
        fn, k = ENGINES.get(e, (None, None))
        if not fn:
            print(f"skip {e}: browser-only engine, record it with `ingest`", file=sys.stderr)
        elif not keys.get(k):
            print(f"skip {e}: no {k} in {keys_file(cfg.get('site'))}", file=sys.stderr)
        else:
            usable.append(e)
    if a.limit:
        queries = queries[:a.limit]
    runs = a.runs or cfg.get("runs", 3)
    jobs = [(e, q, r) for e in usable for q in queries for r in range(1, runs + 1)]
    out = d / "results" / f"{dt.date.today().isoformat()}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    kept = None
    if a.redo_errors:
        # Re-ask only today's failed answers (a rate limit, an outage) and replace them,
        # so a round ends complete instead of carrying gaps into the report.
        rows = rows_of(out) if out.exists() else []
        failed = {(r["engine"], r["query_id"], r["run"]) for r in rows if "error" in r}
        jobs = [j for j in jobs if (j[0], j[1]["id"], j[2]) in failed]
        kept = [r for r in rows if not ("error" in r and (r["engine"], r["query_id"], r["run"]) in failed)]
    print(f"{len(jobs)} answers: {len(queries)} queries x {runs} runs x {usable} -> {out}", file=sys.stderr)

    def work(job):
        e, q, r = job
        i, text = phrasing(q, r)
        base = {"date": dt.date.today().isoformat(), "engine": e, "segment": q["segment"],
                "query_id": q["id"], "query": text, "phrasing": i, "run": r, "source": "api"}
        try:
            ans = ENGINES[e][0](cfg["engines"][e], keys, text)
            return {**base, **ans, **score(cfg, q, ans)}
        except Exception as ex:
            return {**base, "error": str(ex)}

    n_err = 0
    if kept is not None:
        out.write_text("".join(json.dumps(r) + "\n" for r in kept))
    with cf.ThreadPoolExecutor(max_workers=a.workers) as pool, out.open("a") as f:
        for i, row in enumerate(pool.map(work, jobs), 1):
            f.write(json.dumps(row) + "\n")
            f.flush()
            n_err += "error" in row
            mark = "ERR " + row["error"][:60] if "error" in row else ("DMX" if row["brand_mentioned"] else "-")
            print(f"[{i}/{len(jobs)}] {row['engine']:<10} {row['query_id']:<5} r{row['run']} {mark}", file=sys.stderr)
    print(f"done, {n_err} errors", file=sys.stderr)


def cmd_rescore(a):
    """Re-score every saved answer under the current queries.json (brand, former name,
    competitors, expect/reject), so a scoring fix reaches past rounds and they still compare."""
    d = Path(a.dir)
    cfg, _ = load_cfg(d)
    every = {q["id"]: {**q, "segment": seg} for seg, items in cfg["segments"].items() for q in items}
    for f in sorted((d / "results").glob("*.jsonl")):
        rows = rows_of(f)
        for r in rows:
            if "error" not in r and r.get("query_id") in every:
                r.pop("accuracy", None); r.pop("accurate", None)
                r.update(score(cfg, every[r["query_id"]], r))
        f.write_text("".join(json.dumps(r) + "\n" for r in rows))
        print(f"rescored {f.name}: {len(rows)} rows", file=sys.stderr)


def cmd_ingest(a):
    """Score an answer read off a browser engine (Copilot, ChatGPT UI) into today's file."""
    d = Path(a.dir)
    cfg, queries = load_cfg(d)
    q = next(q for q in queries if q["id"] == a.query_id)
    i, text = phrasing(q, a.run)
    ans = {"text": Path(a.text_file).read_text(), "urls": a.url or [], "searches": [], "model": a.model, "tokens": None}
    row = {"date": dt.date.today().isoformat(), "engine": a.engine, "segment": q["segment"], "query_id": q["id"],
           "query": text, "phrasing": i, "run": a.run, "source": "browser", **ans, **score(cfg, q, ans)}
    out = d / "results" / f"{dt.date.today().isoformat()}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a") as f:
        f.write(json.dumps(row) + "\n")
    print(f"{a.engine} {q['id']} r{a.run}: {'DMX' if row['brand_mentioned'] else '-'} rank={row['brand_rank']} site_cited={row['site_cited']}")


def rows_of(path):
    return [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]


def summarize(rows, brand, former=None):
    s = defaultdict(lambda: {"n": 0, "mention": 0, "cited": 0, "brand_m": 0, "all_m": 0, "acc_n": 0, "acc": 0,
                             "former": 0, "former_cited": 0, "either": 0, "domains": Counter(), "competitors": Counter()})
    for r in rows:
        if "error" in r:
            continue
        for key in ((r["segment"], r["engine"]), (r["segment"], "ALL")):
            x = s[key]
            x["n"] += 1
            x["mention"] += r["brand_mentioned"]
            x["cited"] += r["site_cited"]
            x["all_m"] += len(r["brands"])
            x["brand_m"] += r["brand_mentioned"] + r.get("former_mentioned", False)
            x["former"] += r.get("former_mentioned", False)
            x["former_cited"] += r.get("former_cited", False)
            x["either"] += r["brand_mentioned"] or r.get("former_mentioned", False)
            x["domains"].update(r["cited_domains"])
            x["competitors"].update(b for b in r["brands"] if b not in (brand, former))
            if "accurate" in r:
                x["acc_n"] += 1
                x["acc"] += r["accurate"]
    return s


def pct(k, n):
    return k / n if n else 0.0


def noise(p1, n1, p2, n2):
    # Two standard errors of the difference: a move smaller than this is run-to-run noise.
    return 2 * math.sqrt(max(p1 * (1 - p1), 0.01) / max(n1, 1) + max(p2 * (1 - p2), 0.01) / max(n2, 1))


def cmd_report(a):
    d = Path(a.dir)
    cfg, queries = load_cfg(d)
    files = sorted((d / "results").glob("*.jsonl"))
    cur = Path(a.file) if a.file else files[-1]
    prev = Path(a.against) if a.against else next((f for f in reversed(files) if f.name < cur.name), None)
    bn, fn = cfg["brand"]["name"], (cfg["brand"].get("former") or {}).get("name")
    s = summarize(active(rows_of(cur), queries), bn, fn)
    p = summarize(active(rows_of(prev), queries), bn, fn) if prev else {}
    errs = sum("error" in r for r in rows_of(cur))
    tok, usd = Counter(), Counter()
    for r in rows_of(cur):
        if r.get("tokens"):
            tok[r["engine"]] += r["tokens"]
        if r.get("cost_usd"):
            usd[r["engine"]] += r["cost_usd"]
    lines = [f"# AI visibility — {cur.stem}", "",
             f"Compared against: {prev.stem if prev else 'nothing (baseline)'}. Errors this round: {errs}.", "",
             "Δ is marked **↑/↓** only when it beats two standard errors; anything smaller is run-to-run noise.", ""]
    if fn:
        lines += [f"*{fn}* is the brand's own line under its former name: *Former name* and *Old site* "
                  f"count it, *Either* is the brand by any name, and share of voice includes it.", ""]
    fcols = " Former name | Either | Old site |" if fn else ""
    fsep = "---|---|---|" if fn else ""
    for seg in cfg["segments"]:
        keys = sorted([k for k in s if k[0] == seg], key=lambda k: (k[1] != "ALL", k[1]))
        if not keys:
            continue
        lines += [f"## {seg}", "", f"| Engine | Answers | Mention rate | Δ |{fcols} Site cited | Share of voice | Accurate |",
                  f"|---|---|---|---|{fsep}---|---|---|"]
        for k in keys:
            x = s[k]
            m = pct(x["mention"], x["n"])
            delta = ""
            if k in p and p[k]["n"]:
                pm = pct(p[k]["mention"], p[k]["n"])
                dlt = m - pm
                sig = abs(dlt) > noise(m, x["n"], pm, p[k]["n"])
                delta = f"{dlt:+.0%}" + (" **↑**" if sig and dlt > 0 else " **↓**" if sig else "")
            acc = f"{pct(x['acc'], x['acc_n']):.0%}" if x["acc_n"] else "—"
            fv = (f" {pct(x['former'], x['n']):.0%} | {pct(x['either'], x['n']):.0%} | "
                  f"{pct(x['former_cited'], x['n']):.0%} |") if fn else ""
            lines.append(f"| {k[1]} | {x['n']} | {m:.0%} | {delta} |{fv} {pct(x['cited'], x['n']):.0%} | "
                         f"{pct(x['brand_m'], x['all_m']):.0%} | {acc} |")
        allx = s[(seg, "ALL")]
        lines += ["", "Competitors named: " + ", ".join(f"{b} {c}" for b, c in allx["competitors"].most_common(8)),
                  "", "Top cited domains: " + ", ".join(f"{dm} {c}" for dm, c in allx["domains"].most_common(12)), ""]
    lines += ["## Usage", "", "Tokens by engine (`run.py spend` prices them by month for billing): " + (", ".join(f"{e} {n:,}" for e, n in tok.items()) or "none"),
              "", "Reported cost (engines that return one): " + (", ".join(f"{e} ${c:.2f}" for e, c in usd.items()) or "none"), ""]
    report = "\n".join(lines)
    (d / "reports").mkdir(exist_ok=True)
    (d / "reports" / f"{cur.stem}.md").write_text(report + "\n")
    print(report)


def rate_card(cfg, engine, model, date):
    cards = cfg["engines"].get(engine, {}).get("pricing")
    if not cards:
        cards = next((c for pre, c in PRICING.items() if (model or "").startswith(pre)), None)
    live = [c for c in (cards or []) if c["from"] <= date]
    return max(live, key=lambda c: c["from"]) if live else None


def cmd_spend(a):
    """What the API engines cost, per calendar month, so testing can be billed to the client.

    Exact where the engine reports its cost, priced from the rate card in effect on the day
    otherwise. Rows from before tokens were split in/out can only be bracketed: all tokens at
    the input rate, then all at the output rate. The provider's dashboard for the client's
    key is the bill of record; this is the ledger to check it against.
    """
    d = Path(a.dir)
    cfg, _ = load_cfg(d)
    m = defaultdict(lambda: defaultdict(lambda: {"n": 0, "err": 0, "tok": 0, "searches": 0,
                                                 "lo": 0.0, "hi": 0.0, "basis": set(), "card": None}))
    for f in sorted((d / "results").glob("*.jsonl")):
        for r in rows_of(f):
            if r.get("source") != "api":
                continue  # browser answers cost nothing
            x = m[r["date"][:7]][r["engine"]]
            if "error" in r:
                x["err"] += 1  # a refused request isn't billed
                continue
            x["n"] += 1
            x["tok"] += r.get("tokens") or 0
            calls = r["search_calls"] if "search_calls" in r else len(r.get("searches") or [])
            x["searches"] += calls
            card = rate_card(cfg, r["engine"], r.get("model"), r["date"])
            x["card"] = x["card"] or card
            if r.get("cost_usd") is not None:
                x["lo"] += r["cost_usd"]; x["hi"] += r["cost_usd"]; x["basis"].add("reported")
            elif not card:
                x["basis"].add("no rate card")
            elif r.get("tokens_in") is not None:
                c = (r["tokens_in"] * card["in"] + r["tokens_out"] * card["out"]) / 1e6
                x["lo"] += c; x["hi"] += c; x["basis"].add("priced")
            else:
                # The saved answer is output at the least (~4 chars a token); the rest could be
                # input or unseen reasoning, so it brackets between the two rates.
                t = r.get("tokens") or 0
                seen = min(t, len(r.get("text") or "") // 4)
                x["lo"] += (seen * card["out"] + (t - seen) * card["in"]) / 1e6
                x["hi"] += t * card["out"] / 1e6
                x["basis"].add("bracketed")
    lines = ["# AI visibility — testing spend", "",
             f"Generated {dt.date.today().isoformat()} by `run.py spend`. Bill of record: each provider's "
             "usage page for this client's key. *Bracketed* rows predate the in/out token split.", ""]
    for month in sorted(m, reverse=True):
        if a.month and month != a.month:
            continue
        lines += [f"## {month}", "", "| Engine | Answers | Refused | Tokens | Searches | Cost | Basis |",
                  "|---|---|---|---|---|---|---|"]
        lo_t = hi_t = 0.0
        for e, x in sorted(m[month].items()):
            card = x["card"]
            if card and "reported" not in x["basis"]:
                # The free allowance is monthly, so searches are priced on the month's total.
                s = max(0, x["searches"] - card.get("free_searches", 0)) * card.get("search", 0)
                x["lo"] += s; x["hi"] += s
            lo_t += x["lo"]; hi_t += x["hi"]
            cost = f"${x['lo']:.2f}" if abs(x["hi"] - x["lo"]) < .005 else f"${x['lo']:.2f}–{x['hi']:.2f}"
            lines.append(f"| {e} | {x['n']} | {x['err']} | {x['tok']:,} | {x['searches']} | {cost} | "
                         f"{', '.join(sorted(x['basis'])) or '—'} |")
        tot = f"${lo_t:.2f}" if abs(hi_t - lo_t) < .005 else f"${lo_t:.2f}–{hi_t:.2f}"
        lines += [f"| **Total** | | | | | **{tot}** | |", ""]
    out = "\n".join(lines)
    if not a.month:
        (d / "spend.md").write_text(out + "\n")
    print(out)


def page_key(u, site_domains):
    """Normalise a cited URL to a site path, or None if it isn't ours."""
    pu = urllib.parse.urlsplit(u)
    host = (pu.hostname or "").lower()
    if not any(host == d or host.endswith("." + d) for d in site_domains):
        return None
    return urllib.parse.unquote(pu.path).rstrip("/") or "/"


def page_counts(rows, site_domains, engines):
    """Answers citing each site path, counted once per answer, over the given engines."""
    hits, queries, n = Counter(), defaultdict(set), 0
    for r in rows:
        if "error" in r or r["engine"] not in engines:
            continue
        n += 1
        for path in {page_key(u, site_domains) for u in r.get("urls", []) if u} - {None}:
            hits[path] += 1
            queries[path].add(r["query_id"])
    return hits, queries, n


def cmd_pages(a):
    """Per-page citations, this round against the last: the outcome a content edit is judged on."""
    d = Path(a.dir)
    cfg, queries = load_cfg(d)
    files = sorted((d / "results").glob("*.jsonl"))
    cur = Path(a.file) if a.file else files[-1]
    prev = Path(a.against) if a.against else next((f for f in reversed(files) if f.name < cur.name), None)
    cr, pr = active(rows_of(cur), queries), active(rows_of(prev), queries) if prev else []
    # Only engines answered in both rounds, or a newly added engine reads as growth.
    engines = {r["engine"] for r in cr if "error" not in r}
    if pr:
        engines &= {r["engine"] for r in pr if "error" not in r}
    doms = cfg["brand"]["domains"]
    ch, cq, cn = page_counts(cr, doms, engines)
    ph, _, pn = page_counts(pr, doms, engines)
    paths = sorted(set(ch) | set(ph), key=lambda k: (-ch[k], -ph[k], k))
    if a.path:
        paths = [k for k in paths if any(f in k for f in a.path)]
    lines = [f"# Cited pages — {cur.stem}", "",
             f"Against: {prev.stem if prev else 'nothing (baseline)'}. Engines compared: {', '.join(sorted(engines))}. "
             f"Answers: {cn} now, {pn} then. A count is answers citing the page at least once.", "",
             "| Page | Now | Then | Δ | Queries citing it |", "|---|---|---|---|---|"]
    for k in paths[: a.top]:
        c, p = pct(ch[k], cn), pct(ph[k], pn)
        sig = pn and abs(c - p) > noise(c, cn, p, pn)
        dl = f"{ch[k] - round(ph[k] * cn / pn) if pn else ch[k]:+d}" + (" **↑**" if sig and c > p else " **↓**" if sig else "")
        lines.append(f"| {k} | {ch[k]} | {ph[k]} | {dl} | {', '.join(sorted(cq[k])) or '—'} |")
    out = "\n".join(lines)
    (d / "reports").mkdir(exist_ok=True)
    (d / "reports" / f"pages-{cur.stem}.md").write_text(out + "\n")
    print(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--dir", required=True)
    r.add_argument("--engines")
    r.add_argument("--runs", type=int)
    r.add_argument("--limit", type=int, help="first N queries only, for a smoke test")
    r.add_argument("--workers", type=int, default=6,
                   help="parallel requests; a new account's rate limit may need 1-2")
    r.add_argument("--redo-errors", action="store_true",
                   help="re-ask only today's failed answers and replace them")
    rs = sub.add_parser("rescore")
    rs.add_argument("--dir", required=True)
    i = sub.add_parser("ingest")
    i.add_argument("--dir", required=True)
    i.add_argument("--engine", required=True)
    i.add_argument("--query-id", required=True)
    i.add_argument("--run", type=int, default=1)
    i.add_argument("--text-file", required=True)
    i.add_argument("--url", action="append")
    i.add_argument("--model")
    p = sub.add_parser("report")
    p.add_argument("--dir", required=True)
    p.add_argument("--file")
    p.add_argument("--against")
    g = sub.add_parser("pages", help="citations per site page, against the previous round")
    g.add_argument("--dir", required=True)
    g.add_argument("--file")
    g.add_argument("--against")
    g.add_argument("--path", action="append", help="only paths containing this (repeatable)")
    g.add_argument("--top", type=int, default=40)
    sp = sub.add_parser("spend", help="monthly API cost per engine, for billing the client")
    sp.add_argument("--dir", required=True)
    sp.add_argument("--month", help="YYYY-MM: print just that month (spend.md is left alone)")
    a = ap.parse_args()
    {"run": cmd_run, "rescore": cmd_rescore, "ingest": cmd_ingest, "report": cmd_report, "pages": cmd_pages,
     "spend": cmd_spend}[a.cmd](a)


if __name__ == "__main__":
    main()
