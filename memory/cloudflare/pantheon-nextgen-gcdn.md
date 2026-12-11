---
name: Pantheon's next-gen GCDN is Cloudflare, with bot protection on by default
description: Pantheon is replacing its Fastly-based GCDN with a Cloudflare-based edge that challenges bots by default; what changes for integrations and for our own Cloudflare zones in front (O2O).
metadata:
  type: reference
---

Pantheon's "next-generation GCDN" **replaces** the Fastly edge. It is not a layer added in
front of it. The docs call it "powered by Cloudflare", and the check that a migration worked
is that the Fastly headers are gone: no `x-served-by: cache-…`, `x-cache`, `x-timer`, and no
varnish in `via`. Caching carries over unchanged, and surrogate-key purge still works, so
Pantheon Advanced Page Cache tags keep working. Source: https://docs.pantheon.io/guides/nextgen-gcdn
(+ `/setup`, `/faq`, `/o2o`), last reviewed 2026-11-16.

**Rollout.** Each domain moves when its DNS is pointed at the new edge. Until then it keeps
serving from the old CDN. New sites have been provisioned on the new edge since 2026-09-10.
Existing sites move via the dashboard or `terminus gcdn:upgrade` (Terminus ≥ 4.1.9). Pantheon
opens a ticket for AGCDN sites by 2026-12-15, so don't self-upgrade those. Unsupported:
CNAMEs to `*.pantheonsite.io`, and Azure Front Door in front.

## Bot protection is the part that bites

It is on for every migrated site, at no cost, and there is no dashboard switch. Traffic is
scored, suspected bots get a Cloudflare managed challenge (`cf-mitigated: challenge`), and
verified crawlers pass. A server-side client can't solve a challenge. So once a domain moves,
anything automated that isn't a verified bot can start failing quietly: uptime monitors,
feed importers, API clients, vendor webhooks, external cron (cf. [[geo-rule-blocks-cron-job-org]]).

There are two ways to let those through, both set with Terminus:

- **Bypass token:** `terminus gcdn:bot-bypass <site>`, sent in the `x-pantheon-bot-bypass`
  request header. Tokens are valid for 6 months and a new one is issued monthly, so
  integrations need a rotation plan. A *wrong* token gets a 403 on every request. A missing
  token just gets normal scoring.
- **User-Agent bypass:** exact, case-sensitive matches, up to 8 per domain. A browser-looking
  UA is refused unless you pass `--allow-browser-ua`.

Neither one bypasses Pantheon's WAF, rate limits or targeted protections.

**It is one filter for every Pantheon site, and we can't tune it.** There is no zone, no rule,
no sensitivity setting and no event log. The bypasses only let traffic through; we can't
tighten anything. So it is a baseline. It doesn't replace our own mitigation: it can't know a
site's expensive paths (facet crawls, autocomplete, login), and it gives us nothing to verify
against. Our own zone, now via O2O below, stays where we control mitigation. Two consequences:

- A **visitor** false positive can be challenged (corporate VPNs, Azure Virtual Desktop, shared
  office IPs), and neither bypass helps a browser directly. A browser can't send a custom
  header, and a forced browser-UA bypass exempts every bot spoofing that UA. **With our zone
  in front, it can be fixed:** a Transform Rule adds `x-pantheon-bot-bypass` for the traffic we
  choose (an IP, an ASN, a cookie) or for everything that passes our rules. That makes our zone
  the tuning knob for Pantheon's filter. Two caveats. Confirm on the first migrated site that
  O2O carries the added header through. And a stale or wrong token in that rule 403s every
  request it touches, which is the whole site if it applies to all traffic. Tokens expire at
  6 months, so rotation belongs in the round. With no zone in front, there is no fix.
- A block that leaves **no trace in the origin log** points at this layer. On a site with no
  zone, nobody sees it until the client calls. When a site migrates, check its machine traffic
  (monitors, imports, webhooks, cron) before calling the move done.

## Our Cloudflare zones stay in front, via O2O

Keeping a client's orange-clouded zone in front is supported as Cloudflare
**Orange-to-Orange** (O2O), with Pantheon as the Cloudflare-for-SaaS origin. Get the records
from `terminus gcdn:o2o`:

- traffic: proxied CNAME `<host>` → `fe.<zone>.edge.pantheon.io` (replaces the Pantheon A/AAAA
  records; Cloudflare flattens it at the apex)
- ownership: TXT `_cf-custom-hostname.<host>`
- certificate: CNAME `_acme-challenge.<host>` → a `dcv.cloudflare.com` target, **grey-clouded**

What that changes:

- **Two rule layers.** Our zone's rules run first, then Pantheon's bot scoring, WAF and rate
  limits. Traffic our zone allows can still be challenged by Pantheon, so an integration can
  need a bypass token even when our rules exempt it.
- **Origin cert.** Pantheon's cert is now issued by Cloudflare through the delegated
  `_acme-challenge` CNAME, not by HTTP-01 through our proxy. That should end the
  "renewal stops behind the proxy" risk in [[proxying-pantheon-ssl-mode]] and take Pantheon out
  of the at-risk list in [[waf-blocks-acme-renewal]]. Unverified until we see one migrated
  site renew. Record the outcome here.
- **Loopback.** [[pantheon-loopback-through-cloudflare]] was observed on the Fastly edge.
  Re-check the path of the site's own calls back to itself on the first migrated site, before
  trusting a cloud-ASN rule.
- **Telling layers apart.** `cf-ray`/`cf-cache-status` don't prove *our* zone is in the path,
  because Pantheon's edge sends them too. Decide from DNS (see [[proxying-pantheon-ssl-mode]]).
