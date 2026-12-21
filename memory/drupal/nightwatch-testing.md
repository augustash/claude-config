---
name: Drupal Nightwatch testing setup
description: Running Drupal Nightwatch tests against DDEV with selenium-standalone-chrome — add-on, patch, yarn install, tag-scoped runs.
type: reference
---

## One-time setup per project

1. **Selenium container** — on an `augustash/ddev-drupal` project it is already scaffolded, but
   behind a compose profile since 1.1.65, so a plain `ddev start` leaves it off (an idle Chrome
   per project was costing memory nobody used). Bring it up before a run:
   ```
   ddev start --profiles=selenium
   ```
   Without ddev-drupal, install the add-on: `ddev add-on get ddev/ddev-selenium-standalone-chrome`.
   Either way `.ddev/config.selenium-standalone-chrome.yaml` wires the `DRUPAL_TEST_WEBDRIVER_*`
   env vars for Nightwatch to reach the container, and they stay set with the container off.
   No `.env` edit needed — env vars are injected at the container level.

2. **Nightwatch W3C patch — Drupal 10 ONLY. Do not add on Drupal 11.**

   [#3421202](https://www.drupal.org/project/drupal/issues/3421202) landed in core. Verified in 11.4.4: `core/tests/Drupal/Nightwatch/nightwatch.conf.js` already sets `'goog:chromeOptions': { w3c: !!process.env.DRUPAL_TEST_WEBDRIVER_W3C }`. On D11 the patch no longer applies, and with `composer-exit-on-patch-failure: true` it aborts the whole `composer update` — so drop it from `composer.json` as part of any D10→D11 upgrade.

   On **Drupal 10.x** it is still required: core Nightwatch there does not handle the W3C webdriver mode selenium-standalone-chrome uses, so `sendKeys(ENTER)` and similar fail without it.

   A vetted copy lives at `vendor/augustash/claude-config/patches/3421202-nightwatch-w3c-backport.patch`. On D10, copy it into the project's `patches/` dir and add to composer.json:
   ```json
   "patches": {
     "drupal/core": {
       "Nightwatch W3C webdriver support (backport of #3421202).": "patches/3421202-nightwatch-w3c-backport.patch"
     }
   }
   ```
   Then `ddev composer install` to apply. If the project doesn't have `cweagans/composer-patches` yet, add that first (see existing drupal projects' composer.json for the full plugin wiring — `enable-patching`, `composer-exit-on-patch-failure`, allow-plugins entry).

3. **Yarn deps** — core's Nightwatch uses yarn:
   ```
   ddev exec 'cd /var/www/html/web/core && yarn install'
   ```
   **Drupal 11 only:** D11 core pins `yarn@4.x` via the `packageManager` field in `web/core/package.json`, which requires Corepack. The container's global Yarn 1 refuses with a `"packageManager" … the current global version of Yarn is 1.x` error. Enable Corepack first (one-time per container), then install:
   ```
   ddev exec 'corepack enable && cd /var/www/html/web/core && yarn install'
   ```
   D10 ships Yarn 1, so the plain `yarn install` above works there — this Corepack step is D11-specific.

4. **`drupal/core-dev`** — Nightwatch also depends on `drupal/core-dev` being installed (see `drupal/phpunit-testing.md` for the install-with-pinned-major-minor recipe). Projects typically don't ship with it.

## Running tests

From the host:
```
# Everything in a module's tree
ddev exec 'cd /var/www/html/web/core && yarn test:nightwatch /var/www/html/web/modules/custom/my_module/tests/'

# Scoped by @tags (preferred — faster, and you already tag your suites)
ddev exec 'cd /var/www/html/web/core && yarn test:nightwatch --tag my_group'
```

## Tag convention

Every Nightwatch test carries `aai` as its umbrella tag plus at least one module/feature sub-tag — see [test-tags.md](test-tags.md) for the cross-runner convention (also applies to PHPUnit). Nightwatch syntax:

```js
module.exports = {
  '@tags': ['aai', 'mymsp_search_filtering', 'child'],
  // ...
};
```

Run all custom Nightwatch: `ddev exec 'cd /var/www/html/web/core && yarn test:nightwatch --tag aai'`

## Test structure

Tests live at `<module>/tests/src/Nightwatch/Tests/*.js` and run against the live DDEV site — no drupalInstall/Uninstall — so they exercise the real theme, JS libraries, and content. Tests must not mutate site state or there's nothing to clean up.

Shared test logic is best expressed as factory functions in a `helpers/` sibling directory that return Nightwatch test callables, composed into each test file's `module.exports`. JS's object-literal test modules don't support class-style inheritance, so composition beats "base class."

## Gotchas

- **"tab crashed" partway through a suite is Chrome's back/forward cache.** Each page a suite
  leaves stays alive in it, and with `--disable-gpu` every hero video or WebGL map renders in
  software, so the tab dies about a dozen loads in. Every later assertion fails with it, so it
  reads as a set of flaky tests downstream of one healthy one: the failing case passes alone,
  and the crash always lands in the same case. Fixed in ddev-drupal 1.1.72
  (`--disable-features=BackForwardCache` in all three Chrome arg lists of
  `.ddev/config.selenium-standalone-chrome.yaml`). A project on an older ddev-drupal, or one with
  the add-on installed directly, still has it. After bumping, `ddev restart` and *then*
  `ddev start --profiles=selenium`: `ddev restart --profiles=selenium` isn't a valid
  combination, prints usage and restarts nothing, so the old args stay live (check with
  `ddev exec 'echo $DRUPAL_TEST_WEBDRIVER_CHROME_ARGS'`). `/dev/shm` size and `--disable-dev-shm-usage`
  were ruled out (DMX, 2026-12-18: 4 of 5 runs crashed without the flag, 0 of 5 with it).
- **EU cookie banner overlays the submit button.** Nightwatch `.click()` fails on intercepted clicks. Inject a `display: none` stylesheet in `beforeEach` for `#sliding-popup, .cn-body, .eu-cookie-compliance-banner`.
- **URL assertions should be structural.** Exo's filter encoding is base64+json — assert `urlContains('q=')` and `urlContains(expectedPath)`, never the full encoded value.
- **Row-count assertions are fragile** against live content. Assert "list is present" or "at least one row" rather than specific counts or titles.
- **W3C mode + `click()` on intercepted elements** will surface as "Element click intercepted" errors. The fix is usually (a) the cookie banner, or (b) a modal that hasn't finished opening. Wait on the condition, never a `.pause()` (see [no-time-based-test-waits](../preferences/no-time-based-test-waits.md)): on a Neo site `neoWaitForAnimations()`; otherwise hit-test the target — `document.elementFromPoint()` at its centre returns it or a descendant. That one condition covers every overlay (a splash, a consent notice, a fade) without knowing which one is in the way.
- **Consent banners: arrive already answered.** Load any page, then `setCookie()` the site's consent cookie before the first real visit. Prefer the *declined* value, so test traffic never reaches analytics.
- **A chained-style case cannot read the page.** In `(browser) => { browser.a().b() }`, `await browser.execute(...)` resolves to the Nightwatch **API object**, not the script's return value — so any comparison against it is silently false, and a "same height twice" or "equals N" condition can never come true. Write any case that reads a value as `async (browser) => { … await … }`, where the same call returns the bare value. (Nightwatch 3.12, verified with probes in both styles.)
- **`waitUntil` whose condition THROWS does not fail the test.** It logs `Error while running .wait()` and carries on as if the condition had passed — a wait that never waited, which surfaces later as an intermittent miss somewhere else. A timed-out `waitUntil` is also counted as an *error*, not an assertion failure, so the summary can read `0 assertions failed` on a failing run. Grep the log for `TimeoutError|TypeError|Error while`, not just the pass line.
- **An element moving under a transition takes clicks at its old coordinates.** Opening an accordion pushes everything below it down; a click fired mid-transition misses, intermittently. Wait for the layout to settle — the same non-zero height on two consecutive polls ~50ms apart — rather than for the `is-open` class. Proxies like "height equals `scrollHeight`" or the animated grid track can disagree by hundreds of pixels mid-transition and never converge.
- **Prove a new suite catches something.** Break the rule under test (comment out the line that enforces it), run, confirm the named case fails, restore. A suite that stays green through that is going through the motions.

## Neo sites

Neo's `neo_build` wraps this runner: `ddev nightwatch <tag>` (or `npm start test <tag>`) builds assets first, refuses in dev mode, and ships `neoWaitForAnimations()` / `neoPressKey()` helpers. Its own skill (`neo-build`) has the details; test dirs need a `{"type": "commonjs"}` `package.json` marker when the project root is ESM.
