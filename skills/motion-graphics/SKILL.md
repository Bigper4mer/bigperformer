---
name: motion-graphics
description: Analyze a reference motion-graphics video across its full duration and adapt its visual style, timing, typography, and transitions into a shot breakdown or a ready-to-paste generation prompt. Use for reference-based animation, product-demo, and SaaS-explainer prompting; implementation and rendering follow the chosen tool's workflow.
---

# Motion Graphics

Adapt a reference video's motion language into an original piece using the user's brand, copy, and chosen production tools.

Adapted from the user-provided two-page *Motion Graphics.pdf*, attributed to ReachMora. Its useful core is full-duration analysis followed by a precise generation prompt. Its advertised “100% free” claim, “Google Omni Flash” label, and native ten-second duration are not verified capability facts. Do not assume those claims, change the user's stack, or initiate generation merely because a prompt is ready.

## Inspect the reference

Read the available video and inspect frames across the entire duration, including each scene, transition, and ending hold. Watch motion and listen to audio when accessible; still frames alone cannot establish easing, transition duration, or sound synchronization. If only excerpts or stills are available, state the coverage and keep missing timing/audio details unknown. Request the source when it is essential to the requested analysis.

Record measured duration, dimensions, aspect ratio, and frame rate where available, followed by a one-line visual style, pacing, and recurring motifs. Distinguish observed details from approximations: estimated hex colors and font matches are estimates, not exact measurements.

For each scene or beat, capture the details needed to rebuild its visual mechanics:

- Timestamp range; composition, camera framing/movement, depth, and focal point.
- Subjects, shapes, icons, illustrations, UI, and 3D objects: geometry, relative position, scale, and visual style.
- Visible wording and typography: hierarchy, weight, style, alignment, color, and entrance/exit behavior. Label unreadable text instead of inventing it.
- Background and accent palette, gradients, lighting, shadows, and texture.
- Motion sequence, transition into the next beat, and observed audio mood, voiceover, and timed sound effects.

Use a compact shot table for analysis requests. Choose the detail needed for the requested recreation; do not force a full report for a narrow change.

## Adapt and build the prompt

Apply explicit overrides first: brand/logo, colors, copy, duration, tone, and added or removed elements. Carry forward unspecified motion and design traits where appropriate. Use original or authorized assets and wording in the output; do not copy distinctive copyrighted characters, logos, or proprietary artwork from the reference. Reference transcription belongs in the analysis, while the adaptation uses the user's approved content.

Use the selected tool's verified capabilities when they affect feasibility. Do not invent model names, clip limits, pricing, audio support, or text-rendering guarantees. For a provider-neutral prompt, leave technical constraints configurable. If the chosen generator cannot render precise typography or UI reliably, plan those elements as deterministic overlays in the existing editing/composition tool.

Preserve requested duration. Compress a longer reference only when the user requests it or accepts a confirmed tool constraint. Scale beat boundaries proportionally with `targetDuration / sourceDuration`, then adjust for readable text and an adequate final hold. Keep beats ordered, non-overlapping, and within the target duration; do not silently squeeze unreadable copy into a shorter clip.

Deliver one ready-to-paste block when the user requests a generation prompt:

```text
STYLE: [one dense sentence covering mood, lighting, palette/grading, camera, material/texture, and finish]
SPECS: [target duration, aspect ratio, dimensions, fps, and confirmed tool constraints]
TIMELINE:
[0.00–X.XXs] [composition, approved text, object/icon geometry, colors, motion, and transition]
[continue through final beat]
TYPOGRAPHY LOCK: [font or supported substitute, weights, hierarchy, alignment, colors, and animation]
SOUND: [voiceover if requested, music mood, and SFX timed to beats; note separate audio production if required]
FINAL FRAME: [exact end composition, approved CTA/logo/text, and hold duration]
```

Replace bracketed fields with concrete instructions inferred from the reference and request. Omit unsupported features and unnecessary fields. If essential information is missing, ask a focused question rather than fabricate it. When the user asks for prompt-only output and the evidence is sufficient, return the block without commentary.

Prompt delivery, generated media, rendered playback verification, and publication are separate outcomes. Verify actual rendered timing, legibility, transition behavior, and final hold when producing media; describe only the outcome actually completed.
