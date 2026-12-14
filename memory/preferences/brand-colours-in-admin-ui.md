---
name: brand-colours-in-admin-ui
description: Editor-facing UI we build uses the client's brand palette and gradients, hovers included, not the admin theme's blue
metadata:
  type: feedback
---

**Controls we build for editors wear the client's brand, not the admin theme's.** Fills, lit states, hovers and
focus all come from the site's own palette, and where the theme has gradients for its colours, filled controls use
them. Claro's `#003ecc` blue and its green focus ring are not ours to reuse. Kaza, MSP hours widget (2026-12-14):
"use branding colors everywhere… use the blue gradients", then "hovers use their brand as well".

**Why:** the editor is working on the client's site; a widget in Claro blue reads as a stock Drupal form, and one in
the airport's navy reads as part of their product. It also keeps one palette to maintain.

**How to apply:**
- Take the values from the front theme's colour config (on MSP, `msp_airport/sass/config/_colors.scss` and the
  `msp-gradient()` map), and copy the gradient stops **as compiled**: the Sass colour functions don't exist in a
  module's plain CSS. Declare them once as custom properties at the widget's root.
- Hovers use the element's own brand colour, and filled buttons get the house hover
  ([button-light-hover](button-light-hover.md)) over the gradient.
- An SVG `fill` can't take a CSS gradient: paint a lit round icon with the button's `border-radius: 50%` background
  and step the SVG ring aside.
- Neutral greys (input borders, muted text) can stay the admin theme's, so the control still sits in the form.
