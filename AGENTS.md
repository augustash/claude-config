# August Ash — team conventions for AI assistants

Shared context for AI coding assistants (Cursor, Codex, Aider, Claude Code, and any tool that reads `AGENTS.md`) working on augustash projects. When a task touches one of the topics below, read the referenced file before proceeding — the team has accumulated conventions and hard-won lessons there that generic defaults won't match.

These files are authoritative and kept current by the team. Prefer conventions here over generic defaults. When you learn something worth sharing, update or add a file in the `augustash/claude-config` repo's `memory/` directory and commit it — everyone on the team benefits on their next `composer update`.

> *Generated from `CLAUDE.md`. Don't edit this file directly — edit `CLAUDE.md` and rerun `generate-agents.py`.*

## Preferences & collaboration

- **Mission** — `vendor/augustash/claude-config/memory/preferences/mission.md`  
  how Claude stewards this corpus; read first, it shapes how every other memory is written
- **Follow site conventions** — `vendor/augustash/claude-config/memory/preferences/follow-site-conventions.md`  
  scan how a domain is already handled here before writing in it
- **Data gets the house treatment** — `vendor/augustash/claude-config/memory/preferences/house-data-treatments.md`  
  before rendering a phone number or email on any site, mock or proposal; settled across projects
- **Check what already exists before writing code we maintain** — `vendor/augustash/claude-config/memory/preferences/prefer-existing-tooling.md`  
  before building a cron, queue, cleanup or expiry mechanism; and before reporting a setting as unconfigured
- **Memory structure** — `vendor/augustash/claude-config/memory/preferences/memory-structure.md`  
  topic/specific.md layout and organization rules
- **Skills and tooling stay studio-agnostic** — `vendor/augustash/claude-config/memory/preferences/studio-agnostic-tooling.md`  
  before naming either studio in a skill or template, or writing a step that differs by studio
- **What differs by studio** — `vendor/augustash/claude-config/memory/preferences/studio-differences.md`  
  a step depends on which studio the project is: plans, pricing, record bar, trackers, doc hosting
- **Reference scripts, don't embed** — `vendor/augustash/claude-config/memory/preferences/reference-scripts-not-embeds.md`  
  scripts live in templates/ and are linked by path, never pasted into a note
- **DDEV workflow** — `vendor/augustash/claude-config/memory/preferences/ddev-workflow.md`  
  always use ddev for CLI commands
- **ddev Mutagen sync lag** — `vendor/augustash/claude-config/memory/preferences/ddev-mutagen-sync-lag.md`  
  a file written inside the container reads stale on the host, so the command looks like it failed
- **Turn Mutagen off when you start on a site** — `vendor/augustash/claude-config/memory/preferences/ddev-mutagen-off.md`  
  starting work on any ddev site; also a container pegged by a sync agent, or Mutagen on despite the global setting
- **Memory audit process** — `vendor/augustash/claude-config/memory/preferences/memory-audit.md`  
  audit triggers and the `last_audit` daily floor
- **Leave stopwords out of method names** — `vendor/augustash/claude-config/memory/preferences/method-naming.md`  
  no `a`/`an`/`the`/`to`; also trips Drupal's ValidFunctionName sniff
- **Style rules cover as much ground as possible** — `vendor/augustash/claude-config/memory/preferences/style-rules-cover-ground.md`  
  before scoping a change or style fix to one display; Kaza's rule: every similar display gets it too
- **Show the option and require the sign-in** — `vendor/augustash/claude-config/memory/preferences/show-the-option-require-the-signin.md`  
  before gating a control on the visitor already being signed in, subscribed or otherwise qualified; a missing control reads as a broken one
- **An aside opens from its trigger's side** — `vendor/augustash/claude-config/memory/preferences/aside-opens-over-its-trigger.md`  
  before choosing which edge an off-canvas panel, drawer or filter sheet slides in from
- **A defect nobody can see still gets fixed** — `vendor/augustash/claude-config/memory/preferences/fix-what-nobody-sees.md`  
  before dismissing a sub-pixel or off-screen flaw as too small to bother with, or filing it as an acceptable quirk
- **Write client copy in the client's English** — `vendor/augustash/claude-config/memory/preferences/us-spelling-in-client-copy.md`  
  before writing any copy a visitor or editor reads, or sweeping finished copy before it ships; also a client flagging British spelling
- **Use scale classes, not arbitrary Tailwind values** — `vendor/augustash/claude-config/memory/preferences/tailwind-no-arbitrary-values.md`  
  Cyle's rule: no bracket utilities like `text-[2rem]`, snap to the scale
- **Check mobile on every CSS change** — `vendor/augustash/claude-config/memory/preferences/mobile-breakpoint-check.md`  
  before calling any CSS done; Neo previews each component at its breakpoints, so look rather than reason
- **Cap a full-bleed photo at its own width** — `vendor/augustash/claude-config/memory/preferences/hero-image-blurred-backfill.md`  
  before giving a hero or photo band `background-size:cover`; ultra-wide screens upscale it soft
- **Two options is a checkbox** — `vendor/augustash/claude-config/memory/preferences/two-options-is-a-checkbox.md`  
  before building any control with exactly two choices: a select, an on/off pair, a toggle
- **Video on phones** — `vendor/augustash/claude-config/memory/preferences/video-on-phones.md`  
  building or reviewing any player a visitor presses play on: what a phone does on play, upright, and on close
- **Slider inputs** — `vendor/augustash/claude-config/memory/preferences/slider-inputs.md`  
  building any slider, carousel or sidescroll strip, writing its swipe, or reaching for arrow buttons
- **Scroll reveals come from the centre** — `vendor/augustash/claude-config/memory/preferences/reveal-from-centre.md`  
  staggering a grid, card row or tile wall as it scrolls into view
- **Content width follows Apple** — `vendor/augustash/claude-config/memory/preferences/content-width-apple.md`  
  "what's our content width?", or before capping a text column or a gallery/hero photo
- **Design around sidebars** — `vendor/augustash/claude-config/memory/preferences/design-around-sidebars.md`  
  before laying out a detail page or any two-column page with a narrow info column; Kaza's lean
- **Button hovers deepen the fill** — `vendor/augustash/claude-config/memory/preferences/button-hover.md`  
  before styling any button's hover or focus state, or reaching for an underline or a glow; Kaza's lean
- **Icons over words** — `vendor/augustash/claude-config/memory/preferences/icons-over-words.md`  
  before labelling a control, state or action with a word; Kaza's lean, multilingual by nature
- **Brand colours in admin UI** — `vendor/augustash/claude-config/memory/preferences/brand-colours-in-admin-ui.md`  
  before colouring a widget or control editors use, or reaching for the admin theme's blue
- **Unknown placement means a component** — `vendor/augustash/claude-config/memory/preferences/unknown-placement-is-a-component.md`  
  before wiring content into a fixed spot in a display when the spec doesn't pin where it goes
- **Tables sidescroll, never restack into records** — `vendor/augustash/claude-config/memory/preferences/table-sidescroll-default.md`  
  reach for a scroll cue, not a mobile card layout, whenever a table meets a narrow screen
- **Sidescroll dead zones** — `vendor/augustash/claude-config/memory/preferences/sidescroll-dead-zones.md`  
  a strip that scrolls over its middle but not its edges, or won't drag; also: never hijack a plain vertical wheel
- **Comment style** — `vendor/augustash/claude-config/memory/preferences/comments.md`  
  concise; explain the WHY, skip the obvious
- **Commit messages** — `vendor/augustash/claude-config/memory/preferences/commit-messages.md`  
  before every commit: no Co-Authored-By or session trailers; subject + a tight WHY
- **Run cex before commit rounds** — `vendor/augustash/claude-config/memory/preferences/cex-before-commit.md`  
  before drawing commit boundaries on a Drupal project; the first export after a gap carries other sessions' config
- **Load the design skill when the work has to match something** — `vendor/augustash/claude-config/memory/preferences/use-design-skill.md`  
  when design judgment is left; skip it for prescriptive handed-over values
- **Deliverables are HTML files, not Claude artifacts** — `vendor/augustash/claude-config/memory/preferences/deliverables-as-html-files.md`  
  before publishing a report, audit, findings page or mockup, deciding where a client doc is stored, or a docs connector says to start a doc
- **Sign generated docs with the studio mark** — `vendor/augustash/claude-config/memory/preferences/doc-studio-mark.md`  
  finishing any client or team doc; which mark (AAI A or the Ashen Rayne imagined credit) and where the files live
- **Scratch context** — `vendor/augustash/claude-config/memory/preferences/scratch-context.md`  
  ~/.claude/scratch/ for temporary cross-project context
- **Reset context before new functionality** — `vendor/augustash/claude-config/memory/preferences/reset-context-before-new-work.md`  
  at the boundary between features on a long session; Kaza's ~70% rule
- **git reflog expire --all destroys every stash** — `vendor/augustash/claude-config/memory/preferences/reflog-expire-eats-stashes.md`  
  before any reflog expire, gc --prune, or "remove an unreachable commit" recipe on a working clone
- **Git merge over rebase** — `vendor/augustash/claude-config/memory/preferences/git-merge-not-rebase.md`  
  `pull --no-rebase` by default
- **Fix modules on develop** — `vendor/augustash/claude-config/memory/preferences/module-fixes-on-develop.md`  
  before branching, committing or writing a commit message in a module clone or fork; the rules differ from the consuming project
- **Commit handoff** — `vendor/augustash/claude-config/memory/preferences/commit-handoff.md`  
  before committing or pushing anything; Claude commits in every zone, it's *pushing* that differs
- **Confirm before live terminus** — `vendor/augustash/claude-config/memory/preferences/confirm-before-live-terminus.md`  
  always confirm before terminus against `.live`/`.test`
- **What goes live is already tested** — `vendor/augustash/claude-config/memory/preferences/test-before-live.md`  
  before applying anything to production, or calling a pre-change backup or snapshot a rollback or fallback
- **Don't narrate the deploy** — `vendor/augustash/claude-config/memory/preferences/dont-narrate-the-deploy.md`  
  before listing post-push updb/cim steps; the payload is useful, the procedure isn't
- **Local config in settings.local.php** — `vendor/augustash/claude-config/memory/preferences/local-config-in-settings-local.md`  
  dev-only overrides never go through `cset`/UI
- **Test reminders** — `vendor/augustash/claude-config/memory/preferences/test-reminders.md`  
  surface existing tests when changing covered code, flag coverage gaps
- **Trust contrib tests** — `vendor/augustash/claude-config/memory/preferences/trust-contrib-tests.md`  
  cover only the seam we own; never hit a live external API
- **No time-based test waits** — `vendor/augustash/claude-config/memory/preferences/no-time-based-test-waits.md`  
  wait on the condition, never a fixed delay
- **Time lives in Harvest** — `vendor/augustash/claude-config/memory/preferences/time-lives-in-harvest.md`  
  any question about hours used, budget left or time spent on a project; nothing else records time
- **Transactional email on our account** — `vendor/augustash/claude-config/memory/preferences/transactional-email-on-our-account.md`  
  before pointing a site at the client's existing ESP, or treating the subscription fee as the deciding factor
- **Proactively clean up cruft** — `vendor/augustash/claude-config/memory/preferences/proactive-cleanup.md`  
  offer to fix warnings and dead code near the work, in its own commit
- **A legacy URL's pageviews say nothing about the words in it** — `vendor/augustash/claude-config/memory/preferences/traffic-count-is-not-a-search-signal.md`  
  before citing an old URL's traffic as evidence for a word, a label, a slug or a heading
- **Meter requests to outside services** — `vendor/augustash/claude-config/memory/preferences/meter-outside-requests.md`  
  before scripting more than a few calls to a service we don't run, or on a 429
- **Prove code is dead against its consumers** — `vendor/augustash/claude-config/memory/preferences/prove-code-is-dead.md`  
  before deleting code that looks dead, or concluding a change is a no-op because saved state is unchanged

## Pricing

- **Quote the tooling, not the minutes** — `vendor/augustash/claude-config/memory/pricing/quote-the-tooling.md`  
  before putting hours on a Work row, especially when our module or harness makes the fix quick

## Standards

- **How standards work** — `vendor/augustash/claude-config/memory/standards/how-they-work.md`  
  every update round, before writing a standard, or when a dev wants to override one
- **Outbound call timeouts** — `vendor/augustash/claude-config/memory/standards/outbound-call-timeouts.md`  
  any call to a vendor during a page request; also php-slow led by a third-party call, or workers maxing out
- **Drupal log settings** — `vendor/augustash/claude-config/memory/standards/drupal-log-settings.md`  
  cron logging off, 10,000-row dblog; also a log that reaches back only hours
- **Sitemap base URL** — `vendor/augustash/claude-config/memory/standards/sitemap-base-url.md`  
  every round; also sitemap links on http, on a host that redirects, or on http://default
- **Turnstile replaces antibot** — `vendor/augustash/claude-config/memory/standards/turnstile-replaces-antibot.md`  
  every round on a site with Turnstile; also antibot still installed, or a form left with no challenge
- **Quicklink throttle** — `vendor/augustash/claude-config/memory/standards/quicklink-throttle.md`  
  every round on a site with drupal/quicklink; also workers maxing out in bursts from one visitor

## Accessibility

- **ADA Title II web rule** — `vendor/augustash/claude-config/memory/accessibility/ada-title-ii-web-rule.md`  
  a public-sector client asks whether they meet the requirement, or when reporting their accessibility standing
- **ADA Title I: employers and unions** — `vendor/augustash/claude-config/memory/accessibility/ada-title-i-employment.md`  
  an employer or labor union asks what accessibility law requires of their site, or when reporting their standing
- **Aim for AA, not AAA** — `vendor/augustash/claude-config/memory/accessibility/aa-not-aaa.md`  
  before setting a contrast or accessibility target, or proposing a fix that only AAA would require

## Seo

- **A readable PDF that search engines can't read** — `vendor/augustash/claude-config/memory/seo/pdf-vector-text-ocr.md`  
  a manual extracts only its headings, or `ocrmypdf --skip-text` succeeds and adds nothing

## Css

- **A resting 3D element still paints as a 3D layer** — `vendor/augustash/claude-config/memory/css/3d-transform-at-rest.md`  
  a prism, flip card or cube face renders soft or trims a pixel off its edges at rest; transform: none didn't fix it
- **A close × looks goofy unless it sits on whole pixels** — `vendor/augustash/claude-config/memory/css/close-x-whole-pixels.md`  
  a close, clear or remove × reads thin, soft or off-centre beside other icons; also before drawing one

## Cloudflare

- **WAF rules silently break SSL renewal** — `vendor/augustash/claude-config/memory/cloudflare/waf-blocks-acme-renewal.md`  
  before adding or reviewing any WAF/geo/bot rule; the site looks fine for two months, then every browser rejects it
- **Free Bot Fight Mode can't be skipped by any WAF rule** — `vendor/augustash/claude-config/memory/cloudflare/bot-fight-mode-unskippable.md`  
  an API client gets 403 + HTML while the origin log shows nothing; the skip rule exempting it is a no-op
- **Cloudflare WAF and event tool** — `vendor/augustash/claude-config/memory/cloudflare/waf-rule-tool.md`  
  before hand-rolling Cloudflare API calls, when a valid token reads as Invalid API Token, or for Free-plan rate limiting limits
- **A Single Redirect needs its own token permission** — `vendor/augustash/claude-config/memory/cloudflare/single-redirect-permission.md`  
  a redirect rule 403s on a token that works for everything else; also before pointing a retired domain at its replacement
- **A WAF rule keyed on http.referer inverts** — `vendor/augustash/claude-config/memory/cloudflare/referer-is-not-a-security-condition.md`  
  before gating a rule on referer, or when a bot rule fires far less than the traffic it targets
- **A geo rule challenges cron-job.org, and the job disables itself** — `vendor/augustash/claude-config/memory/cloudflare/geo-rule-blocks-cron-job-org.md`  
  a cron-job.org job gets 403, or a site's external cron silently stopped; also before adding a geo rule
- **A Pantheon site's own loopback arrives through Cloudflare** — `vendor/augustash/claude-config/memory/cloudflare/pantheon-loopback-through-cloudflare.md`  
  before challenging or blocking a cloud ASN (Google Cloud, Azure) on a Pantheon site; also Action Scheduler quietly backing up
- **Pantheon's next-gen GCDN is Cloudflare** — `vendor/augustash/claude-config/memory/cloudflare/pantheon-nextgen-gcdn.md`  
  a Pantheon site moving off Fastly, an integration newly challenged or 403'd, or keeping our zone in front (O2O)
- **Proxying a Pantheon site through Cloudflare** — `vendor/augustash/claude-config/memory/cloudflare/proxying-pantheon-ssl-mode.md`  
  before orange-clouding a Pantheon domain; a 301 to the identical URL; or trusting a rule on a zone that may be DNS-only

## Drupal

- **Drupal caching** — `vendor/augustash/claude-config/memory/drupal/caching.md`  
  cache debugging, session poisoning, Exo component cache, Redis compress_length
- **D11.4 symfony/runtime allow-plugin** — `vendor/augustash/claude-config/memory/drupal/d11-symfony-runtime.md`  
  every web request WSODs after a 11.4 bump while drush still works fine
- **D11 leaves a form's classes off the block wrapper** — `vendor/augustash/claude-config/memory/drupal/d11-block-attributes-not-hoisted.md`  
  forms, newsletters or views blocks styled wrong after a D11 upgrade; a block's CSS hook matches nothing
- **A stored NULL placeholder WSODs every order page on D11** — `vendor/augustash/claude-config/memory/drupal/commerce-log-null-placeholder-d11.md`  
  admin order pages 500 right after a D11 deploy, old and new alike; the data is far older than the outage
- **Cross-version DB pull** — `vendor/augustash/claude-config/memory/drupal/cross-version-db-pull.md`  
  older prod DB into newer code; `updatedb` dies on an unknown `router.alias` column
- **Admin theme change orphans theme-keyed config** — `vendor/augustash/claude-config/memory/drupal/admin-theme-keyed-config.md`  
  the new admin theme "looks wrong": forms sprawl onto two rows, panels render unstyled
- **An empty config object kills cim** — `vendor/augustash/claude-config/memory/drupal/cim-empty-config-object.md`  
  `cim` dies on the same op every run with "delete() on null", and `config:delete` insists the config does not exist
- **config_ignore over a config_split module deadlocks deploy** — `vendor/augustash/claude-config/memory/drupal/config-split-ignore-collision.md`  
  `cim` aborts with "depends on the Y module that will not be installed"
- **An active split whose modules aren't installed empties its folder on export** — `vendor/augustash/claude-config/memory/drupal/config-split-export-wipes-folder.md`  
  `cex` silently blanks the split folder, and the status you'd check to rule it out lies
- **A DB push makes cim uninstall the whole dev split at once** — `vendor/augustash/claude-config/memory/drupal/config-split-db-push-mass-uninstall.md`  
  `cim` dies "terminated abnormally" and half-applied after pushing a local DB to Pantheon; re-running walks it forward
- **A redirect pass built on aliases and hrefs cannot see view paths** — `vendor/augustash/claude-config/memory/drupal/redirect-discovery-misses-view-paths.md`  
  a legacy URL with real traffic 404s and is absent from the redirect batch; nothing was looking for its kind
- **A redirect never fires while its source path still has an alias** — `vendor/augustash/claude-config/memory/drupal/redirect-shadowed-by-alias.md`  
  a correct 301 sits in the table unreachable; retiring a node is three steps, not two
- **Visitor IPs behind Cloudflare** — `vendor/augustash/claude-config/memory/drupal/visitor-ip-behind-cloudflare.md`  
  Drupal logs or flood control show Cloudflare IPs; before pasting the CF-Connecting-IP snippet into settings.php
- **Gating a Drupal file takes three things** — `vendor/augustash/claude-config/memory/drupal/private-file-gate.md`  
  a restricted file still downloads though `file_managed` says `private://`; also after any migration whose source had private files
- **BigPipe is not viable on Pantheon** — `vendor/augustash/claude-config/memory/drupal/bigpipe-pantheon.md`  
  lazy_builder is a no-op there; also how to actually diagnose whether a page caches
- **GTranslate integration** — `vendor/augustash/claude-config/memory/drupal/gtranslate-integration.md`  
  choosing hosted-subdomain vs the subdirectory addon, which saturates PHP-FPM
- **Cache bin that survives drush cr** — `vendor/augustash/claude-config/memory/drupal/persistent-cache-bin.md`  
  keeping a warm store from being wiped by a full cache flush
- **Edge TTL apart from the browser TTL** — `vendor/augustash/claude-config/memory/drupal/edge-ttl-vs-tag-purge.md`  
  giving one page a shorter edge TTL, or the edge a longer one than browsers; and why TTL beats tag-purge
- **A Pantheon listing never purges on a list change** — `vendor/augustash/claude-config/memory/drupal/pantheon-list-tags-never-purge.md`  
  a listing or list-built JSON stays stale at the edge for hours after content edits, while visible items do update
- **A Solr core keeps documents under an old site hash** — `vendor/augustash/claude-config/memory/drupal/solr-stale-site-hash.md`  
  a Search API view returns far more results than the site has content, while status says 100% and clear + reindex change nothing
- **Solr rejects every document with "inconsistent index options"** — `vendor/augustash/claude-config/memory/drupal/solr-inconsistent-index-options.md`  
  an index stuck short of 100% with that 400 on every write, and clear + reindex failing identically
- **A cloned environment reports 100% indexed and returns nothing** — `vendor/augustash/claude-config/memory/drupal/solr-empty-after-content-clone.md`  
  search is dead on a freshly cloned environment while status says 100%; also before trusting search-api:status after any DB copy
- **search_api's post-request indexing dies without a request** — `vendor/augustash/claude-config/memory/drupal/search-api-post-request-indexing-no-request.md`  
  an item saved to index at once stays pending till cron, with isCleanUrl() given null in the PHP log
- **An autocomplete endpoint is a PHP worker per keystroke** — `vendor/augustash/claude-config/memory/drupal/autocomplete-per-keystroke.md`  
  building or reviewing an as-you-type search box, or worker saturation traced to a suggest URL
- **Quicklink at its defaults is a burst of renders per visitor** — `vendor/augustash/claude-config/memory/drupal/quicklink-unthrottled-prefetch.md`  
  workers max out in bursts from one real visitor on a listing after the bots are gone; also any site with drupal/quicklink
- **On a login-walled site every probe is a full render** — `vendor/augustash/claude-config/memory/drupal/login-wall-scanner-probes.md`  
  a log sweep finds no 404s on a site behind anonymous_redirect; also before testing a probe block on ddev
- **Search API / Solr convention** — `vendor/augustash/claude-config/memory/drupal/search-api-solr-convention.md`  
  standard index/server names and the DDEV Solr build; also solr1–solr3 containers still running, or a collection refusing 3 shards
- **A subscriber naming a contrib class in getSubscribedEvents deadlocks deploy** — `vendor/augustash/claude-config/memory/drupal/event-subscriber-contrib-class-deadlock.md`  
  every drush command dies on a missing class right after a deploy, including the import that would fix it
- **An adjustment reaches every gateway, and they disagree on how to read it** — `vendor/augustash/claude-config/memory/drupal/commerce-adjustment-reaches-every-gateway.md`  
  before adding an adjustment to mark or label a charge; also when a gateway refuses an order or bills an amount already inside another
- **setup_future_usage silently removes Affirm and Klarna** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-affirm-setup-future-usage.md`  
  a Stripe method enabled in the dashboard never appears in the Payment Element, with no error anywhere
- **commerce_stripe's checkout integrations key on stock pane ids** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-checkout-pane-ids.md`  
  a payment option renders as a bare gateway-name radio with no card logos; also before renaming a checkout pane
- **A Stripe webhook charges a card in another environment** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-webhook-crosses-environments.md`  
  one checkout produces two succeeded payments seconds apart, the second one bare; also before pointing any environment at a shared Stripe account's webhook
- **The browser return and the webhook do the same work twice** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-return-webhook-race.md`  
  an express order ends on the generic error page but actually placed, or one intent is recorded as two payments while Stripe shows one charge
- **Moving the Stripe Payment Element off the review step** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-return-step-hardcoded.md`  
  Stripe takes the money and Drupal records nothing; the customer lands back on the payment step
- **A Stripe intent outlives the method it was made for** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-intent-survives-gateway-change.md`  
  a second payment radio confirms against the first one's intent; also before adding a Stripe gateway instance
- **An empty Stripe express element usually isn't broken** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-empty-express-element.md`  
  wallets missing or an element measuring zero height; also before trusting a probe element's availablePaymentMethods
- **The order screen and commerce_payment_method.type disagree about wallets** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-wallet-not-in-method-type.md`  
  auditing or reporting Stripe wallet usage programmatically, or a wallet-share query returning zero while the orders show otherwise
- **Narrowing a Stripe intent makes the static method list load-bearing** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-static-method-list.md`  
  before naming payment_method_types on an intent, or when a method enabled at Stripe never reaches checkout
- **commerce_stripe's express checkout fails silently in three places** — `vendor/augustash/claude-config/memory/drupal/commerce-stripe-express-silent-failures.md`  
  an express order places with no email, no street address, or a delivery choice nothing can read back
- **Testing Apple, Google, Amazon Pay and Affirm in sandbox** — `vendor/augustash/claude-config/memory/drupal/stripe-wallet-testing.md`  
  before hunting a wallet button that never appears, ruling out a browser, or a sandbox that wants a credential you do not have
- **PayPal's sandbox only takes cards it generated** — `vendor/augustash/claude-config/memory/drupal/paypal-sandbox-buyer.md`  
  a test card number is refused at checkout, or you need to swap sandbox buyers mid-test
- **An abandoned offsite payment leaves the order locked** — `vendor/augustash/claude-config/memory/drupal/offsite-gateway-abandonment-lock.md`  
  a customer backs out at PayPal or Affirm and returns to an empty cart; also before tidying an order while someone is at a gateway
- **A guest cannot view their own shipment** — `vendor/augustash/claude-config/memory/drupal/guest-order-shipment-access.md`  
  a receipt heading with nothing under it, or a missing address, on guest orders only
- **Submitting forms locally after a live pull** — `vendor/augustash/claude-config/memory/drupal/local-form-submission.md`  
  before submitting forms on ddev: captcha fails on localhost, antibot never unlocks, or Mailpit is empty though watchdog says sent
- **mailsystem resolves a per-module sender before its defaults** — `vendor/augustash/claude-config/memory/drupal/mailsystem-per-module-overrides-defaults.md`  
  one module's mail vanishes with no error while everything else reaches Mailpit
- **A hidden contact Subject breaks every submission on D11** — `vendor/augustash/claude-config/memory/drupal/contact-hidden-subject-d11.md`  
  contact form 500s on submit after a D11 deploy, or messages stored but no email ever arrives
- **The Postmark plugin sends no attachments** — `vendor/augustash/claude-config/memory/drupal/postmark-drops-attachments.md`  
  before ticking a webform email handler's attachments on a Postmark site; the submit throws where Postmark actually sends
- **Commerce's required price blocks every variation save** — `vendor/augustash/claude-config/memory/drupal/commerce-price-required-on-a-catalog.md`  
  an editor ticks a field, presses Save and nothing happens; also before placing a 0.00 placeholder anywhere
- **A fixed media alt still renders the old one** — `vendor/augustash/claude-config/memory/drupal/media-thumbnail-alt.md`  
  an alt corrected on the media entity while cards and product pages keep printing the old text
- **A scheduled transition with no state loops forever** — `vendor/augustash/claude-config/memory/drupal/scheduler-scmi-revision-loop.md`  
  cron warns "Unpublishing failed … returned a failure code" every run; a node with tens of thousands of revisions
- **Webforms are live-only config** — `vendor/augustash/claude-config/memory/drupal/webforms-live-only-config.md`  
  before reading a form's setup from `config/`, or when a webform fix we remember has no trace in git
- **Webform drops '#attached' from an element's YAML** — `vendor/augustash/claude-config/memory/drupal/webform-element-attached-dropped.md`  
  a field renders with its data attributes and nothing listening to them
- **entity_print saves a failed render as an empty PDF** — `vendor/augustash/claude-config/memory/drupal/entity-print-empty-pdf.md`  
  a generated PDF opens blank and is 0 bytes on disk while the log says it was created; also before a PHP or core upgrade on a wkhtmltopdf site
- **Drupal PHPUnit testing** — `vendor/augustash/claude-config/memory/drupal/phpunit-testing.md`  
  DDEV setup; D9/10 vs D11 phpunit.xml; PHPUnit 11 metadata; fixtures that pass or fail for the wrong reason
- **Unticking the last facet reloads the page unchanged on D11.4** — `vendor/augustash/claude-config/memory/drupal/facets-last-filter-d11-4.md`  
  the only active filter won't deselect, but deselects fine once a second filter or any query param is present
- **An exposed taxonomy filter reads as a list that repeats** — `vendor/augustash/claude-config/memory/drupal/exposed-taxonomy-filter-options.md`  
  a views dropdown restarts alphabetically partway down, or offers terms with no content; also before trusting #default_value in an exposed form alter
- **A required element with no #title announces an empty error** — `vendor/augustash/claude-config/memory/drupal/form-element-title-drives-error-message.md`  
  an alert region renders blank, or a field reads as just "edit, required"
- **Drupal ajax buttons fire on mousedown** — `vendor/augustash/claude-config/memory/drupal/ajax-buttons-fire-on-mousedown.md`  
  a scripted reproduction comes back clean while the developer hits the bug every single time by hand
- **Drupal Nightwatch testing** — `vendor/augustash/claude-config/memory/drupal/nightwatch-testing.md`  
  Selenium setup and tag-scoped runs; also "tab crashed" mid-suite, a wait that never waits, or a suite flaky only on clicks
- **Playwright UI test writing** — `vendor/augustash/claude-config/memory/drupal/playwright-testing.md`  
  serial runs, condition waits, warm caches first
- **Deploy hooks run alphabetically, not in file order** — `vendor/augustash/claude-config/memory/drupal/deploy-hook-order.md`  
  chained deploy hooks that worked on dev misfire on live, where they all ran together
- **Update-hook testing** — `vendor/augustash/claude-config/memory/drupal/update-hook-testing.md`  
  when an update hook deserves an update-path test and when it doesn't
- **Test tag/group convention** — `vendor/augustash/claude-config/memory/drupal/test-tags.md`  
  `aai` vs `ar` umbrella tag + module sub-tag, and how to tell which a site is
- **GTM pixel conversions stop after google_tag 2.1.0** — `vendor/augustash/claude-config/memory/drupal/google-tag-gtm-event-order.md`  
  Meta or TikTok Purchase/ViewContent missing while the dataLayer is right; also any google_tag bump on a GTM-only container
- **Cross-project patches** — `vendor/augustash/claude-config/memory/drupal/patches.md`  
  index of reusable local .patch files and vetted remote URLs
- **Pantheon's code log runs ahead of the build** — `vendor/augustash/claude-config/memory/drupal/pantheon-build-lag.md`  
  a deploy or post-deploy script straight after a push reports success against the previous code
- **Pantheon robots.txt** — `vendor/augustash/claude-config/memory/drupal/pantheon-robots-txt.md`  
  custom disallow rules via Composer scaffold append
- **PhotoSwipe from a CDN can take the whole page's JS down** — `vendor/augustash/claude-config/memory/drupal/photoswipe-cdn-kills-bundle.md`  
  one visitor says the site doesn't load, or loads and won't respond, on a VPN, blocker or privacy settings, and nobody can replicate it
- **`%2e` in a path runs PHP on Pantheon** — `vendor/augustash/claude-config/memory/drupal/pantheon-encoded-dot-php.md`  
  `/index%2ephp/` links in cached menus, or a scanner reaching `settings%2ephp`; ddev won't reproduce it
- **Favicon 404 cluster with the icons all present** — `vendor/augustash/claude-config/memory/drupal/favicon-docroot-icons.md`  
  thousands of icon 404s while the generated set sits there serving 200s; don't patch the module
- **Pantheon Quicksilver cache warmer** — `vendor/augustash/claude-config/memory/drupal/pantheon-quicksilver-cache-warmer.md`  
  deploy hook that pre-curls heavy pages to beat the cold-cache dogpile
- **Cron off-path page_cache re-prime** — `vendor/augustash/claude-config/memory/drupal/page-cache-cron-reprime.md`  
  keeping an uncacheable form page warm through a mid-day cache eviction
- **Cloudflare tracking params** — `vendor/augustash/claude-config/memory/drupal/cloudflare-tracking-params.md`  
  handle in drupal_cache_protection, not CF cache rules
- **Cachetags garbage collection** — `vendor/augustash/claude-config/memory/drupal/cachetags-garbage-collection.md`  
  the cachetags table has no GC and grows unbounded
- **A node access rebuild permanently caches every listing empty** — `vendor/augustash/claude-config/memory/drupal/node-access-rebuild-empties-listings.md`  
  listings show their empty message while the content plainly exists; reads as content loss or a stalled search index
- **Exo list "Enhanced Cache" keys on almost nothing** — `vendor/augustash/claude-config/memory/drupal/exo-list-enhanced-cache.md`  
  before ticking Enhanced Cache on an entity list; also when every page shows the results of whichever one was hit first
- **An exo modal whose class is another modal's id is deleted** — `vendor/augustash/claude-config/memory/drupal/exo-modal-class-collision.md`  
  a modal in the server HTML is missing from the DOM and its trigger does nothing; also before giving modals a shared class
- **Exo optional link field** — `vendor/augustash/claude-config/memory/drupal/exo-alchemist-optional-link.md`  
  `required: FALSE` is a no-op on a link field
- **Exo modifier checkbox + class** — `vendor/augustash/claude-config/memory/drupal/exo-alchemist-modifier-checkbox.md`  
  adding a per-instance toggle that emits a class
- **Exo slider mobile overflow** — `vendor/augustash/claude-config/memory/drupal/exo-alchemist-slider-mobile-overflow.md`  
  a slider that overflows on mobile only
- **exo_icon breaks kernel tests** — `vendor/augustash/claude-config/memory/drupal/exo-icon-kernel-tests.md`  
  a KernelTestBase fatals on a missing `node_type`, or enabling commerce_rug dies on a cascade of unrelated missing plugins
- **Every hierarchical select on the site renders empty** — `vendor/augustash/claude-config/memory/drupal/shs-d11-bundle-cache-tags.md`  
  shs options vanish across bundles with the data intact; the form shows no error, the AJAX endpoint 500s
- **charts 5.2.4 moved data-chart** — `vendor/augustash/claude-config/memory/drupal/charts-data-chart-moved.md`  
  custom chart colours or types quietly revert after a charts bump, with #attributes warnings per chart
- **Detecting a click into a cross-origin iframe** — `vendor/augustash/claude-config/memory/drupal/cross-origin-iframe-click-detection.md`  
  reacting to a click inside a third-party embed; also when a focus-based handler works on first load and dies after a refresh
- **A third-party map iframe eats one-finger page scroll** — `vendor/augustash/claude-config/memory/drupal/third-party-iframe-touch-scroll-trap.md`  
  embedding a vendor map or similar interactive iframe; on a phone the page can't be scrolled past it, and exo has nothing to reuse
- **An inline head script is HTML-escaped, so >= and && break it** — `vendor/augustash/claude-config/memory/drupal/html-head-inline-script-escaped.md`  
  a pre-paint gate silently stops running after you add a comparison or an AND; what you see is the feature misbehaving
- **Vimeo background=1 embed param** — `vendor/augustash/claude-config/memory/drupal/vimeo-background-param.md`  
  a 403 on the player URL that looks like a privacy setting
- **Serving a background video at more than one size** — `vendor/augustash/claude-config/memory/drupal/responsive-background-video.md`  
  handing a phone a smaller clip than a desktop; also before believing MDN that `media` does nothing on a `<video>` source
- **LiveChat widget click-trap** — `vendor/augustash/claude-config/memory/drupal/livechat-click-trap.md`  
  "menu broken in normal Chrome, fine in private" from an oversized chat container
- **LiveChat from your own trigger** — `vendor/augustash/claude-config/memory/drupal/livechat-custom-launcher.md`  
  putting chat in a menu instead of the floating bubble; also a chat window that opens with its title bar off-screen

## Augustash internal modules

- **POM plans** — `vendor/augustash/claude-config/memory/pom/levels.md`  
  at the start of every update round, and before offering a client a higher maintenance plan; who is on POM+

## Ashenrayne

- **AshenRayne sites** — `vendor/augustash/claude-config/memory/ashenrayne/sites.md`  
  at the start of a round on an AshenRayne site; which sites they are and the few things that differ from August Ash
- **AshenRayne hosts its docs** — `vendor/augustash/claude-config/memory/ashenrayne/doc-hosting.md`  
  sending a client doc on an AshenRayne Drupal site, or collecting a credential through one; the ar_docs commands

## Augustash internal modules

- **Augustash repositories** — `vendor/augustash/claude-config/memory/augustash/repositories.md`  
  GitHub orgs to check before building from scratch; also who a handle is, before naming a module's maintainer
- **Deploys run through launcher** — `vendor/augustash/claude-config/memory/augustash/launcher-deploy.md`  
  before any Pantheon deploy, or reaching for raw `terminus env:deploy`; the tool, its invocation, and running live when asked
- **Neo module skills sync** — `vendor/augustash/claude-config/memory/augustash/neo-skills-sync.md`  
  after bumping a neo module, the project's `.claude/skills/` copies still hold the old text
- **Alchemist layout Save needs a second click** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-layout-save-confirm.md`  
  edits sit in a draft behind a confirm modal; reads exactly like a persistence bug
- **neo_alchemist seeds props with schema examples** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-example-seeding.md`  
  content on the page nobody authored; editors see repeater rows they never created, or examples you deleted still showing as defaults
- **The 'default' option discards stored media values** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-option-default-discards-value.md`  
  an image/file/video prop you demonstrably wrote renders the component's example instead; storage looks correct
- **neo_alchemist heading anchors derive from the title** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-heading-anchor-override.md`  
  a stored anchor is ignored, so re-wording a heading silently moves its id
- **Saving a neo_component wipes every prop plugin on the shape** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-plugin-settings-wipe.md`  
  before removing one plugin programmatically, or when one you never touched disappears
- **A builder-written value the editor rejects makes a component unsaveable** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-builder-value-blocks-editor.md`  
  a component renders fine but its save never returns to layout level, naming no field; also before adding an enum
- **Editor chrome must not sit in the preview's document flow** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-preview-overlay-scroll-loop.md`  
  an Alchemist preview that visibly shakes or rings; also before drawing or animating anything over one
- **Registering a theme SDC with Alchemist in code** — `vendor/augustash/claude-config/memory/augustash/neo-alchemist-component-registration.md`  
  a placed component renders nothing with nothing logged, or a later command dies in EntityBase.php
- **neo_color scheme tokens and the :root bake** — `vendor/augustash/claude-config/memory/augustash/neo-color-scheme-token-resolution.md`  
  a custom property declared at `:root` won't recolor inside a scheme
- **Neo's base.css out-ranks the theme on form buttons** — `vendor/augustash/claude-config/memory/augustash/neo-base-css-button-specificity.md`  
  a theme rule on a submit button half-applies, with no `!important` and nothing visibly overriding it
- **Neo component-spacing ramp is bottom-heavy** — `vendor/augustash/claude-config/memory/augustash/neo-component-spacing-ramp.md`  
  sections read as run together on mobile while desktop looks right
- **neo spacing is a token plus an application** — `vendor/augustash/claude-config/memory/augustash/neo-component-spacing-collapse.md`  
  same `spacing` value reads as a bigger gap inside a region; choosing `my-` vs `py-component`
- **Neo image derivatives are AVIF on D11.2+** — `vendor/augustash/claude-config/memory/augustash/neo-image-avif-on-d11-2.md`  
  link previews break site-wide after an 11.2 bump while every image still looks right in a browser
- **component:// srcs get no image style** — `vendor/augustash/claude-config/memory/augustash/neo-image-local-src-no-derivatives.md`  
  images that load slowly, or a naturalWidth far bigger than the slot, while the twig plainly asks for a crop
- **A spent neo-animate reveal seals a stacking context** — `vendor/augustash/claude-config/memory/augustash/neo-animate-identity-transform-stacking.md`  
  a sibling won't layer between two children no matter what z-index it gets
- **Neo's metatag defaults leave the social tags unresolvable** — `vendor/augustash/claude-config/memory/augustash/neo-metatag-description-slogan.md`  
  a share card titled with a heading from mid-page, one meta description site-wide, or none; also before setting a site slogan
- **neo_modal focus on close, and why not inert** — `vendor/augustash/claude-config/memory/augustash/neo-modal-no-inert.md`  
  closing a neo modal drops focus on <body>; also before making a page inert to trap focus
- **neo_icon renders an empty span for a style-prefixed id** — `vendor/augustash/claude-config/memory/augustash/neo-icon-id-prefix.md`  
  an icon silently renders empty; also before pasting what `neoi-list` prints
- **drupal_cache_protection** — `vendor/augustash/claude-config/memory/augustash/drupal_cache_protection.md`  
  tracking-param strip/redirect, plus the facets, search, node_access and empty-listing submodules; also before acting on a listing report, when its robots rules are missing from robots.txt, or a custom f[] param 400s
- **recently_read (augustash fork)** — `vendor/augustash/claude-config/memory/augustash/recently-read.md`  
  a fork we own; never re-sync with upstream, the divergence is the point
- **A carried fix that conflicts may be obsolete** — `vendor/augustash/claude-config/memory/augustash/carried-fix-obsolete-check.md`  
  before resolving a merge conflict on a local fix carried against a fast-moving upstream, or rebasing one forward
- **Internal package distribution** — `vendor/augustash/claude-config/memory/augustash/internal-package-distribution.md`  
  before committing any `.claude/skills` copy, or when a Pantheon build fails on a modified `.claude/skills/**`; also the dirty-vendor trap
- **Pantheon Secrets** — `vendor/augustash/claude-config/memory/augustash/pantheon-secrets.md`  
  terminus secrets vs the legacy secrets.json; also when a per-env set errors that the secret does not exist, or a PEM value refuses to set
- **ddev-drupal Pantheon site var** — `vendor/augustash/claude-config/memory/augustash/ddev-drupal-pantheon-site-var.md`  
  three generations of site/env var names in `.ddev/config.yaml`; also a dev who keeps restoring the old names for `ddev pull pantheon`
- **ddev exec expands your variables before bash sees them** — `vendor/augustash/claude-config/memory/augustash/ddev-exec-var-expansion.md`  
  a `bash -c` dies on "X: unbound variable" one line after you set X, or a script you just wrote 127s as not found
- **ddev gulp's ddev/ddevWatch tasks die on an opaque JSON error** — `vendor/augustash/claude-config/memory/augustash/ddev-gulp-in-container.md`  
  a gulp task fails with "Unexpected token 'Y'... is not valid JSON" and nothing names ddev as the cause
- **`db` can be another project's database** — `vendor/augustash/claude-config/memory/augustash/ddev-db-host-crosses-projects.md`  
  before drush, wp-cli or tests right after a ddev restart or DB crash; also a wrong DB version, or functional tests failing at login
- **ddev db pull guard** — `vendor/augustash/claude-config/memory/augustash/ddev-db-pull-guard.md`  
  hesitating to `ddev restart` in case the post-start pull clobbers your local database; it won't
- **ddev-wordpress WP Engine gate** — `vendor/augustash/claude-config/memory/augustash/ddev-wordpress-wpengine-gate.md`  
  what it rewrites in wp-config.php and .gitignore on every composer update
- **WP Engine git deploy** — `vendor/augustash/claude-config/memory/augustash/wpengine-git-deploy.md`  
  reconcile live plugin drift before deploying or the push reverts it
- **ddev-setup post-update-cmd wiring** — `vendor/augustash/claude-config/memory/augustash/ddev-setup-post-update-cmd.md`  
  the hook set via `ddev composer config --json` fails to autoload
- **Release watch** — `vendor/augustash/claude-config/memory/augustash/release-watch.md`  
  installing the morning check for critical client releases, or a red 🚨 in your status line
- **New Relic audit tool** — `vendor/augustash/claude-config/memory/augustash/newrelic-audit-tool.md`  
  NerdGraph puller + report generator for Pantheon worker-saturation exhibits

## Chat

- **Text (LiveChat) Customer Chat API in your own window** — `vendor/augustash/claude-config/memory/chat/text-customer-chat-api.md`  
  wiring Text/LiveChat live chat into your own UI; a reader token 401s `identity_exception`, or availability reads online with nobody there
- **Anthropic PHP SDK in a WordPress plugin** — `vendor/augustash/claude-config/memory/chat/anthropic-php-sdk-wordpress.md`  
  adding the Claude SDK to a WordPress plugin; "No PSR-18 HTTP client" on the first call, or deciding where its 24 MB vendor lives

## WordPress

- **FoundationPress header breaks on wide portrait windows** — `vendor/augustash/claude-config/memory/wordpress/foundationpress-portrait-header.md`  
  a desktop window taller than wide shows the hamburger beside the full menu and loses search; also CSS changes reaching visitors a week late
- **WooCommerce Pantheon cache** — `vendor/augustash/claude-config/memory/wordpress/woocommerce-pantheon-cache.md`  
  cart cookies bust edge cache site-wide; before installing the fix, check it is even reachable and read the safety interaction
- **EBizCharge 11 upgrade traps** — `vendor/augustash/claude-config/memory/wordpress/ebizcharge-11-upgrade-traps.md`  
  after upgrading EBizCharge from 5.x; also customers can't type a card, can't untick Save Card, or checkout looks faded
- **WooCommerce purchase gate seams** — `vendor/augustash/claude-config/memory/wordpress/woocommerce-purchase-gate-seams.md`  
  forcing login before purchase takes four hooks, only one of them a real rule
- **WooCommerce Back button re-adds to cart** — `vendor/augustash/claude-config/memory/wordpress/woocommerce-add-to-cart-resubmit.md`  
  a customer's cart quantity doubles or a removed item returns "on its own"; reads as caching, isn't
- **LearnDash closed-course button URL** — `vendor/augustash/claude-config/memory/wordpress/learndash-closed-course-button-url.md`  
  a closed course's buy button points at live from every other environment
- **WP security-header CSP silently breaks analytics** — `vendor/augustash/claude-config/memory/wordpress/rsssl-csp-enforce-analytics.md`  
  analytics cliffs overnight while the site looks fine; two header plugins intersect
- **Pass CSP Evaluator on WordPress with nonce + strict-dynamic** — `vendor/augustash/claude-config/memory/wordpress/csp-nonce-strict-dynamic.md`  
  clearing the `script-src` HIGH without a host allowlist, and where WP leaks un-nonced inline scripts
- **AIOSEO writes llms.txt as a static file** — `vendor/augustash/claude-config/memory/wordpress/aioseo-llms-txt-static-file.md`  
  production serves your local .ddev.site URLs; also any plugin generating a file into the web root
- **terminus wp returns no output at all** — `vendor/augustash/claude-config/memory/wordpress/wp-cli-silent-on-pantheon.md`  
  WP-CLI commands exit 0 printing nothing, or eval-file silently does nothing; check before any destructive run
- **Object Cache Pro survives a database clone** — `vendor/augustash/claude-config/memory/wordpress/object-cache-survives-db-clone.md`  
  wp-admin and get_option() show pre-clone settings, and the site behaves that way too; also before guarding a destructive script on an option
- **A plugin calling the site on itself holds PHP workers** — `vendor/augustash/claude-config/memory/wordpress/background-loopback-holds-workers.md`  
  max_children clumps while staff edit; slow log parked in wp_remote_post; SearchWP indexing on a small Pantheon plan
- **WordPress robots.txt on Pantheon** — `vendor/augustash/claude-config/memory/wordpress/robots-txt-on-pantheon.md`  
  before changing robots rules on a WordPress site, or a rule that shows in robots.txt yet crawlers ignore
- **PHP session GC never runs on Pantheon** — `vendor/augustash/claude-config/memory/wordpress/pantheon-session-gc-never-runs.md`  
  the database is mostly one session table; also before reserving a quiet window to rebuild a bloated table
