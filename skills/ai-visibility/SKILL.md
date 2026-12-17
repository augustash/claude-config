---
name: ai-visibility
description: Track whether a client's brand shows up when buyers ask AI answer engines (ChatGPT, Google/Gemini, Copilot, Perplexity) about what they sell, at a weekly cadence, and turn the result into site and off-site changes. Use when setting up AI or "GEO/AEO" visibility tracking for a site, running a round, reading a round's report, counting the visitors AI answers send (referrers miss most of them), or deciding what to change to show up in AI answers. NOT classic rank tracking (use Search Console), and NOT a content-generation exercise — the method explicitly refuses doorway pages per market.
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# AI answer-engine visibility

**The job:** ask the engines a fixed set of buyer questions every week, score each answer the
same way, and act on what the answers cite. The runner is
[templates/ai-visibility/run.py](../../templates/ai-visibility/run.py) (stdlib Python).

## How an answer is built, and which part we can move

An AI answer draws on two things. **Trained knowledge** — what the web said about a brand when
the model was trained; moves only with new model releases, months to a year. **Live
retrieval** — for product questions the engine searches, reads the top results, and writes from
them; moves within weeks of a change. The tracker mostly measures retrieval. An ungrounded
engine (Gemini without search) is the read on trained knowledge.

What moves retrieval, roughly in order:

1. **Third-party sources.** Engines trust distributor pages, roundups, forums and datasheets over
   a maker describing itself. The cited-domains list per segment is the off-site to-do list.
2. **Crawlability.** Check first: robots.txt, Cloudflare's AI-crawler blocking (on by default
   for new zones since mid-2025), and a fetch of the homepage as OAI-SearchBot, PerplexityBot,
   ClaudeBot and GPTBot. Nothing else matters if they're blocked. A faked user agent only
   proves the origin; Cloudflare identifies real crawlers by network, so read **AI Crawl
   Control** in the dashboard for what each one is actually allowed. Its "Unsuccessful" count
   is any non-2xx — mostly 301s and 404s, not blocks — so break it down by status and path
   (Cloudflare GraphQL `httpRequestsAdaptiveGroups`, token needs Zone Analytics Read) before
   calling it a block. The 404s are the find: old document URLs that distributors and forums
   still link, which the crawlers follow to nothing.
3. **Classic SEO.** Retrieval is a search; authority still counts.
4. **Machine-readable product truth.** Product/ProductGroup schema with specs, certifications
   (`hasCertification`) and applications, mirrored in visible page text. Datasheets and
   manuals as **text-searchable PDFs** — engines cite them directly (see
   [pdf-vector-text-ocr](../../memory/seo/pdf-vector-text-ocr.md); `--skip-text` lies).
5. **Entity clarity.** Organization schema with `sameAs` (LinkedIn, Wikidata, Google Business
   Profile, distributor listings), description, founding date; one consistent brand name
   off-site. Run the branded "What is <brand>?" query first: if the engine doesn't know the
   company, that outranks everything else.

**Refuse doorway pages.** "One page per market" is the reflex every marketing playbook reaches
for, and Google penalizes it as scaled content abuse (March 2024). Mark what the product is
suitable for in the product data instead. A buyer's question about a market is answered by
the product's own data, not by a page written to rank.

**Paid placement exists around answers** (ChatGPT ads in the free tier, Google ads in AI
Overviews), not inside them. Don't sell it as buying the recommendation.

## Accounts and secrets — nothing in this package

Everything tied to a person's or client's account stays on the developer's machine:

- **API keys:** `~/.config/ai-visibility/<site>.env` (`site` from the project's
  `queries.json`), falling back to `~/.config/ai-visibility/keys.env`, or `$AI_VISIBILITY_KEYS`.
  `chmod 600`. Keys: `OPENAI_API_KEY`, `GEMINI_API_KEY`, `PERPLEXITY_API_KEY`. The runner reads
  them and never prints them. **Never ask the developer to paste a key into chat** — have them
  `open -e` the file, or use `read -s`.
- **One key per client per provider** (OpenAI projects, Perplexity API groups, a Google Cloud
  project per client) so each client's spend is separately billable. The provider's usage page
  for that key is the bill of record.
- **Testing is billed to the client monthly.** `run.py spend` writes `spend.md`: cost per
  engine per calendar month. Perplexity reports its own cost; the others are priced from dated
  rate cards (`PRICING` in run.py, or `engines.<e>.pricing` in queries.json to override, e.g.
  $0 while a key was on a free tier). A card applies from its date, so a price change never
  reprices a billed month; add a card, don't edit one. Rows from before 2026-12-11 have no
  in/out token split and show as a range, so take those months off the provider dashboards.
  Kaza (DMX, 2026-12-11).
- **No auto-recharge anywhere.** OpenAI: auto recharge off plus a project budget. Perplexity:
  auto top-up off. Google Cloud cannot hard-cap; set budget alerts.
- **Browser engines** (Copilot, logged-out ChatGPT) run in the `firefox-solo` profile, which
  persists. It runs headless, so to sign in: kill the solo Firefox, open its profile visibly
  (`firefox --no-remote --profile ~/.firefox-devtools-mcp/solo-*/firefox_devtools_mcp_profile
  <url>`), let the developer sign in, **⌘Q** (closing the window leaves the app running), then
  the next MCP call relaunches it headless with the login. A Microsoft login made through
  "Continue with Google" lands on the sign-in page again; clicking that button re-enters
  silently from the saved Google session.
- Turn off personalization in every account (ChatGPT memory and chat history, Copilot
  Settings → Personalization, Gemini Keep activity, Perplexity memory). A tracking account that
  remembers earlier brand questions biases every answer toward the brand.

## Engines

| Engine | Route | Notes |
|---|---|---|
| OpenAI | API, Responses + `web_search` | Pin a dated snapshot. One web-search answer ran ~20–40k tokens; use a mini model for weekly volume, a flagship monthly. The `*-chat-latest` aliases lag ChatGPT's real default. |
| Gemini | API | A **new free key gets zero Search-grounding quota** (429) — grounding needs billing. Ungrounded is free but the **free tier is 20 requests per day per model** — a full round needs billing; until then run one pass of ≤20 queries. It is the trained-knowledge read. `gemini-flash-latest` 429'd where the pinned model worked; older models 404 "no longer available to new users". Pin, and expect 503 "high demand" (the runner retries). |
| Perplexity | API, `sonar` | Pay-as-you-go from a free account. Pro ($20/mo) is the consumer app, not needed. Logged-out web asks you to sign up. |
| Copilot | Manual, monthly | No consumer API; the Azure "Grounding with Bing" route is a stand-in, not worth the setup. Driven from automation it throws "Verify you are human" on the first question — don't click through a bot check. The developer runs ~10 queries by hand and `ingest`s the answers. It also ignores `?q=`. |
| ChatGPT web | Browser, logged out | `chatgpt.com/?q=` answers with sources; spot-check that the API matches. |
| Google AI Overviews | SerpApi (paid, small free tier) | Direct Google from automation hits the "unusual traffic" captcha. |
| Grok, Claude, Meta AI | Browser, monthly | Low reach for B2B buyers; promote to weekly only if they diverge. |

Enterprise assistants (M365 Copilot, ChatGPT Enterprise, Gemini for Workspace) search the same
web as their consumer versions; what they add is the buyer's own files — which is where a
text-searchable datasheet earns its keep.

## The query set

Per project at `docs/seo/ai-visibility/queries.json`: `site`, `brand` (name, regex patterns,
domains), `competitors`, `engines` (pinned models), `runs`, and three segments scored
separately because different levers move them (plus an optional fourth):

- **technical** — what a qualified buyer types: specs, standards, certifications. Moved mostly
  by the site.
- **generic** — "best X for Y". Moved mostly off-site. Track it; don't chase it with pages.
- **branded** — scored for **accuracy** (`expect` / `reject` regexes), not mention: catches the
  engine confusing the brand with something else, or quoting retired products.
- **needs** (optional) — a buyer's need in their own words, specific enough to have a right
  answer: "I need a 2000 watt 12V pure sine inverter charger certified for boat use", "we're
  speccing inverters for a fleet of Type III ambulances". Tag each with `fits`, the client's
  product that should win it, so a miss points at a page. Technical queries read like a spec
  sheet; these read like the conversation a buyer has with ChatGPT, which is where the
  question now gets asked. Kaza (DMX, 2026-11-25): make them specific enough that showing up
  is the test.

**Ask each query in more than one wording.** Different buyers word the same need
differently, and an engine can answer one wording and miss another, so one fixed sentence
measures that sentence. Give each query `"variants": [...]`: other wordings of the same
premise, keeping its specifics (wattage, voltage, standard) so `expect` still holds. Vary the
voice, not the need: a fleet buyer's shorthand, an owner thinking aloud, a terse search-box
string. Run *r* asks wording *(r−1) mod n*, the query first, so with `runs: 3` and two
variants each wording is asked once a round. The rotation is fixed, not random, so every
round asks the same mix and the answer count, and the cost, don't change. Rows record the
wording asked (`query`) and its index (`phrasing`); scores aggregate by `query_id`. For a
browser engine, ask the wording that `ingest --run` will record. Kaza (DMX, 2026-11-25).

Keep queries and their variants fixed between rounds; a changed query, or a changed set of
variants, is a new series. To drop one, don't delete
it: add `"retired": "<date>"` (and a `why_retired`). It stops being asked and leaves both sides
of every comparison, so a segment's rate doesn't jump because its contents changed. Retire a
query nobody would ask ("vehicle inverter manufacturers in Minnesota" flattered the mention
rate and measured nothing). Brand patterns must exclude collisions (DMX vs the DMX512 lighting
protocol).

**A brand's former names are the brand, not a competitor.** If the client bought a product
line or renamed, give `brand` a `former` block (`name`, `patterns`, `domains`, `why`). The
report then counts *Former name*, *Either* (the brand by any name) and *Old site* apart, and
share of voice includes it. The first DMX baseline (2026-11-25) scored "Magnum/Sensata" as a
competitor: DMX bought those lines in 2025, so engines recommending Magnum in 36% of buyer
answers were recommending DMX's products, while the DMX mention rate read 2–3%. That gap is
the finding, not a rounding error: the products' reputation carried over and the new name
didn't, and the engines still cite the old domain. Before scoring a round, check every
competitor against the client's history (acquisitions, renames, distributors). After changing
patterns, `run.py rescore` re-scores every saved round, so they still compare.

When answers cite the former domain, file the move with the search indexes the engines
search: Google Search Console's **Change of address** (both domains verified as Domain
properties by DNS TXT, from any account of ours, no client login needed), and in Bing import
both from Search Console and submit the new site's sitemap. **Bing has no Site Move any more:**
it went from the console in 2024, and the API's `SubmitSiteMove` / `GetSiteMoves` now 404
like a made-up method (checked 2026-11-25). There, the path-for-path 301s are the move. Bing
matters as much as Google: ChatGPT and Copilot search through it.

**When ChatGPT keeps citing the old domain while Gemini doesn't, it's Bing.** Google takes a
Change of Address; Bing has to re-crawl each old URL to see its 301. Push the ones the answers
cite through the Webmaster API rather than its console: `BING_WEBMASTER_API_KEY` in the site's
env file (Settings → API access), then `GetUserSites`, and `SubmitUrlBatch`
(`ssl.bing.com/webmaster/api.svc/json`, 10,000 URLs a day). A www URL is accepted under the
bare-domain site. Strip `utm_` parameters first. On DMX (2026-12-14) OpenAI cited
magnum-dimensions.com in 78% of legacy answers to Gemini's 0%; 48 cited URLs were resubmitted.
To see Bingbot work through them, keep the batch as its own watch file (one `group`, `since`
the submit hour) and run `crawl.py` with a cf dir whose `CF_ZONE_ID` is the **old** domain's
zone: crawl.py reads one zone, and the site's own watch never sees these requests. Three
days after the DMX submit, Bingbot had fetched 6 of 48, all 301.

**A new API account starts on its lowest rate limit.** A full round at 6 workers hit
Perplexity's 429s on about 1 answer in 12 even with backoff. Finish it with
`run --engines <e> --redo-errors --workers 1`, which re-asks only today's failed answers
and replaces them.

## A round

```
python3 vendor/augustash/claude-config/templates/ai-visibility/run.py run    --dir docs/seo/ai-visibility
python3 vendor/augustash/claude-config/templates/ai-visibility/run.py report --dir docs/seo/ai-visibility
python3 vendor/augustash/claude-config/templates/ai-visibility/run.py spend  --dir docs/seo/ai-visibility
```

`spend` rebuilds `spend.md` from every round, so it's current after each one; at month end
the month's total is what gets billed.

`--limit 2 --runs 1` for a smoke test.

**Crawl check** — has each crawler re-read a changed page yet? Answers lag the change by one
to four weeks; the crawl that has to come first shows within days:

```
python3 vendor/augustash/claude-config/templates/ai-visibility/crawl.py --cf .cloudflare \
  --watch docs/seo/ai-visibility/watch.json --out docs/seo/ai-visibility/reports/crawl-<date>.md
```

`watch.json` lists `{path, since, note}`; add a row with every changelog entry that touches a
page. For a redirect batch, add the URLs crawlers were requesting with a shared
`group` and `since` set to the deploy hour: they report as one row, and 301 is the success. A flat report with ✓s across the row means *crawled, not chosen* — the page is the
problem. A row of dashes means *not seen yet* — wait, or push it (Bing Webmaster Tools /
IndexNow, Search Console request indexing). Cloudflare keeps ~8 days, so run it each round.
Crawlers are matched by user agent; non-Enterprise zones don't expose verified-bot identity. Browser engines: drive the query in firefox-solo, save
the answer text, then `run.py ingest --engine copilot --query-id t01 --run 1 --text-file f
--url <cited> ...` so it is scored by the same function as the API rows.

Every site or off-site change goes in `docs/seo/ai-visibility/changelog.md` with its date.
Effects lag one to four weeks (re-crawl); without the log no movement can be attributed.

**Per-page citations** — which of the site's pages the answers cite, against last round:

```
python3 vendor/augustash/claude-config/templates/ai-visibility/run.py pages --dir docs/seo/ai-visibility [--path /catalog/]
```

Counts answers citing each page once, over engines present in both rounds (a new engine
otherwise reads as growth). This is the outcome a content edit is judged on.

## Reading the report

Per segment and engine: **mention rate** (headline), **site cited**, **share of voice** (brand ÷
all brand mentions — guards against everyone rising), **accuracy** (branded), competitors named,
top cited domains. Δ is bolded only past two standard errors; at ~240 answers a segment, under
~6 points is noise. Act on a bolded move or a three-week trend, never one round.

Measure weekly; change at whatever pace the work allows — weekly changes blur attribution.
**Don't let the measuring lapse.** A change shipped with no round after it can't be graded,
and the next round can't separate it from whatever shipped later.

## Visits: the outcome the mentions are for

Mentions and citations are inputs; buyers arriving from an answer are the outcome. **Counting
by referrer misses most of them.** AI apps usually send no referrer, so the visit lands in
"direct". The arrival page is usually served from the edge cache, so the origin log never
sees it. On atrix (2026-11-25), referrer-only counting showed **14** ChatGPT visits in two
months. The real figure was **454 distinct visitors**, onto specific product pages.

What does show up:

- **`utm_source=chatgpt.com`**, which ChatGPT adds to the links it gives. Also seen:
  `utm_source=openai` and `utm_source=perplexity`. An engine that doesn't tag its links stays
  invisible; this count is a floor.
- **In GA4** (client-side, so the cache doesn't matter): Acquisition → Session source. Start
  here when the site runs it; visitors who decline consent or block trackers drop out.
- **In the origin log**, only through the background calls the cached page makes afterwards
  (`wc-ajax` fragments and similar), which carry the arrival URL as referrer. Grep the whole
  line for the UTM, take the client IP from X-Forwarded-For (see
  [log-audit](../log-audit/SKILL.md)), exclude `ChatGPT-User`/`OAI-SearchBot`, and count
  distinct IP per landing path. A grep on the request URL alone returns zero.
- **Cloudflare Web Analytics** (free, cookieless, injected at the edge): a cross-check on
  GA4's consent gap.

Report visitors per month and the top landing pages next to the mention rate. A landing page
an answer sends buyers to is one to keep crawlable and accurate first.

**An engine with reach but no visits isn't worth a crawl budget.** Meta AI sent atrix zero
visits in two months, while Meta's `meta-webindexer` made ~2,000 requests a day into cart
links that robots.txt disallows. It was blocked at Cloudflare by ASN, keeping
`facebookexternalhit` share previews. Meta AI isn't in the engine table for the same reason.

## Changing the copy

When the levers above are in place and a page is crawled but not chosen, the copy is the
problem: hand it to [content-seo-review](../content-seo-review/SKILL.md). That skill writes
its edits into this skill's `changelog.md` and `watch.json` and is judged by `run.py pages`,
so both skills share one log and one measure.

## Corrections log

- 2026-11-25 (atrix): counted AI visits by referrer and reported ChatGPT at 14 in two months.
  Its links carry `utm_source=chatgpt.com` and the arrival pages are edge-cached; counted by
  the UTM in background-call referrers it was 454 visitors. See *Visits*.
- 2026-11-23 (DMX): no round ran for four weeks after the 10-28/29 changes shipped, so none of
  them could be graded until the catch-up round. Weekly means weekly.
- 2026-10-28 (DMX): treated `ocrmypdf --skip-text` exiting clean as "already searchable"; four
  manuals had vector-outline body text and gained 8–13× extractable text under `--redo-ocr`.
- 2026-10-29 (DMX): read AI Crawl Control's "Unsuccessful" share (Bingbot ~40%) as possible
  blocking. Broken down it was 301s, exploit probes under faked crawler names (403, correct),
  and ~1,900 404s on old datasheet and manual URLs a week — the real gap, fixed by redirect.
