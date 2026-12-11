---
name: unknown-placement-is-a-component
description: When where a thing appears isn't settled, build it as a placeable component, not a fixed spot in a display
metadata:
  type: feedback
---

**If we don't know every place a thing will go, and the conditions on each, it's a component editors place,
not a spot wired into a display.** On Drupal that means a paragraph. The content can still live in its own
entity, and the paragraph renders it wherever it sits. Kaza (2026-12-11, MSP's seasonal notices): *"If we
don't know everywhere they are going to place it, and the conditions associated, we pretty much have to do a
component."*

**Why:** the first build bolted the notices under the availability cards, which was Claude's reading of the
kit's "next to availability". The kit listed two more places with no position, and deferred placement to page
blueprints nobody had yet. A fixed spot meant every new placement needed code, and the page picker offered
pages where a notice could never show. Kaza had asked at the outset whether a block could handle it at all.

**How to apply:**
- Data lives in an entity (block_content, a term, a node) when it's reused across pages. **Where it shows is a
  paragraph** the editor places, which renders the matching entities.
- Before wiring anything to a display, ask whether the spec actually fixes the position. "Next to X" or a
  list of pages without positions doesn't. An earlier client answer of "a component per page, inserted where
  applicable" points the same way.
- If something targets pages, offer only pages that hold the placing paragraph. An entity reference selection
  plugin that adds `field_page_content.entity:paragraph.type = <type>` does it through the page's current
  content.
