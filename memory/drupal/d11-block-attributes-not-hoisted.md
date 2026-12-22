---
name: d11-block-attributes-not-hoisted
description: D11 core stopped moving a block's form or view #attributes onto the block wrapper, so theme CSS written against the wrapper breaks silently on forms, newsletters and views blocks after the upgrade.
metadata:
  type: reference
---

# D11 leaves a form's classes on the form, not the block

Up to D10, `BlockViewBuilder::preRender()` moved the block content's `#attributes` onto the
block wrapper, whatever the content was. In D11 (absent in 10.6.18, present in 11.4) it only
does that when the content has neither `#type` nor `#theme`, or when the plugin sets
`#wrapper_attributes`. A form (`#type => form`) or a views block (`#type => view`) now keeps
its classes on itself.

So a theme that styled `.contact-message-<form>-form .contact-form__panel`, or put a
negative margin on `.contact-message-sitewide-form` to pull a whole block up, now matches
nothing, or matches the `<form>` inside the panel instead. Nothing errors. It reads as
unrelated CSS damage, scattered across pages, months after the upgrade.

Seen on MSP (2026-12-21), two months after its D11 deploy: Contact Us stacked its heading
over the form and lost its pull-up into the header, and the footer newsletter turned into a
boxed card with visible labels on every page. The client noticed only the first.

## Fix

Restore the D10 behaviour in the theme's `hook_preprocess_block()` rather than rewriting
selectors one by one. The CSS was written for that structure, and one change covers every
affected block:

```php
if (!empty($variables['content']['#attributes'])) {
  $variables['attributes'] = NestedArray::mergeDeep($variables['attributes'], $variables['content']['#attributes']);
  unset($variables['content']['#attributes']);
}
```

Move the attributes, don't copy them: a rule such as `margin-top: -60px` on the form's
class would otherwise apply twice.

## Finding the blast radius

To list the blocks affected, build each enabled block of the default theme as anonymous
and keep those whose content has `#attributes`, has `#type` or `#theme`, and has no
`#wrapper_attributes`. Then compare the pages they sit on, live against local, by element
geometry rather than by eye. On MSP that was 12 blocks: forms of every kind, plus
`views-element-container` on 6 views blocks, which happened to render identically.
