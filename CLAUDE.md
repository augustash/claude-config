# August Ash — Shared Claude Config

Team-wide conventions and preferences for Claude Code.

## Memory

Two tiers, both committed to git so the whole team benefits. **Both are writable — save
directly to these locations.** Prefer them over Claude's local auto-memory
(`~/.claude/projects/`) for anything worth sharing.

- **Global** — `vendor/augustash/claude-config/memory/{topic}/{specific}.md`. Knowledge that
  transcends any single project; ships into every project requiring this package.
- **Per-project** — `.claude/memory/` in the project repo. Knowledge specific to one codebase.

**This file and the skills change under a running session.** A `composer update` of this
package mid-session rewrites them on disk, and the change reaches the session as a diff,
often truncated. Don't work from the diff: re-read the file in full, and re-invoke a skill
you are following. Otherwise the session keeps acting on the text it loaded at the start.

> **Writing, curating, or auditing a memory? Load the
> [memory-management](skills/memory-management/SKILL.md) skill first.** It owns the decisions
> (does this qualify, which tier, is it really a skill), the index-entry form, the
> commit-and-push steps that finish the write, and the audit process. Reading an existing
> memory needs nothing — just open the file the index points at.

The index below is a **table of contents**, loaded in full every session; bodies load only when
opened. That asymmetry is what lets the corpus grow without the per-session cost growing with
it — so entries are one-line hooks saying *when* a memory fires, never summaries of what it
concluded. `generate-agents.py` enforces the ceiling.

### Current global memories

This is a table of contents, not a digest. Each line says *when the memory
fires*, not what it concluded — enough to decide whether to open the file, and
no more. Open the file the moment a line looks relevant; that's the whole design.

#### Preferences & collaboration

- [Mission](memory/preferences/mission.md) — how Claude stewards this corpus; read first, it shapes how every other memory is written
- [Follow site conventions](memory/preferences/follow-site-conventions.md) — scan how a domain is already handled here before writing in it
- [Data gets the house treatment](memory/preferences/house-data-treatments.md) — before rendering a phone number or email on any site, mock or proposal; settled across projects
- [Check what already exists before writing code we maintain](memory/preferences/prefer-existing-tooling.md) — before building a cron, queue, cleanup or expiry mechanism; and before reporting a setting as unconfigured
- [Memory structure](memory/preferences/memory-structure.md) — topic/specific.md layout and organization rules
- [Skills and tooling stay studio-agnostic](memory/preferences/studio-agnostic-tooling.md) — before naming either studio in a skill or template, or writing a step that differs by studio
- [What differs by studio](memory/preferences/studio-differences.md) — a step depends on which studio the project is: plans, pricing, record bar, trackers, doc hosting
- [Reference scripts, don't embed](memory/preferences/reference-scripts-not-embeds.md) — scripts live in templates/ and are linked by path, never pasted into a note
- [DDEV workflow](memory/preferences/ddev-workflow.md) — always use ddev for CLI commands
- [ddev Mutagen sync lag](memory/preferences/ddev-mutagen-sync-lag.md) — a file written inside the container reads stale on the host, so the command looks like it failed
- [Turn Mutagen off when you start on a site](memory/preferences/ddev-mutagen-off.md) — starting work on any ddev site; also a container pegged by a sync agent, or Mutagen on despite the global setting
- [Memory audit process](memory/preferences/memory-audit.md) — audit triggers and the `last_audit` daily floor
- [Leave stopwords out of method names](memory/preferences/method-naming.md) — no `a`/`an`/`the`/`to`; also trips Drupal's ValidFunctionName sniff
- [Style rules cover as much ground as possible](memory/preferences/style-rules-cover-ground.md) — before scoping a change or style fix to one display; Kaza's rule: every similar display gets it too
- [Show the option and require the sign-in](memory/preferences/show-the-option-require-the-signin.md) — before gating a control on the visitor already being signed in, subscribed or otherwise qualified; a missing control reads as a broken one
- [An aside opens from its trigger's side](memory/preferences/aside-opens-over-its-trigger.md) — before choosing which edge an off-canvas panel, drawer or filter sheet slides in from
- [A defect nobody can see still gets fixed](memory/preferences/fix-what-nobody-sees.md) — before dismissing a sub-pixel or off-screen flaw as too small to bother with, or filing it as an acceptable quirk
- [Write client copy in the client's English](memory/preferences/us-spelling-in-client-copy.md) — before writing any copy a visitor or editor reads, or sweeping finished copy before it ships; also a client flagging British spelling
- [Use scale classes, not arbitrary Tailwind values](memory/preferences/tailwind-no-arbitrary-values.md) — Cyle's rule: no bracket utilities like `text-[2rem]`, snap to the scale
- [Check mobile on every CSS change](memory/preferences/mobile-breakpoint-check.md) — before calling any CSS done; Neo previews each component at its breakpoints, so look rather than reason
- [Cap a full-bleed photo at its own width](memory/preferences/hero-image-blurred-backfill.md) — before giving a hero or photo band `background-size:cover`; ultra-wide screens upscale it soft
- [Two options is a checkbox](memory/preferences/two-options-is-a-checkbox.md) — before building any control with exactly two choices: a select, an on/off pair, a toggle
- [Video on phones](memory/preferences/video-on-phones.md) — building or reviewing any player a visitor presses play on: what a phone does on play, upright, and on close
- [Slider inputs](memory/preferences/slider-inputs.md) — building any slider, carousel or sidescroll strip, writing its swipe, or reaching for arrow buttons
- [Scroll reveals come from the centre](memory/preferences/reveal-from-centre.md) — staggering a grid, card row or tile wall as it scrolls into view
- [Content width follows Apple](memory/preferences/content-width-apple.md) — "what's our content width?", or before capping a text column or a gallery/hero photo
- [Design around sidebars](memory/preferences/design-around-sidebars.md) — before laying out a detail page or any two-column page with a narrow info column; Kaza's lean
- [Button hovers deepen the fill](memory/preferences/button-hover.md) — before styling any button's hover or focus state, or reaching for an underline or a glow; Kaza's lean
- [Icons over words](memory/preferences/icons-over-words.md) — before labelling a control, state or action with a word; Kaza's lean, multilingual by nature
- [Brand colours in admin UI](memory/preferences/brand-colours-in-admin-ui.md) — before colouring a widget or control editors use, or reaching for the admin theme's blue
- [Unknown placement means a component](memory/preferences/unknown-placement-is-a-component.md) — before wiring content into a fixed spot in a display when the spec doesn't pin where it goes
- [Tables sidescroll, never restack into records](memory/preferences/table-sidescroll-default.md) — reach for a scroll cue, not a mobile card layout, whenever a table meets a narrow screen
- [Sidescroll dead zones](memory/preferences/sidescroll-dead-zones.md) — a strip that scrolls over its middle but not its edges, or won't drag; also: never hijack a plain vertical wheel
- [Comment style](memory/preferences/comments.md) — concise; explain the WHY, skip the obvious
- [Commit messages](memory/preferences/commit-messages.md) — before every commit: no Co-Authored-By or session trailers; subject + a tight WHY
- [Run cex before commit rounds](memory/preferences/cex-before-commit.md) — before drawing commit boundaries on a Drupal project; the first export after a gap carries other sessions' config
- [Load the design skill when the work has to match something](memory/preferences/use-design-skill.md) — when design judgment is left; skip it for prescriptive handed-over values
- [Deliverables are HTML files, not Claude artifacts](memory/preferences/deliverables-as-html-files.md) — before publishing a report, audit, findings page or mockup, deciding where a client doc is stored, or a docs connector says to start a doc
- [Sign generated docs with the studio mark](memory/preferences/doc-studio-mark.md) — finishing any client or team doc; which mark (AAI A or the Ashen Rayne imagined credit) and where the files live
- [Scratch context](memory/preferences/scratch-context.md) — ~/.claude/scratch/ for temporary cross-project context
- [Reset context before new functionality](memory/preferences/reset-context-before-new-work.md) — at the boundary between features on a long session; Kaza's ~70% rule
- [git reflog expire --all destroys every stash](memory/preferences/reflog-expire-eats-stashes.md) — before any reflog expire, gc --prune, or "remove an unreachable commit" recipe on a working clone
- [Git merge over rebase](memory/preferences/git-merge-not-rebase.md) — `pull --no-rebase` by default
- [Fix modules on develop](memory/preferences/module-fixes-on-develop.md) — before branching, committing or writing a commit message in a module clone or fork; the rules differ from the consuming project
- [Commit handoff](memory/preferences/commit-handoff.md) — before committing or pushing anything; Claude commits in every zone, it's *pushing* that differs
- [Confirm before live terminus](memory/preferences/confirm-before-live-terminus.md) — always confirm before terminus against `.live`/`.test`
- [What goes live is already tested](memory/preferences/test-before-live.md) — before applying anything to production, or calling a pre-change backup or snapshot a rollback or fallback
- [Don't narrate the deploy](memory/preferences/dont-narrate-the-deploy.md) — before listing post-push updb/cim steps; the payload is useful, the procedure isn't
- [Local config in settings.local.php](memory/preferences/local-config-in-settings-local.md) — dev-only overrides never go through `cset`/UI
- [Test reminders](memory/preferences/test-reminders.md) — surface existing tests when changing covered code, flag coverage gaps
- [Trust contrib tests](memory/preferences/trust-contrib-tests.md) — cover only the seam we own; never hit a live external API
- [No time-based test waits](memory/preferences/no-time-based-test-waits.md) — wait on the condition, never a fixed delay
- [Time lives in Harvest](memory/preferences/time-lives-in-harvest.md) — any question about hours used, budget left or time spent on a project; nothing else records time
- [Quote the tooling, not the minutes](memory/pricing/quote-the-tooling.md) — before putting hours on a Work row, especially when our module or harness makes the fix quick
- [Transactional email on our account](memory/preferences/transactional-email-on-our-account.md) — before pointing a site at the client's existing ESP, or treating the subscription fee as the deciding factor
- [Proactively clean up cruft](memory/preferences/proactive-cleanup.md) — offer to fix warnings and dead code near the work, in its own commit
- [A legacy URL's pageviews say nothing about the words in it](memory/preferences/traffic-count-is-not-a-search-signal.md) — before citing an old URL's traffic as evidence for a word, a label, a slug or a heading
- [Meter requests to outside services](memory/preferences/meter-outside-requests.md) — before scripting more than a few calls to a service we don't run, or on a 429
- [Prove code is dead against its consumers](memory/preferences/prove-code-is-dead.md) — before deleting code that looks dead, or concluding a change is a no-op because saved state is unchanged

#### Standards

- [How standards work](memory/standards/how-they-work.md) — every update round, before writing a standard, or when a dev wants to override one
- [Outbound call timeouts](memory/standards/outbound-call-timeouts.md) — any call to a vendor during a page request; also php-slow led by a third-party call, or workers maxing out
- [Drupal log settings](memory/standards/drupal-log-settings.md) — cron logging off, 10,000-row dblog; also a log that reaches back only hours
- [Sitemap base URL](memory/standards/sitemap-base-url.md) — every round; also sitemap links on http, on a host that redirects, or on http://default
- [Turnstile replaces antibot](memory/standards/turnstile-replaces-antibot.md) — every round on a site with Turnstile; also antibot still installed, or a form left with no challenge
- [Quicklink throttle](memory/standards/quicklink-throttle.md) — every round on a site with drupal/quicklink; also workers maxing out in bursts from one visitor

#### Accessibility

- [ADA Title II web rule](memory/accessibility/ada-title-ii-web-rule.md) — a public-sector client asks whether they meet the requirement, or when reporting their accessibility standing
- [ADA Title I: employers and unions](memory/accessibility/ada-title-i-employment.md) — an employer or labor union asks what accessibility law requires of their site, or when reporting their standing
- [Aim for AA, not AAA](memory/accessibility/aa-not-aaa.md) — before setting a contrast or accessibility target, or proposing a fix that only AAA would require

#### SEO

- [A readable PDF that search engines can't read](memory/seo/pdf-vector-text-ocr.md) — a manual extracts only its headings, or `ocrmypdf --skip-text` succeeds and adds nothing

#### CSS

- [A resting 3D element still paints as a 3D layer](memory/css/3d-transform-at-rest.md) — a prism, flip card or cube face renders soft or trims a pixel off its edges at rest; transform: none didn't fix it
- [A close × looks goofy unless it sits on whole pixels](memory/css/close-x-whole-pixels.md) — a close, clear or remove × reads thin, soft or off-centre beside other icons; also before drawing one

#### Cloudflare

- [WAF rules silently break SSL renewal](memory/cloudflare/waf-blocks-acme-renewal.md) — before adding or reviewing any WAF/geo/bot rule; the site looks fine for two months, then every browser rejects it
- [Free Bot Fight Mode can't be skipped by any WAF rule](memory/cloudflare/bot-fight-mode-unskippable.md) — an API client gets 403 + HTML while the origin log shows nothing; the skip rule exempting it is a no-op
- [Cloudflare WAF and event tool](memory/cloudflare/waf-rule-tool.md) — before hand-rolling Cloudflare API calls, when a valid token reads as Invalid API Token, or for Free-plan rate limiting limits
- [A Single Redirect needs its own token permission](memory/cloudflare/single-redirect-permission.md) — a redirect rule 403s on a token that works for everything else; also before pointing a retired domain at its replacement
- [A WAF rule keyed on http.referer inverts](memory/cloudflare/referer-is-not-a-security-condition.md) — before gating a rule on referer, or when a bot rule fires far less than the traffic it targets
- [A geo rule challenges cron-job.org, and the job disables itself](memory/cloudflare/geo-rule-blocks-cron-job-org.md) — a cron-job.org job gets 403, or a site's external cron silently stopped; also before adding a geo rule
- [A Pantheon site's own loopback arrives through Cloudflare](memory/cloudflare/pantheon-loopback-through-cloudflare.md) — before challenging or blocking a cloud ASN (Google Cloud, Azure) on a Pantheon site; also Action Scheduler quietly backing up
- [Pantheon's next-gen GCDN is Cloudflare](memory/cloudflare/pantheon-nextgen-gcdn.md) — a Pantheon site moving off Fastly, an integration newly challenged or 403'd, or keeping our zone in front (O2O)
- [Proxying a Pantheon site through Cloudflare](memory/cloudflare/proxying-pantheon-ssl-mode.md) — before orange-clouding a Pantheon domain; a 301 to the identical URL; or trusting a rule on a zone that may be DNS-only

#### Drupal

- [Drupal caching](memory/drupal/caching.md) — cache debugging, session poisoning, Exo component cache, Redis compress_length
- [D11.4 symfony/runtime allow-plugin](memory/drupal/d11-symfony-runtime.md) — every web request WSODs after a 11.4 bump while drush still works fine
- [D11 leaves a form's classes off the block wrapper](memory/drupal/d11-block-attributes-not-hoisted.md) — forms, newsletters or views blocks styled wrong after a D11 upgrade; a block's CSS hook matches nothing
- [A stored NULL placeholder WSODs every order page on D11](memory/drupal/commerce-log-null-placeholder-d11.md) — admin order pages 500 right after a D11 deploy, old and new alike; the data is far older than the outage
- [Cross-version DB pull](memory/drupal/cross-version-db-pull.md) — older prod DB into newer code; `updatedb` dies on an unknown `router.alias` column
- [Admin theme change orphans theme-keyed config](memory/drupal/admin-theme-keyed-config.md) — the new admin theme "looks wrong": forms sprawl onto two rows, panels render unstyled
- [An empty config object kills cim](memory/drupal/cim-empty-config-object.md) — `cim` dies on the same op every run with "delete() on null", and `config:delete` insists the config does not exist
- [config_ignore over a config_split module deadlocks deploy](memory/drupal/config-split-ignore-collision.md) — `cim` aborts with "depends on the Y module that will not be installed"
- [An active split whose modules aren't installed empties its folder on export](memory/drupal/config-split-export-wipes-folder.md) — `cex` silently blanks the split folder, and the status you'd check to rule it out lies
- [A DB push makes cim uninstall the whole dev split at once](memory/drupal/config-split-db-push-mass-uninstall.md) — `cim` dies "terminated abnormally" and half-applied after pushing a local DB to Pantheon; re-running walks it forward
- [A redirect pass built on aliases and hrefs cannot see view paths](memory/drupal/redirect-discovery-misses-view-paths.md) — a legacy URL with real traffic 404s and is absent from the redirect batch; nothing was looking for its kind
- [A redirect never fires while its source path still has an alias](memory/drupal/redirect-shadowed-by-alias.md) — a correct 301 sits in the table unreachable; retiring a node is three steps, not two
- [Visitor IPs behind Cloudflare](memory/drupal/visitor-ip-behind-cloudflare.md) — Drupal logs or flood control show Cloudflare IPs; before pasting the CF-Connecting-IP snippet into settings.php
- [Gating a Drupal file takes three things](memory/drupal/private-file-gate.md) — a restricted file still downloads though `file_managed` says `private://`; also after any migration whose source had private files
- [BigPipe is not viable on Pantheon](memory/drupal/bigpipe-pantheon.md) — lazy_builder is a no-op there; also how to actually diagnose whether a page caches
- [GTranslate integration](memory/drupal/gtranslate-integration.md) — choosing hosted-subdomain vs the subdirectory addon, which saturates PHP-FPM
- [Cache bin that survives drush cr](memory/drupal/persistent-cache-bin.md) — keeping a warm store from being wiped by a full cache flush
- [Edge TTL apart from the browser TTL](memory/drupal/edge-ttl-vs-tag-purge.md) — giving one page a shorter edge TTL, or the edge a longer one than browsers; and why TTL beats tag-purge
- [A Pantheon listing never purges on a list change](memory/drupal/pantheon-list-tags-never-purge.md) — a listing or list-built JSON stays stale at the edge for hours after content edits, while visible items do update
- [A Solr core keeps documents under an old site hash](memory/drupal/solr-stale-site-hash.md) — a Search API view returns far more results than the site has content, while status says 100% and clear + reindex change nothing
- [Solr rejects every document with "inconsistent index options"](memory/drupal/solr-inconsistent-index-options.md) — an index stuck short of 100% with that 400 on every write, and clear + reindex failing identically
- [A cloned environment reports 100% indexed and returns nothing](memory/drupal/solr-empty-after-content-clone.md) — search is dead on a freshly cloned environment while status says 100%; also before trusting search-api:status after any DB copy
- [search_api's post-request indexing dies without a request](memory/drupal/search-api-post-request-indexing-no-request.md) — an item saved to index at once stays pending till cron, with isCleanUrl() given null in the PHP log
- [An autocomplete endpoint is a PHP worker per keystroke](memory/drupal/autocomplete-per-keystroke.md) — building or reviewing an as-you-type search box, or worker saturation traced to a suggest URL
- [Quicklink at its defaults is a burst of renders per visitor](memory/drupal/quicklink-unthrottled-prefetch.md) — workers max out in bursts from one real visitor on a listing after the bots are gone; also any site with drupal/quicklink
- [On a login-walled site every probe is a full render](memory/drupal/login-wall-scanner-probes.md) — a log sweep finds no 404s on a site behind anonymous_redirect; also before testing a probe block on ddev
- [Search API / Solr convention](memory/drupal/search-api-solr-convention.md) — standard index/server names and the DDEV Solr build; also solr1–solr3 containers still running, or a collection refusing 3 shards
- [A subscriber naming a contrib class in getSubscribedEvents deadlocks deploy](memory/drupal/event-subscriber-contrib-class-deadlock.md) — every drush command dies on a missing class right after a deploy, including the import that would fix it
- [An adjustment reaches every gateway, and they disagree on how to read it](memory/drupal/commerce-adjustment-reaches-every-gateway.md) — before adding an adjustment to mark or label a charge; also when a gateway refuses an order or bills an amount already inside another
- [setup_future_usage silently removes Affirm and Klarna](memory/drupal/commerce-stripe-affirm-setup-future-usage.md) — a Stripe method enabled in the dashboard never appears in the Payment Element, with no error anywhere
- [commerce_stripe's checkout integrations key on stock pane ids](memory/drupal/commerce-stripe-checkout-pane-ids.md) — a payment option renders as a bare gateway-name radio with no card logos; also before renaming a checkout pane
- [A Stripe webhook charges a card in another environment](memory/drupal/commerce-stripe-webhook-crosses-environments.md) — one checkout produces two succeeded payments seconds apart, the second one bare; also before pointing any environment at a shared Stripe account's webhook
- [The browser return and the webhook do the same work twice](memory/drupal/commerce-stripe-return-webhook-race.md) — an express order ends on the generic error page but actually placed, or one intent is recorded as two payments while Stripe shows one charge
- [Moving the Stripe Payment Element off the review step](memory/drupal/commerce-stripe-return-step-hardcoded.md) — Stripe takes the money and Drupal records nothing; the customer lands back on the payment step
- [A Stripe intent outlives the method it was made for](memory/drupal/commerce-stripe-intent-survives-gateway-change.md) — a second payment radio confirms against the first one's intent; also before adding a Stripe gateway instance
- [An empty Stripe express element usually isn't broken](memory/drupal/commerce-stripe-empty-express-element.md) — wallets missing or an element measuring zero height; also before trusting a probe element's availablePaymentMethods
- [The order screen and commerce_payment_method.type disagree about wallets](memory/drupal/commerce-stripe-wallet-not-in-method-type.md) — auditing or reporting Stripe wallet usage programmatically, or a wallet-share query returning zero while the orders show otherwise
- [Narrowing a Stripe intent makes the static method list load-bearing](memory/drupal/commerce-stripe-static-method-list.md) — before naming payment_method_types on an intent, or when a method enabled at Stripe never reaches checkout
- [commerce_stripe's express checkout fails silently in three places](memory/drupal/commerce-stripe-express-silent-failures.md) — an express order places with no email, no street address, or a delivery choice nothing can read back
- [Testing Apple, Google, Amazon Pay and Affirm in sandbox](memory/drupal/stripe-wallet-testing.md) — before hunting a wallet button that never appears, ruling out a browser, or a sandbox that wants a credential you do not have
- [PayPal's sandbox only takes cards it generated](memory/drupal/paypal-sandbox-buyer.md) — a test card number is refused at checkout, or you need to swap sandbox buyers mid-test
- [An abandoned offsite payment leaves the order locked](memory/drupal/offsite-gateway-abandonment-lock.md) — a customer backs out at PayPal or Affirm and returns to an empty cart; also before tidying an order while someone is at a gateway
- [A guest cannot view their own shipment](memory/drupal/guest-order-shipment-access.md) — a receipt heading with nothing under it, or a missing address, on guest orders only
- [Submitting forms locally after a live pull](memory/drupal/local-form-submission.md) — before submitting forms on ddev: captcha fails on localhost, antibot never unlocks, or Mailpit is empty though watchdog says sent
- [mailsystem resolves a per-module sender before its defaults](memory/drupal/mailsystem-per-module-overrides-defaults.md) — one module's mail vanishes with no error while everything else reaches Mailpit
- [A hidden contact Subject breaks every submission on D11](memory/drupal/contact-hidden-subject-d11.md) — contact form 500s on submit after a D11 deploy, or messages stored but no email ever arrives
- [The Postmark plugin sends no attachments](memory/drupal/postmark-drops-attachments.md) — before ticking a webform email handler's attachments on a Postmark site; the submit throws where Postmark actually sends
- [Commerce's required price blocks every variation save](memory/drupal/commerce-price-required-on-a-catalog.md) — an editor ticks a field, presses Save and nothing happens; also before placing a 0.00 placeholder anywhere
- [A fixed media alt still renders the old one](memory/drupal/media-thumbnail-alt.md) — an alt corrected on the media entity while cards and product pages keep printing the old text
- [A scheduled transition with no state loops forever](memory/drupal/scheduler-scmi-revision-loop.md) — cron warns "Unpublishing failed … returned a failure code" every run; a node with tens of thousands of revisions
- [Webforms are live-only config](memory/drupal/webforms-live-only-config.md) — before reading a form's setup from `config/`, or when a webform fix we remember has no trace in git
- [Webform drops '#attached' from an element's YAML](memory/drupal/webform-element-attached-dropped.md) — a field renders with its data attributes and nothing listening to them
- [entity_print saves a failed render as an empty PDF](memory/drupal/entity-print-empty-pdf.md) — a generated PDF opens blank and is 0 bytes on disk while the log says it was created; also before a PHP or core upgrade on a wkhtmltopdf site
- [Drupal PHPUnit testing](memory/drupal/phpunit-testing.md) — DDEV setup; D9/10 vs D11 phpunit.xml; PHPUnit 11 metadata; fixtures that pass or fail for the wrong reason
- [Unticking the last facet reloads the page unchanged on D11.4](memory/drupal/facets-last-filter-d11-4.md) — the only active filter won't deselect, but deselects fine once a second filter or any query param is present
- [An exposed taxonomy filter reads as a list that repeats](memory/drupal/exposed-taxonomy-filter-options.md) — a views dropdown restarts alphabetically partway down, or offers terms with no content; also before trusting #default_value in an exposed form alter
- [A required element with no #title announces an empty error](memory/drupal/form-element-title-drives-error-message.md) — an alert region renders blank, or a field reads as just "edit, required"
- [Drupal ajax buttons fire on mousedown](memory/drupal/ajax-buttons-fire-on-mousedown.md) — a scripted reproduction comes back clean while the developer hits the bug every single time by hand
- [Drupal Nightwatch testing](memory/drupal/nightwatch-testing.md) — Selenium setup and tag-scoped runs; also "tab crashed" mid-suite, a wait that never waits, or a suite flaky only on clicks
- [Playwright UI test writing](memory/drupal/playwright-testing.md) — serial runs, condition waits, warm caches first
- [Deploy hooks run alphabetically, not in file order](memory/drupal/deploy-hook-order.md) — chained deploy hooks that worked on dev misfire on live, where they all ran together
- [Update-hook testing](memory/drupal/update-hook-testing.md) — when an update hook deserves an update-path test and when it doesn't
- [Test tag/group convention](memory/drupal/test-tags.md) — `aai` vs `ar` umbrella tag + module sub-tag, and how to tell which a site is
- [GTM pixel conversions stop after google_tag 2.1.0](memory/drupal/google-tag-gtm-event-order.md) — Meta or TikTok Purchase/ViewContent missing while the dataLayer is right; also any google_tag bump on a GTM-only container
- [Cross-project patches](memory/drupal/patches.md) — index of reusable local .patch files and vetted remote URLs
- [Pantheon's code log runs ahead of the build](memory/drupal/pantheon-build-lag.md) — a deploy or post-deploy script straight after a push reports success against the previous code
- [Pantheon robots.txt](memory/drupal/pantheon-robots-txt.md) — custom disallow rules via Composer scaffold append
- [PhotoSwipe from a CDN can take the whole page's JS down](memory/drupal/photoswipe-cdn-kills-bundle.md) — one visitor says the site doesn't load, or loads and won't respond, on a VPN, blocker or privacy settings, and nobody can replicate it
- [`%2e` in a path runs PHP on Pantheon](memory/drupal/pantheon-encoded-dot-php.md) — `/index%2ephp/` links in cached menus, or a scanner reaching `settings%2ephp`; ddev won't reproduce it
- [Favicon 404 cluster with the icons all present](memory/drupal/favicon-docroot-icons.md) — thousands of icon 404s while the generated set sits there serving 200s; don't patch the module
- [Pantheon Quicksilver cache warmer](memory/drupal/pantheon-quicksilver-cache-warmer.md) — deploy hook that pre-curls heavy pages to beat the cold-cache dogpile
- [Cron off-path page_cache re-prime](memory/drupal/page-cache-cron-reprime.md) — keeping an uncacheable form page warm through a mid-day cache eviction
- [Cloudflare tracking params](memory/drupal/cloudflare-tracking-params.md) — handle in drupal_cache_protection, not CF cache rules
- [Cachetags garbage collection](memory/drupal/cachetags-garbage-collection.md) — the cachetags table has no GC and grows unbounded
- [A node access rebuild permanently caches every listing empty](memory/drupal/node-access-rebuild-empties-listings.md) — listings show their empty message while the content plainly exists; reads as content loss or a stalled search index
- [Exo list "Enhanced Cache" keys on almost nothing](memory/drupal/exo-list-enhanced-cache.md) — before ticking Enhanced Cache on an entity list; also when every page shows the results of whichever one was hit first
- [An exo modal whose class is another modal's id is deleted](memory/drupal/exo-modal-class-collision.md) — a modal in the server HTML is missing from the DOM and its trigger does nothing; also before giving modals a shared class
- [Exo optional link field](memory/drupal/exo-alchemist-optional-link.md) — `required: FALSE` is a no-op on a link field
- [Exo modifier checkbox + class](memory/drupal/exo-alchemist-modifier-checkbox.md) — adding a per-instance toggle that emits a class
- [Exo slider mobile overflow](memory/drupal/exo-alchemist-slider-mobile-overflow.md) — a slider that overflows on mobile only
- [exo_icon breaks kernel tests](memory/drupal/exo-icon-kernel-tests.md) — a KernelTestBase fatals on a missing `node_type`, or enabling commerce_rug dies on a cascade of unrelated missing plugins
- [Every hierarchical select on the site renders empty](memory/drupal/shs-d11-bundle-cache-tags.md) — shs options vanish across bundles with the data intact; the form shows no error, the AJAX endpoint 500s
- [charts 5.2.4 moved data-chart](memory/drupal/charts-data-chart-moved.md) — custom chart colours or types quietly revert after a charts bump, with #attributes warnings per chart
- [Detecting a click into a cross-origin iframe](memory/drupal/cross-origin-iframe-click-detection.md) — reacting to a click inside a third-party embed; also when a focus-based handler works on first load and dies after a refresh
- [A third-party map iframe eats one-finger page scroll](memory/drupal/third-party-iframe-touch-scroll-trap.md) — embedding a vendor map or similar interactive iframe; on a phone the page can't be scrolled past it, and exo has nothing to reuse
- [An inline head script is HTML-escaped, so >= and && break it](memory/drupal/html-head-inline-script-escaped.md) — a pre-paint gate silently stops running after you add a comparison or an AND; what you see is the feature misbehaving
- [Vimeo background=1 embed param](memory/drupal/vimeo-background-param.md) — a 403 on the player URL that looks like a privacy setting
- [Serving a background video at more than one size](memory/drupal/responsive-background-video.md) — handing a phone a smaller clip than a desktop; also before believing MDN that `media` does nothing on a `<video>` source
- [LiveChat widget click-trap](memory/drupal/livechat-click-trap.md) — "menu broken in normal Chrome, fine in private" from an oversized chat container
- [LiveChat from your own trigger](memory/drupal/livechat-custom-launcher.md) — putting chat in a menu instead of the floating bubble; also a chat window that opens with its title bar off-screen

#### Augustash internal modules

- [POM plans](memory/pom/levels.md) — at the start of every update round, and before offering a client a higher maintenance plan; who is on POM+
- [AshenRayne sites](memory/ashenrayne/sites.md) — at the start of a round on an AshenRayne site; which sites they are and the few things that differ from August Ash
- [AshenRayne hosts its docs](memory/ashenrayne/doc-hosting.md) — sending a client doc on an AshenRayne Drupal site, or collecting a credential through one; the ar_docs commands
- [Augustash repositories](memory/augustash/repositories.md) — GitHub orgs to check before building from scratch; also who a handle is, before naming a module's maintainer
- [Deploys run through launcher](memory/augustash/launcher-deploy.md) — before any Pantheon deploy, or reaching for raw `terminus env:deploy`; the tool, its invocation, and running live when asked
- [Neo module skills sync](memory/augustash/neo-skills-sync.md) — after bumping a neo module, the project's `.claude/skills/` copies still hold the old text
- [Alchemist layout Save needs a second click](memory/augustash/neo-alchemist-layout-save-confirm.md) — edits sit in a draft behind a confirm modal; reads exactly like a persistence bug
- [neo_alchemist seeds props with schema examples](memory/augustash/neo-alchemist-example-seeding.md) — content on the page nobody authored; editors see repeater rows they never created, or examples you deleted still showing as defaults
- [The 'default' option discards stored media values](memory/augustash/neo-alchemist-option-default-discards-value.md) — an image/file/video prop you demonstrably wrote renders the component's example instead; storage looks correct
- [neo_alchemist heading anchors derive from the title](memory/augustash/neo-alchemist-heading-anchor-override.md) — a stored anchor is ignored, so re-wording a heading silently moves its id
- [Saving a neo_component wipes every prop plugin on the shape](memory/augustash/neo-alchemist-plugin-settings-wipe.md) — before removing one plugin programmatically, or when one you never touched disappears
- [A builder-written value the editor rejects makes a component unsaveable](memory/augustash/neo-alchemist-builder-value-blocks-editor.md) — a component renders fine but its save never returns to layout level, naming no field; also before adding an enum
- [Editor chrome must not sit in the preview's document flow](memory/augustash/neo-alchemist-preview-overlay-scroll-loop.md) — an Alchemist preview that visibly shakes or rings; also before drawing or animating anything over one
- [Registering a theme SDC with Alchemist in code](memory/augustash/neo-alchemist-component-registration.md) — a placed component renders nothing with nothing logged, or a later command dies in EntityBase.php
- [neo_color scheme tokens and the :root bake](memory/augustash/neo-color-scheme-token-resolution.md) — a custom property declared at `:root` won't recolor inside a scheme
- [Neo's base.css out-ranks the theme on form buttons](memory/augustash/neo-base-css-button-specificity.md) — a theme rule on a submit button half-applies, with no `!important` and nothing visibly overriding it
- [Neo component-spacing ramp is bottom-heavy](memory/augustash/neo-component-spacing-ramp.md) — sections read as run together on mobile while desktop looks right
- [neo spacing is a token plus an application](memory/augustash/neo-component-spacing-collapse.md) — same `spacing` value reads as a bigger gap inside a region; choosing `my-` vs `py-component`
- [Neo image derivatives are AVIF on D11.2+](memory/augustash/neo-image-avif-on-d11-2.md) — link previews break site-wide after an 11.2 bump while every image still looks right in a browser
- [component:// srcs get no image style](memory/augustash/neo-image-local-src-no-derivatives.md) — images that load slowly, or a naturalWidth far bigger than the slot, while the twig plainly asks for a crop
- [A spent neo-animate reveal seals a stacking context](memory/augustash/neo-animate-identity-transform-stacking.md) — a sibling won't layer between two children no matter what z-index it gets
- [Neo's metatag defaults leave the social tags unresolvable](memory/augustash/neo-metatag-description-slogan.md) — a share card titled with a heading from mid-page, one meta description site-wide, or none; also before setting a site slogan
- [neo_modal focus on close, and why not inert](memory/augustash/neo-modal-no-inert.md) — closing a neo modal drops focus on <body>; also before making a page inert to trap focus
- [neo_icon renders an empty span for a style-prefixed id](memory/augustash/neo-icon-id-prefix.md) — an icon silently renders empty; also before pasting what `neoi-list` prints
- [drupal_cache_protection](memory/augustash/drupal_cache_protection.md) — tracking-param strip/redirect, plus the facets, search, node_access and empty-listing submodules; also before acting on a listing report, when its robots rules are missing from robots.txt, or a custom f[] param 400s
- [recently_read (augustash fork)](memory/augustash/recently-read.md) — a fork we own; never re-sync with upstream, the divergence is the point
- [A carried fix that conflicts may be obsolete](memory/augustash/carried-fix-obsolete-check.md) — before resolving a merge conflict on a local fix carried against a fast-moving upstream, or rebasing one forward
- [Internal package distribution](memory/augustash/internal-package-distribution.md) — before committing any `.claude/skills` copy, or when a Pantheon build fails on a modified `.claude/skills/**`; also the dirty-vendor trap
- [Pantheon Secrets](memory/augustash/pantheon-secrets.md) — terminus secrets vs the legacy secrets.json; also when a per-env set errors that the secret does not exist, or a PEM value refuses to set
- [ddev-drupal Pantheon site var](memory/augustash/ddev-drupal-pantheon-site-var.md) — three generations of site/env var names in `.ddev/config.yaml`; also a dev who keeps restoring the old names for `ddev pull pantheon`
- [ddev exec expands your variables before bash sees them](memory/augustash/ddev-exec-var-expansion.md) — a `bash -c` dies on "X: unbound variable" one line after you set X, or a script you just wrote 127s as not found
- [ddev gulp's ddev/ddevWatch tasks die on an opaque JSON error](memory/augustash/ddev-gulp-in-container.md) — a gulp task fails with "Unexpected token 'Y'... is not valid JSON" and nothing names ddev as the cause
- [`db` can be another project's database](memory/augustash/ddev-db-host-crosses-projects.md) — before drush, wp-cli or tests right after a ddev restart or DB crash; also a wrong DB version, or functional tests failing at login
- [ddev db pull guard](memory/augustash/ddev-db-pull-guard.md) — hesitating to `ddev restart` in case the post-start pull clobbers your local database; it won't
- [ddev-wordpress WP Engine gate](memory/augustash/ddev-wordpress-wpengine-gate.md) — what it rewrites in wp-config.php and .gitignore on every composer update
- [WP Engine git deploy](memory/augustash/wpengine-git-deploy.md) — reconcile live plugin drift before deploying or the push reverts it
- [ddev-setup post-update-cmd wiring](memory/augustash/ddev-setup-post-update-cmd.md) — the hook set via `ddev composer config --json` fails to autoload
- [Release watch](memory/augustash/release-watch.md) — installing the morning check for critical client releases, or a red 🚨 in your status line
- [New Relic audit tool](memory/augustash/newrelic-audit-tool.md) — NerdGraph puller + report generator for Pantheon worker-saturation exhibits

#### Site chat

- [Text (LiveChat) Customer Chat API in your own window](memory/chat/text-customer-chat-api.md) — wiring Text/LiveChat live chat into your own UI; a reader token 401s `identity_exception`, or availability reads online with nobody there
- [Anthropic PHP SDK in a WordPress plugin](memory/chat/anthropic-php-sdk-wordpress.md) — adding the Claude SDK to a WordPress plugin; "No PSR-18 HTTP client" on the first call, or deciding where its 24 MB vendor lives

#### WordPress

- [FoundationPress header breaks on wide portrait windows](memory/wordpress/foundationpress-portrait-header.md) — a desktop window taller than wide shows the hamburger beside the full menu and loses search; also CSS changes reaching visitors a week late
- [WooCommerce Pantheon cache](memory/wordpress/woocommerce-pantheon-cache.md) — cart cookies bust edge cache site-wide; before installing the fix, check it is even reachable and read the safety interaction
- [EBizCharge 11 upgrade traps](memory/wordpress/ebizcharge-11-upgrade-traps.md) — after upgrading EBizCharge from 5.x; also customers can't type a card, can't untick Save Card, or checkout looks faded
- [WooCommerce purchase gate seams](memory/wordpress/woocommerce-purchase-gate-seams.md) — forcing login before purchase takes four hooks, only one of them a real rule
- [WooCommerce Back button re-adds to cart](memory/wordpress/woocommerce-add-to-cart-resubmit.md) — a customer's cart quantity doubles or a removed item returns "on its own"; reads as caching, isn't
- [LearnDash closed-course button URL](memory/wordpress/learndash-closed-course-button-url.md) — a closed course's buy button points at live from every other environment
- [WP security-header CSP silently breaks analytics](memory/wordpress/rsssl-csp-enforce-analytics.md) — analytics cliffs overnight while the site looks fine; two header plugins intersect
- [Pass CSP Evaluator on WordPress with nonce + strict-dynamic](memory/wordpress/csp-nonce-strict-dynamic.md) — clearing the `script-src` HIGH without a host allowlist, and where WP leaks un-nonced inline scripts
- [AIOSEO writes llms.txt as a static file](memory/wordpress/aioseo-llms-txt-static-file.md) — production serves your local .ddev.site URLs; also any plugin generating a file into the web root
- [terminus wp returns no output at all](memory/wordpress/wp-cli-silent-on-pantheon.md) — WP-CLI commands exit 0 printing nothing, or eval-file silently does nothing; check before any destructive run
- [Object Cache Pro survives a database clone](memory/wordpress/object-cache-survives-db-clone.md) — wp-admin and get_option() show pre-clone settings, and the site behaves that way too; also before guarding a destructive script on an option
- [A plugin calling the site on itself holds PHP workers](memory/wordpress/background-loopback-holds-workers.md) — max_children clumps while staff edit; slow log parked in wp_remote_post; SearchWP indexing on a small Pantheon plan
- [WordPress robots.txt on Pantheon](memory/wordpress/robots-txt-on-pantheon.md) — before changing robots rules on a WordPress site, or a rule that shows in robots.txt yet crawlers ignore
- [PHP session GC never runs on Pantheon](memory/wordpress/pantheon-session-gc-never-runs.md) — the database is mostly one session table; also before reserving a quiet window to rebuild a bloated table

---

## Skills

A **skill** is a procedure Claude loads on demand — a multi-step job with its own method,
traps and deliverable. Distinct from memory, which is knowledge to recall; the
[memory-management](skills/memory-management/SKILL.md) skill (§3) has the test for telling
them apart when a note starts growing steps.

Canonical copies live in `vendor/augustash/claude-config/skills/{name}/SKILL.md`, versioned
with this package, so a refinement made on one project reaches every project on the next
`composer update augustash/claude-config`. Any tool a skill drives belongs in `templates/`,
referenced by path — never pasted into the skill body (see
[reference-scripts-not-embeds](memory/preferences/reference-scripts-not-embeds.md)).

**Installing into a project.** Claude Code only discovers skills in the project's
`.claude/skills/`, so a skill in this package is not live until it's copied:

```
cp -R vendor/augustash/claude-config/skills/content-audit .claude/skills/
```

**Except [memory-management](skills/memory-management/SKILL.md), which the Plugin seeds into
every project** (`ALWAYS_ON_SKILLS`). It's stack-agnostic, and the Plugin already wires the
memory-audit SessionStart hook everywhere unconditionally — a reminder to run an audit whose
procedure lives only in that skill. Shipping one without the other was half a mechanism.
Adding anything else to that list needs the same argument, not just broad usefulness.

Copy per skill — don't symlink `.claude/skills` at this package's `skills/` directory. That
directory is shared: the neo/jacerider modules ship their own skills into it
(see [neo-skills-sync](memory/augustash/neo-skills-sync.md)), and a symlink would leave
nowhere for them to land.

Commit that copy with the project. **Adoption is manual; staying current is not** — the
composer Plugin's `syncSkills()` refreshes every *already-adopted* copy on each
`composer update augustash/claude-config`, prints which ones changed, and leaves skills the
project never adopted alone (a WordPress project shouldn't inherit the Drupal upgrade skill).
The package copy is canonical, so a local edit to a project copy gets overwritten — refine it
here instead. Commit the refreshed copy with the bump.

**A project's skill copies must equal the skill in the commit its `composer.lock` pins.** A
hosting build (Pantheon installs require-dev on Dev and Multidev) runs the same sync from the *locked* ref, so any
copy that differs gets rewritten and the build fails with `The build step affected files that
are not ignored by git`. Only `composer update augustash/claude-config` moves the lock and the
copies together. So never `cp` a skill while vendor is ahead of the lock: after refining a skill
here and pushing, run that update in the project, and before committing any skill copy confirm
`grep -q "$(git -C vendor/augustash/claude-config rev-parse HEAD)" composer.lock`. Incident
history in [internal-package-distribution](memory/augustash/internal-package-distribution.md).

Because adoption is per-project and nothing back-fills it, a skill is present wherever someone
once ran that `cp` and absent everywhere else — which reads as a skill that goes missing at
random rather than one that was never installed. If `/<name>` comes back `Unknown skill`, that's
the reason; the procedure is still on disk at `vendor/augustash/claude-config/skills/<name>/`
and can just be read directly.

This only covers *this* package's skills. The neo/jacerider modules still have the manual
gotcha (see [neo-skills-sync](memory/augustash/neo-skills-sync.md)).

**Writing one.** Same commit-handoff rule as memory: Claude writes, indexes and pushes.
Update the index below, and keep the `description:` frontmatter explicit about when the skill
applies *and when it doesn't* — it's the only thing loaded until the skill fires.

**Skills are Claude's domain, the same way memory is.** Claude owns writing, refining,
reorganising and committing them — no need to ask, and no need to be asked. Showing the diff
is optional transparency, not a review gate. The maintenance expectation mirrors
[memory audit](memory/preferences/memory-audit.md):

- **Passive.** Any session that exercises a skill is a chance to sharpen it. When a
  better pattern emerges, a stated preference generalises, or a mistake is worth not
  repeating, fold it in *during that session* while the detail is fresh — don't defer
  it to a cleanup pass that never comes. Then bring the project along with
  `composer update augustash/claude-config`, not a hand `cp`, or its next deploy fails
  (see *A project's skill copies must equal…* above).
- **Active.** During a memory audit, give the skills the same pass: are they still
  accurate, has one grown two topics that want splitting, is anything now wrong?
- **Capture the corrections, not just the wins.** A skill that records only what
  worked is half a skill. The errors — what was assumed, mis-measured or phrased
  badly, and how it was caught — are what stop the next session repeating them.

Owning them doesn't mean deciding alone. Ask when a judgement call would genuinely
benefit from the team's view — whether a pattern generalises or was one client's
taste, whether two skills should merge, what a convention *should* be rather than
what it happened to be once. A skill built on a guess is worse than a question.

### Current skills

One index, and it lives here — adding a skill means adding a bullet below, never opening a
second Skills section elsewhere in this file.

Same rule as the memory index: a line per skill, saying when it fires. The
authoritative trigger is each SKILL.md's own `description:` frontmatter — that's
what Claude Code actually loads for discovery, so keep it sharp there.

- [accessibility-audit](skills/accessibility-audit/SKILL.md) — testing a site's accessibility and writing a defensible record: an ADA demand letter, a compliance question, or a pre-launch check; also the quarterly POM+ scan
- [accessibility-compliance](skills/accessibility-compliance/SKILL.md) — a client's accessibility standing or plan is being reported: what the law asks of this site, all 50 criteria, ranking, and their "Your requirements" page
- [ai-visibility](skills/ai-visibility/SKILL.md) — tracking whether a brand shows up in ChatGPT, Gemini, Copilot or Perplexity answers, running a weekly round, or deciding what to change to appear; also counting the visitors those answers send
- [brand-lab](skills/brand-lab/SKILL.md) — designing a logo, mark, crest, monogram or wordmark, or choosing a brand typeface, as a live vector lab the owner steers by eye
- [client-proposal-review](skills/client-proposal-review/SKILL.md) — a client hands over a set of decisions (a menu, a design round, a feature list) and some of it would make the site worse
- [client-report](skills/client-report/SKILL.md) — writing any client doc: a pitch, an audit, a request response, the monthly maintenance record or a completed-work list of a block's hours; owns the doc design system
- [content-audit](skills/content-audit/SKILL.md) — reducing a legacy CMS's content before migrating it, plus the overlap sweeps for both sides of the migration
- [content-migration-to-components](skills/content-migration-to-components/SKILL.md) — building a page out of migrated content: what shape it is, reuse/extend/build-new, and verifying the result
- [content-seo-review](skills/content-seo-review/SKILL.md) — a page's copy has to be found: headings that match their sections, sections that quote alone, the searcher's words; judged by ai-visibility's per-page citations
- [drupal-11-upgrade](skills/drupal-11-upgrade/SKILL.md) — running a D10→D11 upgrade on Pantheon, built around the failures that report success
- [firefox-bridge](skills/firefox-bridge/SKILL.md) — the dev's own Firefox, with no Marionette: reload a doc they're reviewing, or read a live tab's console and network in their session
- [firefox-solo](skills/firefox-solo/SKILL.md) — Claude's own browser checks in a headless Firefox: screenshots, layout, console, network, a scripted flow or a phone width; never the dev's browser
- [log-audit](skills/log-audit/SKILL.md) — auditing site traffic: an integration broke, a client reports errors from a system you can't see, or a dev drops a log export for a health-and-security sweep; also sizing a facet-crawler challenge threshold
- [memory-management](skills/memory-management/SKILL.md) — writing, curating, or auditing a memory: qualification, tier, index-entry form, and the commit steps
- [pom-plus](skills/pom-plus/SKILL.md) — an update round for a POM+ client: the per-round log, performance, bot and search passes, and the quarterly accessibility scan
- [product-cutout](skills/product-cutout/SKILL.md) — cutting products out of their photos in batches (folders or a Dropbox of product folders) on macOS, and rebuilding bad edges from measured structure; also a cutout with a border, rim, missing part or bad edge
- [site-chat](skills/site-chat/SKILL.md) — building or extending an AI chat that answers from a client's own pages and data and brings qualified readers to an advisor, live or as a lead
- [site-forms](skills/site-forms/SKILL.md) — building or auditing a visitor-facing form, mock or live: fields, phone input, validation, confirmation, notification email, spam, what a submission stores
- [site-update](skills/site-update/SKILL.md) — a dependency round on a site (Drupal or WordPress); owns patch triage, so also when a patch fails to apply or an edited one seems ignored; and after upgrading ddev
