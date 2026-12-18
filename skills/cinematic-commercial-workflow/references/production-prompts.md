# Production prompt patterns

Use these as instructions for ChatGPT/Codex to prepare a specific job, not as a request for the user to write technical prompts. Replace bracketed fields from the brief and inspected sources; omit irrelevant fields. Keep the completed prompt as short as the shot permits. These patterns are original adaptations, not copied tutorial prompts.

## Concept to shot plan

```text
Develop an original commercial for [approved brand/product/service], aimed at
[audience], with this message and CTA: [approved wording]. Delivery is
[duration, aspect ratio, fps]. Use [approved look and source assets].

Build a visual story around a hook, obstacle, intervention and payoff where
that structure fits. Show how the product/service changes the situation;
do not invent a factual capability, customer result or endorsement.

Return a short treatment and a shot table: shot ID, story purpose, duration,
subject/action, camera start/move/end, required references, audio mode and
transition to the next shot. Flag missing evidence or identity authorities.
Use Blender only for shots needing controlled 3D motion, Lovart for generated
appearance/clips, ElevenLabs for approved audio, and [chosen timeline engine]
for the editable assembly. Do not submit paid requests yet.
```

The story structure is optional, not a mandatory four-shot template. Prefer a clear visual cause and effect over a list of unrelated cinematic shots. A transformation can be a visual metaphor, but must not imply an unsupported real-world product claim.

## Reference sheets and authority

Assign stable asset IDs such as `hero-identity`, `hero-wardrobe`, `product-base`, `product-finish`, `location-master` and `motion-shot-03`. Store them in the existing job/asset record; a new manifest is unnecessary. For every provider request, translate those IDs into the actual ordered attachments or supported named references. Keep the mapping beside the prompt.

```text
Create a reference sheet for [asset ID].
Identity/geometry authority: [specific inspected source].
Wardrobe/material authority: [specific source, if applicable].
Look authority: [source, explicitly subordinate to identity/geometry].
Required views: [only views needed for the planned shots].
Preserve: [observed defining features, silhouette, proportions and details].
Presentation: neutral lighting/background for subject comparison, consistent
scale across comparable views, no unrelated props or decorative text.
Do not borrow another reference's face, body shape or product geometry.
```

For a character, choose useful full-body angles and a separate face/detail view; check that the same person, wardrobe and distinguishing features survive each view. Do not copy the tutorial's headless wardrobe layout as a universal requirement. For a product, separate geometry authority from finish/branding changes: a new wrap should not redesign the approved silhouette. Treat genuine before/after geometry changes as distinct assets.

For a location, lock layout, light direction/time of day and recurring landmarks. An optical block can describe lens, depth of field, highlight behavior, contrast and texture; choose values for the approved look instead of automatically adding grain, anamorphic distortion or extreme blur.

Crop a selected sheet view into a clean shot reference when needed. Keep a comparison sheet for review, but do not feed panel labels, borders or an ambiguous collage into a mode expecting one start frame.

## Shot prompt

```text
SHOT [ID] — [purpose], [duration], [aspect ratio].
REFERENCES: [actual attachment order/name -> asset ID and role].
START: [framing, subject pose, location and object state].
ACTION: [one main action, with timing/order when it matters].
CAMERA: [start framing/height, path or fixed position, end framing].
END: [required pose/state for the next cut or continuation].
LOOK: [light direction, lens intent, palette/material treatment].
AUDIO: [silent picture / ambience / approved visible speech], with no
unrequested narration or baked-in music.
AVOID: [specific likely defects, identity changes, unwanted cuts or text].
```

For a continuous shot, state that clearly once and describe a feasible move. For an edited sequence, generate its shots separately and assemble the cuts locally. Do not pile simultaneous gestures, transformations and camera moves into a prompt when splitting them preserves the story more reliably.

For chained clips, use the actual decoded end frame of the selected prior take as the next start authority. An intended end anchor is not proof that the generated clip reached it.

## Targeted revision decision

| Observed problem | Next action |
| --- | --- |
| Wrong framing, gesture or action because instructions conflict | Preserve the working sections; change the specific framing/action clause and required start/end state |
| Face, wardrobe or product shape drifts | Fix reference-role mapping or supply the authoritative view; do not rewrite the whole look |
| Required camera/object trajectory is wrong | Inspect the input mode; use or revise Blender blocking before another paid attempt |
| Most of the take works except an isolated beat | First find usable segments in existing approved takes; make a clean local cut if it fits the agreed story |
| Prompt and motion are viable, but no existing segment works | A further take may help, but only within a bounded approved retry budget; batching is not the default |
| The story or timing feels wrong across individually good shots | Revise the local animatic/edit before generating more media |
| Preview works and final-quality generation changes identity/motion | Review the new bytes as a new take; do not carry over preview acceptance |
| Provider status is uncertain | Inspect the existing request ID/result before retrying or confirming again |

## Audio and editorial handoff

For each speech/SFX cue, record shot ID, start/end picture frame, speaker or event, sync mode, approved wording and selected audio file. Generate only missing authorized audio. Fit voice-over to the editorial window; visible dialogue additionally needs a supported lip-sync route and mouth-motion review. Keep narration away from an unintended visible speaker.

Align impacts, passes and transformation accents to observed picture events. Keep stems separate so Remotion/Hyperframes can trim, place and duck them without regenerating the picture. Avoid stacking a provider's baked-in music/dialogue underneath replacement stems unnoticed.

For a match cut, record the source take/frame, destination take/frame, subject screen position/scale, direction and motion phase. Compare the adjacent frames at native speed. Check residual source geometry, occlusion/contact, shadows/reflections and unwanted logos in object-replacement output; a good-looking still does not establish consistency throughout the shot.
