---
name: hyperframes-checklist
description: "Use this skill to repair Shorts interface overlap and verify a rendered cut."
---

# Repair Shorts interface overlap and verify a rendered cut

Start from the current brief and available source files. Identify what is approved and what may change. Ask only for missing inputs that affect the result.

## Method

1. Map the first and last readable frames.
2. Replace competing columns with fixed rows.
3. Move emphasis marks instead of text.
4. Run the included clearance checker with measured bounds and inspect the result under the actual platform controls.

Run `python3 tools/clearance.py bounds.json` from the repository. See the root guide for the box format. Verify actual playback separately.

## Deliverable

Provide a production brief with the frame range, visual hierarchy, moving elements, timing and a pass criterion. Inspect the first, peak and last frame at delivery size.

Preserve originals. Obtain approval before spending money, distributing files or publishing.
