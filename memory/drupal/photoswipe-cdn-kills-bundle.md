---
name: photoswipe-cdn-kills-bundle
description: photoswipe's enable_cdn loads from cdnjs and unpkg; a visitor whose VPN, DNS filter or blocker refuses those hosts gets a blank page while the requests hang, or loses every script bundled with the caption init, ajax and exo included.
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

**A host that hangs is worse than one that fails: the page never appears.** The module's
stylesheets sit in the head, and `photoswipe_always_load_non_admin` puts them on every page. A
VPN or filter that drops the request leaves the browser waiting: sisal's live pages showed
nothing after 12 seconds, with no error. The report was "your site doesn't load on Safari for
Mac or iPhone with my privacy settings", and the owner couldn't replicate it.

**Reproduce both:** in a Playwright route, abort the outside hosts, then separately never answer
them (`() => new Promise(() => {})`). Aborting alone hid the blank page for most of a day.

**Fix:** serve it locally and set `photoswipe.settings:enable_cdn` to `false`. The
`bower-asset` and `npm-asset` packages land in `vendor/`, where nothing serves them, until
composer.json has both:

- `extra.installer-types`: `["bower-asset", "npm-asset"]` (needs `oomphinc/composer-installers-extender`)
- `type:bower-asset` and `type:npm-asset` under `web/libraries/{$name}` in `installer-paths`

Then `ddev composer reinstall` both packages, and gitignore them in `web/libraries`.

Any library named outright by a bundled script has the same failure. Look for `external: true`
in a module's `libraries.yml`.
