---
name: hyperframes-checklist
description: Inspect and repair rendered Shorts, Reels and portrait Hyperframes checklists for clipping, overlap, UI occlusion and reading time. Use before a vertical upload or after changing a font, crop, timing or label.
---

# Vertical checklist review

Start with the exact delivery file, editable source, frame rate, platform placement and full text. Retain the old render and identify the first and last frame on which each item must be readable. For a timed reveal distinguish intended animation from the interval of full readability.

## Establish the display geometry

1. Inspect the encoded width, height, rotation, sample aspect and frame timestamps with ffprobe. Preview the decoded file at phone size. Record the destination player's viewport and active overlays, including the title, caption track, action rail and navigation. Recheck with multiline titles.
2. For a centered cover crop, use scale = max(viewport width / source width, viewport height / source height). Offsets are half of the leftover width and height after scaling, and may be negative. For fit use min. Transform each source edge with scale and its axis offset before comparing to UI rectangles. Verify against an actual player frame.
3. At 1080 × 1920 use the bundled conservative rectangle only as a first pass. Measure the visible ink of the heading, rows, accents, shadows and ticks. Take their union per frame. Reserve separate boxes for simultaneous rows and captions to test collisions. Two rectangles overlap when their horizontal and vertical intersections both have positive length.

## Repair without losing a row

Pin each row to a stable grid. Reserve a consistent gutter for ticks. Wrap at a meaningful phrase and size all following rows from the tallest wrapped block. Use a single moving highlight instead of moving every label. Keep key words left of the action rail. If the last line still collides, shorten copy with approval or split across two held panels. Preserve enough time to read the complete list after the last reveal.

## Measure and verify

Copy [the fixture](examples/bounds.json) into the project. Use one [left, top, right, bottom] array per frame from start inclusive to endExclusive exclusive, in source pixels. Run from this skill directory.

```sh
python3 scripts/clearance.py examples/bounds.json
```

Replace the example path with the measured file. The checker flags unions outside x 160–780 and y 260–1280. It cannot detect collisions between rows, weak contrast or short holds. Inspect the decoded export at every animation extremum, both sides of each cut and the final hold. Read aloud once at speed without pausing. Check muted playback with captions and normal playback with sound.

Report the export hash, placement, failed frame intervals, precise repair and remaining uncertainty. Keep simulated playback and a real device check distinct. When authorized, stage the same file unlisted, inspect it under the actual mobile interface, and record the player state. Keep release approval separate.
