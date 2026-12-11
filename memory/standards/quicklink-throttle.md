---
name: quicklink-throttle
description: Standard — every site running drupal/quicklink caps its prefetching at 2 at a time and 10 per page, and never prefetches pager links.
metadata:
  type: project
---

# Standard: quicklink throttle

The baseline for every Drupal site with `drupal/quicklink` enabled:

| Config | Value | Default |
|---|---|---|
| `quicklink.settings:concurrency_throttle_limit` | `2` | `0` (unlimited) |
| `quicklink.settings:total_request_limit` | `10` | `0` (unlimited) |
| `quicklink.settings:url_patterns_to_ignore` | includes `page=` | empty |

**Why:** at the defaults, one anonymous visitor on a listing prefetches every link in view at
once, card pages and pager pages alike. Each one is an uncached Drupal render, landing on a
Pantheon pool that may have only 6 workers. On mhs (2026-12-07) these bursts caused 8 of the 9
max_children hits left after the crawlers were blocked. 41 of our sites had the defaults. Kaza
made it the standard the same day. The diagnosis and the local-testing trap are in
[[quicklink-unthrottled-prefetch]].

**How to apply:** site-update applies it each round, on every plan (see [[how-they-work]]).
Skip any site that doesn't have the module enabled.

```bash
ddev drush pm:list --status=enabled --filter=quicklink --format=list   # empty: skip
ddev drush cget quicklink.settings --include-overridden | grep -E 'limit|url_patterns'
ddev drush cset -y quicklink.settings concurrency_throttle_limit 2
ddev drush cset -y quicklink.settings total_request_limit 10
```

`url_patterns_to_ignore` is one pattern per line, so **add `page=` to what's already there**
rather than replacing it. A `cset` of just `page=` wipes the site's own patterns. Edit the
exported `quicklink.settings.yml`, then `cim`. If the site has other uncacheable link families
in view on its listings (facet or sort query strings), add those as well. Then `ddev drush
cex -y`.
