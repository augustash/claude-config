---
name: photoswipe-cdn-kills-bundle
description: photoswipe's enable_cdn loads from cdnjs and unpkg; a visitor whose VPN, DNS filter or blocker refuses those hosts loses every script bundled with the caption init, ajax and exo included.
metadata:
  type: reference
---

# PhotoSwipe from a CDN can take the whole page's JS down

`photoswipe_dynamic_caption.init.js` ends in `})(Drupal, PhotoSwipeDynamicCaption)`. If unpkg
didn't answer, that name is undefined and the line throws. Drupal aggregates the file with
whatever sits beside it, so the rest of that bundle never runs. On sisal it came first in a
130 KB bundle holding Drupal's ajax and exo: the product page looked right, and the price never
moved (2026-12-22). Nothing reaches the server logs. Reports come in as "broken on Safari with
privacy settings"; blocking trackers or storage alone didn't reproduce it.

**Reproduce:** abort every request to another host in Playwright, then use the page.

**Fix:** serve it locally and set `photoswipe.settings:enable_cdn` to `false`. The
`bower-asset` and `npm-asset` packages land in `vendor/`, where nothing serves them, until
composer.json has both:

- `extra.installer-types`: `["bower-asset", "npm-asset"]` (needs `oomphinc/composer-installers-extender`)
- `type:bower-asset` and `type:npm-asset` under `web/libraries/{$name}` in `installer-paths`

Then `ddev composer reinstall` both packages, and gitignore them in `web/libraries`.

Any library named outright by a bundled script has the same failure. Look for `external: true`
in a module's `libraries.yml`.
