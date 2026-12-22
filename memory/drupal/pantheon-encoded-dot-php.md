---
name: pantheon-encoded-dot-php
description: On Pantheon, a path with the dot written as %2e runs PHP files directly and poisons cached links with /index%2ephp/; ddev can't reproduce it. Fixed by a guard at the top of settings.php.
metadata:
  type: reference
---

# `%2e` in a path on Pantheon

Pantheon's nginx treats `/index%2ephp/<path>` and `/<dir>/<file>%2ephp` as requests for
that PHP file. Two consequences, both seen on every MAC site (metro, msp, mymspconnect,
mace) on 2026-10-23:

- **Any PHP file in the docroot can be run by name.** `/sites/default/settings%2ephp`
  returns 500 (settings.php executed and fataled on `DRUPAL_ROOT`); `/core/install%2ephp`
  returns 200 with "Drupal already installed" on msp and mace. Nothing leaked in the cases
  seen, but the protection that keeps visitors off internal files is bypassed. A scanner
  used exactly this on metro on 2026-10-17, spoofing `X-Forwarded-For: 127.0.0.1`.
- **Cached links get the prefix.** A request to `/index%2ephp/about-us` makes Drupal
  believe its base path is `/index.php`, so every link built for that response is
  `/index%2ephp/...`. Render-cached menus and listings keep those links and serve them to
  everyone: 127 on one metro page, link-following bots (Meta, ClaudeBot, OpenAI) and the
  client's own office then request them, and the duplicate pages answer 200 with a
  **self-canonical**, so search engines get a second copy that claims to be the real one.
  On metro that traffic was 15.3% of all request time in 11 days. Plain `/index.php/x`
  is fine — the redirect module's route normalizer 301s it.

**ddev can't reproduce it.** Locally the same request 301s, so a page that looks clean in
ddev proves nothing. Test on a Pantheon dev environment.

**Spotting it:** `curl -s https://<site>/<busy page> | grep -c 'index%2ephp'` above zero,
or `index%2ephp` in the access log's top paths. Probe the exposure with
`curl -o /dev/null -w '%{http_code}' https://<site>/sites/default/settings%2ephp` —
anything but 403/404 means PHP ran.

**Fix (proven on sisal's Pantheon dev, 2026-12-22):**
[templates/drupal/settings-encoded-php-guard.php](../../templates/drupal/settings-encoded-php-guard.php)
at the very top of `settings.php`, before any include. `/index%2ephp/x` goes to `/x` (301, or 308
for a post), and any other disguised `.php` is a 404. After it, requesting the bad addresses no
longer put bad links on the pages. Deploy, then `drush cr` and clear the edge, so links already
cached go.

- **It has to be settings.php, not a middleware.** When `settings.php` is itself the file asked
  for, Drupal never starts, so no module runs.
- **Plain `/sites/default/settings.php` ran too**, with no encoding: an empty 500 on live, and on
  dev the fatal error with the file path. The guard answers that as well.
- **It covers any encoding** (`settings.ph%70`), by comparing the path before and after decoding.
- Any script that never loads `settings.php` is outside its reach.
- For plain `.php` scanner probes, [login-wall-scanner-probes](login-wall-scanner-probes.md) has
  a separate template; the two don't overlap.
