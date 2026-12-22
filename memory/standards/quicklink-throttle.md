---
name: quicklink-throttle
description: Standard — every site running drupal/quicklink caps its prefetching at 2 at a time and 10 per page, carries the listen-once patch that makes the cap hold, and never prefetches pager or account links.
metadata:
  type: project
---

# Standard: quicklink throttle

The baseline for every Drupal site with `drupal/quicklink` enabled:

| Config | Value | Default |
|---|---|---|
| `quicklink.settings:concurrency_throttle_limit` | `2` | `0` (unlimited) |
| `quicklink.settings:total_request_limit` | `10` | `0` (unlimited) |
| `quicklink.settings:url_patterns_to_ignore` | includes `page=`, `/user/` | empty |
| `patches/quicklink-listen-once-per-page.patch` | applied to `drupal/quicklink` | not applied |

**Why:** at the defaults, one anonymous visitor on a listing prefetches every link in view at
once, card pages and pager pages alike. Each one is an uncached Drupal render, landing on a
Pantheon pool that may have only 6 workers. On mhs (2026-12-07) these bursts caused 8 of the 9
max_children hits left after the crawlers were blocked. 41 of our sites had the defaults. Kaza
made it the standard the same day. The diagnosis and the local-testing trap are in
[[quicklink-unthrottled-prefetch]].

**The config alone leaks; the patch is part of the standard.** The module calls `listen()` on
every Drupal attach, and each call carries its own limit and throttle. exo re-attaches the
body and every ajax load attaches again, so a sisal list with the config set still ran 6 at
once and 23 in all (2026-12-22). With the patch, one listener per page: 2 at once. Links
that arrive by ajax are then not prefetched, which is fine.

**The throttle is the limit that protects PHP.** The library checks `total_request_limit` as
links queue, so every link in view at the start gets through: 14 on a desktop menu page with
the limit at 10. Don't chase that number or assert it in a test.

**Closed dropdowns count as in view.** A menu hidden with `visibility` or `opacity` still has a
box in the viewport, so every link in it is prefetched on every page. On wac (2026-12-22) that
was 40 of the 46 links in view on the home page; excluding them took it from 44 prefetches on
load to 6. Put the site's submenu links in `ignore_selectors` (wac: `.navigation.main .level-1 a`).
It's matched with `elem.matches()`, so the selector has to end at the link itself.

**How to apply:** site-update applies it each round, on every plan (see [[how-they-work]]).
Skip any site that doesn't have the module enabled.

```bash
ddev drush pm:list --status=enabled --filter=quicklink --format=list   # empty: skip
ddev drush cget quicklink.settings --include-overridden | grep -E 'limit|url_patterns'
ddev drush cset -y quicklink.settings concurrency_throttle_limit 2
ddev drush cset -y quicklink.settings total_request_limit 10
```

Copy the patch from `vendor/augustash/claude-config/patches/` into the site's `patches/`,
list it under `drupal/quicklink` in composer.json, and `ddev composer reinstall
drupal/quicklink`. Check it landed: `grep 'context !== document'
web/modules/contrib/quicklink/js/quicklink_init.js`.

`url_patterns_to_ignore` is one pattern per line, so **add `page=` and `/user/` to what's already there**
rather than replacing it. `/user/` matters twice over where Cloudflare challenges registration: each
prefetch of `/user/register` is a challenge nobody sees (about 6,000 a week on sisal, from
Safari alone). Add the site's own path to the account page if it has one. A `cset` of just `page=` wipes the site's own patterns. Edit the
exported `quicklink.settings.yml`, then `cim`. If the site has other uncacheable link families
in view on its listings (facet or sort query strings), add those as well. Then `ddev drush
cex -y`.
