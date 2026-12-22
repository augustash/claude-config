---
name: quicklink-unthrottled-prefetch
description: drupal/quicklink at its defaults prefetches every in-view link at once, so one anonymous visitor on a listing fires 13-30 uncached renders into a small Pantheon pool; throttle it and skip pager links
type: reference
---

# Quicklink at its defaults is a burst of renders per visitor

`drupal/quicklink` ships with `total_request_limit: 0` and `concurrency_throttle_limit: 0`,
both meaning unlimited. Two seconds after an anonymous page goes idle it prefetches **every
link in the viewport, all at once**. On a listing page that's every card plus the pager. Each
prefetch is a full Drupal render, and filtered or paged listings rarely sit in any cache. A
Pantheon appserver may run only 6 PHP workers, so one real visitor fills the pool.

**How it shows up.** `max_children` hits that persist after the bots are blocked. The slow
requests arrive in a burst from one client, often a human who came in from Google: 6–30
requests inside ~3 seconds, all with the listing as referer, for pages 1–N of the pager plus
the visible detail pages. Nobody clicks that fast, and no crawler sends a referer that
consistently. On mhs (2026-12-07), after two Cloudflare rules removed the crawlers, 8 of the 9
remaining saturation events were quicklink bursts off `/art`. Those bursts were only about 6% of
page requests, so a volume table hides them. The damage comes from concurrency, not total load.

**Fix: keep it and limit it** (now the standard, [quicklink-throttle](../standards/quicklink-throttle.md)):

```yaml
url_patterns_to_ignore: page=      # pager links: the costliest renders, the least clicked
total_request_limit: 10            # per page view
concurrency_throttle_limit: 2      # never more than 2 at once
```

**The config doesn't hold without the patch** (`patches/quicklink-listen-once-per-page.patch`):
the module starts a new listener, with its own limits, on every ajax attach. See the standard.

On sisal (2026-12-22) this shape was 52 of 83 `max_children` hits in ten days, and one Mac
Safari visitor filled all three appservers at once. WebKit has no link prefetch, so Quicklink
falls back to `fetch()` there. A client report of "the site doesn't load" can be this.

`url_patterns_to_ignore` is one pattern per line, matched as a substring of the full URL
(`uri.includes(pattern)` in `quicklink_init.js`). Add a site's other uncacheable families there
too, such as facet or sort query strings.

**Testing it locally.** Quicklink doesn't load for any visitor with a session
(`no_load_when_session`, on by default), and that includes an anonymous session left behind
by a status message or a logout redirect. A browser profile that has touched the site will
show no prefetching at all, which looks like the fix working. Check that the values reach
`drupalSettings.quicklink` with a cookieless `curl`. The seam we own is the
number at once: hold each prefetch open in a Playwright route and count the overlap, as sisal's
`tests/ui/prefetch-limit.spec.js` does. A `settings.local.php` that sets `prefetch_only_paths`
makes any local count meaningless, so the test blanks it.

Audit any site that has it: `grep drupal/quicklink composer.json`. Bursts like these also
show in the [log-audit](../../skills/log-audit/SKILL.md) sweep once the crawler traffic is out
of the way. Related: [autocomplete-per-keystroke](autocomplete-per-keystroke.md), the same
shape of problem (browser-driven requests that no cache absorbs).
