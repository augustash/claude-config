---
name: button-hover
description: Kaza's lean for button hovers: the fill deepens on hover and focus; no glow, no underline
metadata:
  type: feedback
---

**A button's hover deepens its own fill.** Hover and `:focus-visible` darken the background a step (about 8%, Sass
`darken($color, 8%)`), or move it to a set colour where a pairing calls for one. No underline, and no light glow.

**History.** From 2026-12-11 the house hover was a white radial glow sliding onto the button from the upper left. Kaza
dropped it everywhere on 2026-12-17 ("I don't like that light glow, we can just get rid of that"). The contrast pass
on MSP had just shown the problem: settled, the glow put roughly 40% white under a label's first letters, taking
white text on cerulean or chathams to 1.7–3.2:1, under AA. Dark labels on light fills survived it; white labels never
did. Don't bring the glow back.

**Why:** an underline on a pill reads as a text link wearing a costume. A fill change is the plain signal, and it keeps
the label's contrast measurable: check the label against the hover fill as well as the resting one. A darker fill
only ever helps a white label; for a dark label, check that the darkened fill still clears 4.5:1.

**How to apply:**
- One mixin, applied to every button in the family ([[style-rules-cover-ground]]). On MSP it's
  `msp-button-hover($color, $hover: darken($color, 8%))` in `utils/mixins/_button-hover.scss`.
- Restate `background-color` in the hover; a site-wide `.button:hover { background: … }` shorthand otherwise wins.
- Give `:focus-visible` the hover state, and drop the transition under `prefers-reduced-motion`.
