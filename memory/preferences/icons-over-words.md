---
name: icons-over-words
description: Kaza's lean for UI controls: an icon in place of a word wherever a clear glyph exists, because icons read in any language
metadata:
  type: feedback
---

**Reach for an icon before a word.** Where a control or state has a glyph people already know, it gets the glyph,
not a label: × for closed, 24 for open all day, ↓ for copy down, ✓ for done, ? for an explanation, @ for email.
Kaza set the direction on MSP (2026-12-14) while shaping the vendor hours widget, and said future design work leans
this way on every project.

**Why:** icons are multilingual by nature. An airport serves visitors in many languages, which makes it the
clearest case, but the same holds anywhere: no translation to wait on, no label to wrap or truncate, and the eye
learns a glyph faster than it reads a word. It's the same reasoning already in
[house-data-treatments](house-data-treatments.md) (an icon over the QR says what it does; feedback as a check or a
cross rather than words, which would need translating).

**How to apply:**
- **Every icon still has a name.** An `aria-label`, or visually hidden text, run through `t()` / `Drupal.t()` so it
  translates, plus a `title` where a mouse user might wonder. The icon replaces the visible word, never the
  accessible one.
- **Only glyphs that are already understood.** If the meaning has no common glyph (MSP's "Temp", a one-off change of
  hours), keep the word, or pair a small icon with it. An invented icon is a word nobody can read.
- **A state can be colour plus glyph**, never colour alone: MSP lights × in the airport's red and 24 in its yellow,
  and the glyph still carries the meaning for anyone who can't tell the colours apart.
- **Draw a ringed icon in one SVG.** A circle drawn as a CSS border around a separate glyph lands half a pixel off
  in Firefox at 1× on fractional positions; ring and glyph in the same SVG round together. Size the glyph to the
  neighbours it sits beside (an × beside a bold "24" needs the digits' height and stroke weight, or it looks thin).
- Pairs with [two-options-is-a-checkbox](two-options-is-a-checkbox.md): an on/off choice is often best as an icon
  that lights when on.
