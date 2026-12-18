# Tutorial adaptation

Source: [How I Made a $1M Red Bull F1 Commercial With AI + Blender](https://www.youtube.com/watch?v=zZ1bgIaoPas), kaye.creatives. Reviewed the full auto-generated transcript and selected visual demonstrations on 2026-10-03: reference/prompt setup around 5:24–5:53, targeted shot revision around 9:50–10:18, Blender around 13:26–13:41, and object replacement around 15:52–16:00. This is not a claim of uninterrupted full-video playback.

Use the actual playback/transcript timestamps below; the description's chapter labels do not align with all demonstrated stages. Transcribed model names can be inaccurate: the character-sheet UI at 5:24 shows `Seedream 5.0 Pro`, whereas the auto-generated transcript spells the model differently. Do not copy caption spellings into tool identifiers or infer Lovart availability from another provider's UI. The title's dollar amount, cost savings and sales projections are creator claims, not verified financial outcomes.

## Useful techniques and replacements

| Source segment | Technique | Adaptation for this stack |
| --- | --- | --- |
| 2:20–2:58 | A brand-aligned story with a visual pivot | ChatGPT/Codex develops an original story from the approved brief |
| 2:59–8:20 | Character, vehicle/product and location sheets before clips | Reuse locked assets; create missing sheets through Lovart and review their consistency |
| 7:15–8:18 | A location's optical/lighting treatment | Optional lens, light, texture and grade guidance; not a universal anamorphic/grain preset |
| 8:21–11:03 | Preview, inspect, revise, then final quality | Verify available Lovart draft options and actual cost; one candidate per shot by default |
| 11:04–12:03 | Assemble usable sections from different takes | Use already-authorized takes in Remotion/Hyperframes; additional paid variants are not automatic |
| 12:04–14:36 | Blender reference for difficult camera/object motion | Codex writes `bpy` code and renders local motion blocking, without the source's provider plugin |
| 14:37–16:06 | Object replacement and metaphorical match cuts | Verify supported Lovart editing/reference modes; otherwise use a reviewed local match cut |
| 16:24–16:49 | Final editorial assembly | Remotion for new timeline work; Hyperframes for HTML or an existing package |

The tutorial uses different language and generation providers. Translate the purpose of each stage, not its UI buttons or model-ranking claims. ElevenLabs is the user's selected audio addition; do not attribute that choice to the tutorial.

## What the visual review adds

- The asset prompt explicitly keeps reference images in order and separates face, wardrobe and detail roles. Use stable IDs and a per-request attachment map so reordered uploads cannot swap those authorities.
- The revised shot prompt describes a wide opening, an ordered camera rise/arc and a single continuous take. Translate that into start/action/camera/end beats; the tutorial's long repeated rules are not a required prompt length.
- The Blender stage supplies explicit spatial motion rather than more adjectives. Use a local proxy preview to settle timing and camera placement before asking Lovart to supply the approved appearance.
- The replacement demonstration uses a source clip plus separate appearance references. Check the output for remaining source geometry and frame-to-frame continuity; the creator's positive commentary is not a quality certificate.

See [production-prompts.md](production-prompts.md) for the reusable adapted patterns and revision choices.

## Motion transfer decision

Before paying for a transfer, establish what the actual Lovart model can accept: video reference, image anchors, or an editing input. Check duration, resolution, format and whether it controls subject motion, camera motion, or both. Do not assume a character motion-control mode also preserves moving-object physics or camera trajectories.

Compare reference and generated output at aligned times: framing, motion direction, start/end poses, object silhouette, speed changes and camera path. Evaluate actual decoded frames and playback; a prompt asking for identical motion does not prove identical motion.

If only image anchors are supported, Blender can supply composition frames, but those do not establish continuous trajectory control. For a match cut, align position, scale, screen direction, motion phase and cut frame across the two selected shots. Do not substitute an unwanted morph transition.

Use original or authorized production assets. The source commercial is an unofficial branded spec ad; its footage, logo, cast and Blender file are not a licensed starter pack for the user's deliverable. Reading the tutorial does not require installing its plugin or signing up with its provider.
