---
name: aa-not-aaa
description: Accessibility work targets WCAG AA; AAA is never the goal, even where it would be easy to reach for.
metadata:
  type: feedback
---

# Aim for AA, not AAA

The target for contrast, and for accessibility work generally, is **WCAG A + AA** — the level
the ADA Title II rule writes into law ([[ada-title-ii-web-rule]]) and the level clients ask
for. Don't propose AAA (7:1 body contrast and the rest), don't measure against it, and don't
present an AAA failure as something to fix.

**Why:** Kaza, 2026-12-17, on MSP's contrast pass. Most sites don't meet AAA, they meet their
legal requirement without it, and complying would mean re-hexing brand colours, which makes the
site ugly. Brand palettes routinely sit between 4.5:1 and 7:1, so an AAA bar turns a pairing fix
into a rebrand.

**How to apply:** fix contrast by changing the *pairing* (text, link or button colour on a
given background), keeping the brand hex, until it clears AA. A pairing that clears AA by a hair
(4.51:1) passes; flag it only where a lighter gradient stop or hover would tip it under.
