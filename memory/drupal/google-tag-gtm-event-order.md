---
name: google-tag-gtm-event-order
description: google_tag 2.1.0 on a GTM-only container queues its page-load events ahead of gtm.js, so GTM pixel tags (Meta, TikTok) fire before their base code and fail silently
metadata:
  type: project
---

# google_tag 2.1.0 sends GTM its events before the page load

**Symptom.** A client reports their Meta (or TikTok) purchase conversions stopped. The site looks
fine, the dataLayer holds a correct `purchase` / `view_item` with the right values, and GTM is
loading. But the vendor gets only its PageView: no Purchase and no ViewContent. Add-to-cart still
arrives, so the integration looks only partly broken. Found on Sisal on 2026-12-21, about three
weeks after the 2.1.0 bump went live. That data can't be recovered, which is why this is worth
checking on every site.

**Who's exposed.** A site on `drupal/google_tag` 2.1.0 whose container has a GTM ID but no
gtag ID (`G-…`), with module events enabled (commerce, webform, login…), and GTM tags that call a
vendor global (`fbq`, `ttq`, …) from Custom HTML. Those tags run on the module's event, and the
vendor's base-code tag runs on GTM's **All Pages** (`gtm.js`) trigger.

## Why it breaks

GTM processes the data layer in order and fires All Pages tags on the `gtm.js` entry. The
module's `gtag.js` runs before its `gtm.js`, so the page-load events sit at index 0, ahead of the
`gtm.js` marker. GTM handles `purchase` first, the Purchase tag calls `fbq` before the base tag
has defined it, and that throws inside GTM's sandbox with nothing logged.

2.0.9 masked it by pushing `gtag('js')` first, which GTM also treats as a page load. Upstream
[#3579188](https://www.drupal.org/node/3579188) ("Send events for GTM-only containers") dropped
that push when there's no gtag ID, for consent-ordering reasons. It was framed as a bug fix with
no API change listed. Unpatched 2.0.9 never sent GTM-only events at all, so the sites hit are
the ones that had a local patch removing that guard. Sites without one get the bug the first
time their events reach GTM.

Ruled out along the way: GTM *does* process gtag-style events queued before it loads (an
`event_callback` fires in every ordering), and adding back `js` alone in isolation looked like
no change, because a later plain event clears `eventModel` so reading it afterwards proves
nothing. Test with `event_callback`, and check whether `fbq` exists at the moment GTM reads the
event params.

## Fix

Local patch `patches/google_tag-2.1.0-gtm-event-order.patch` (see [[patches]]). With no gtag ID
and GTM's page-load marker not yet queued, `gtag.js` hands its events to `gtm.js`, which sends
them right after pushing the marker. It doesn't depend on DOMContentLoaded, because Cloudflare
Rocket Loader rearranges script timing. A site already carrying its own google_tag patch over
`js/gtag.js` (Sisal's adds a DOM `CustomEvent` dispatch) needs the change folded into that
patch instead. The other option is GTM-side tag sequencing ("fire the base tag before this
one"), but that needs container access and has to be set up per tag and per vendor.

Not yet filed upstream. Once it's released there, drop the patch and delete this note.

## Checking a site

- In GTM: `curl https://www.googletagmanager.com/gtm.js?id=GTM-XXXX` and look for `fbq(`/`ttq.`
  inside Custom HTML tags triggered on commerce events, with the base tag on `gtm.js`.
- On live: load a product page and read what the vendor's beacon actually carries (Meta:
  POST `facebook.com/tr/`, form field `ev`). ViewContent goes out the same way as Purchase, so
  it's a safe stand-in that needs no order.
- **After any google_tag bump, check the vendor's beacon, not the dataLayer.** Sisal's
  December check confirmed correct payloads in the dataLayer and shipped this bug.
