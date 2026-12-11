---
name: button-light-hover
description: Kaza's lean for button hovers: no underline and no darken; light catches the button from above-left
metadata:
  type: feedback
---

**A button's hover is light catching it from above and to the left.** It isn't an underline, and the colour doesn't
darken. A soft white glow slides onto the button's own colour, centred on its top edge a little in from the left.
Kaza chose it on MSP (2026-12-11), first for the yellow pill buttons, and then said he likes "that general idea for
our button hovers".

**Why:** darkening on hover makes a bright button look dimmed, and an underline on a pill reads as a text link wearing
a costume. Light from above-left reads as the button lifting toward the visitor.

**How to apply:**
- Put the glow **in the background layer, not a `::before`**. A submit is often an `<input>`, which can't carry a
  pseudo-element; MSP's prebook "Search Parking" is one. Layer a radial gradient over `background-color`, at double
  size, parked off the upper-left at rest. Hover slides it on by moving `background-position`. Gradients themselves
  don't transition, but position does.
  ```scss
  background-color: $color;
  background-image: radial-gradient(circle at 10% 0%, rgba(#fff, 0.6), rgba(#fff, 0) 30%);
  background-size: 200% 200%;
  background-repeat: no-repeat;
  background-position: 100% 100%;            // rest: glow off the button
  transition: background-position 0.4s ease-out;
  &:hover, &:focus-visible { background-position: 0 0; }
  ```
- `10% 0%` puts the light on the top edge. Kaza moved it up from `10% 10%`, which sat inside the corner and read as
  a spot instead of light. To make it feel more overhead, move it right along the top edge (`25% 0%`). The brightness
  is the `0.6`, and the spread is the `30%`.
- Give `:focus-visible` the lit state too, and drop the transition under `prefers-reduced-motion`.
- Restate `background-color` in the hover. A site-wide `.button:hover { background: … }` shorthand otherwise wipes the
  gradient layer.
- Make it one mixin and apply it to every button in the family; see
  [style-rules-cover-ground](style-rules-cover-ground.md). On MSP it's `msp-light-hover()` in the theme's
  `utils/mixins/_light-hover.scss`.
