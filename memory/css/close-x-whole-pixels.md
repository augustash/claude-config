---
name: A close × looks goofy unless it sits on whole pixels
description: "A × (close, clear, remove) reads thin, soft or off-centre next to other icons, though it's a perfectly good icon. It's the pixel grid, not the drawing: scaled-down artwork and fractional button and dialog positions put its strokes between pixels."
type: reference
---

# A close × looks goofy unless it sits on whole pixels

A × is two thin diagonals meeting in the middle. Most icons hide a half-pixel error in their
curves and mass; a × shows it at once: one stroke heavier than the other, the cross not quite
centred, the whole thing thinner and greyer than the icons beside it. Team developers have hit
this repeatedly ("adding an x had an odd look to it"), and each time it was the pixel grid, not
the icon.

## Where the fractions come from

Each of these on its own is enough. They usually stack:

- **Artwork drawn on a bigger grid and scaled down.** A 24-unit × with a 2.2 stroke shown at
  16px has a 1.47px stroke and line ends on fractions of a pixel.
- **A button sized in rem that isn't a whole pixel.** 2.4rem is 38.4px, 2.1rem is 33.6px, so the
  icon centred inside starts at x.2 or x.8.
- **Whatever holds the button is centred by the browser.** A modal `<dialog>`, a centred panel:
  with the scrollbar taken the viewport is often an odd width, so the container starts at .5.
  A dialog's height also changes with its content, so its vertical fraction changes too.

## The fix

All three, or the last one still wins:

1. **Draw the × at the size it shows**, with its ends on whole pixels: a 16×16 viewBox,
   `M4 4l8 8M12 4l-8 8`, `stroke-width: 2`, round caps, and pin the rendered size to exactly
   16px so no general "button icon" rule resizes it.
2. **Size and place its button in whole px**: 40px square 12px in from the corner puts a 16px
   icon at 12px. Even button minus even icon, divided by two, stays whole.
3. **Snap a browser-centred container** after it opens, and again whenever its content changes
   height:
   `el.style.translate = ''; const r = el.getBoundingClientRect(); el.style.translate =
   \`${Math.round(r.left) - r.left}px ${Math.round(r.top) - r.top}px\`;`

Verify with `getBoundingClientRect()` on the `<svg>` itself: left and top should be integers.
Then look at it at 2× density to be sure, since that's the same check a Retina screen makes.

First worked out on MSP: the hours widget's Closed × (December 2026) and the Eat, Shop, Relax
"Where are you?" dialog.

Related: [[3d-transform-at-rest]], another way a component lands its edges between pixels.
