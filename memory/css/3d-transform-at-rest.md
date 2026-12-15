---
name: A resting 3D-transformed element still paints as a 3D layer
description: "A prism, flip card or cube face that sits face-on at rest still renders soft, or trims a pixel off its edges (circles go flat on one side), in Firefox. Removing the transform isn't enough: perspective, preserve-3d and hidden backfaces keep it a 3D layer."
type: reference
---

# A resting 3D element still paints as a 3D layer

A component that turns in 3D (a prism of questions, a flip card, a cube) usually spends almost
all its life *at rest*, face-on, where its transforms add up to nothing. It still renders worse
than a flat box: text and 1px borders go soft, and things on the face lose a pixel along an
edge. A selected circular chip came out flat along its top. The face was never clipped in
layout: `elementFromPoint` on the cut pixel returned the chip itself.

It shows where the face lands on a fractional pixel, which is common: a centred container
starts at x = 56.5 on a 1,280px window. Whether a given developer sees it depends on window
size and density, so it reproduces on one machine and not the next. Firefox 2026, Retina, no
zoom.

## The trap

The obvious fix, `transform: none` on the resting state, isn't enough. What makes the browser
composite a separate 3D layer is the *context*, and each of these keeps it alive with the
transform gone:

- `perspective` on the parent (the stage)
- `transform-style: preserve-3d` on the rotating element
- `backface-visibility: hidden` on the faces

Removing only the transform fixed the softness at some sizes and left the flat-edged circles at
others. All three had to go.

## The pattern

3D only while it moves. A class goes on when a turn finishes (a timeout matching the
transition, immediately under reduced motion) and comes off just before the next one:

```scss
.prism.is-settled {
  transform: none;
  transform-style: flat;
  transition: none;            // or the flattening itself animates as a spin

  .face { backface-visibility: visible; transform: none; }
  .face[inert] { visibility: hidden; }   // only the front face shows
}
.stage:has(> .is-settled) { perspective: none; }
```

Two traps came with it:

- **Settling must not transition.** Without `transition: none` the change from the 3D state to
  `none` animates, a wild half-turn back to flat.
- **Unsettling must restore the current angle first.** Going straight from flat to the next
  step's rotation interpolates from identity and spins the long way round (270° rather than
  90°). Remove the class with transitions off, force a reflow (`getBoundingClientRect()`), then
  turn on the transition and change the step.

Verify the turn by sampling the computed `transform` every ~80 ms and reading the angle off the
matrix: it should start at the current face's angle and end at the next, then read `none`.

First seen on the MSP Eat, Shop, Relax stepped filter (`msp_esr`, December 2026).
