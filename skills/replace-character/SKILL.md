---
name: replace-character
description: "Use this skill to replace a performer while preserving the edit."
---

# Replace a performer while preserving the edit

Start from the current brief and available source files. Identify what is approved and what may change. Ask only for missing inputs that affect the result.

## Method

1. Confirm permission and lock identity references, voice, costume and eyeline.
2. Mark each appearance including reflections and screens.
3. Track occlusions and lighting per shot.
4. Compare entrance, contact and exit frames with the original at speed.

## Deliverable

Return an edit decision with source timecodes, action, reason and verification. Distinguish an untested recommendation from a change verified against the export.

Preserve originals. Obtain approval before spending money, distributing files or publishing.


Run the replacement through a reviewable local master from one user command. This is an agent-operated workflow: the helper automates preparation and technical verification, not generative VFX or provider authentication.


```text
```



- Preserve every original cut, camera move, bystander, dialogue word, original audio offset/tail, subtitle style/timing, aspect ratio, resolution and native presentation timestamp. Match visible lens/lighting traits; do not invent focal lengths. A CFR review preview is not the timing authority.
- One selected take per segment; no speculative variants. Keep same-shot handles outside the final edit. No automatic paid retry unless a bounded retry budget is explicitly authorized.
- Finish the authorized batch without asking “next?” after each good clip. Technical/visual review can be agent-led; final human playback acceptance stays labeled pending.


3. **Authorize once, then continue within scope.** Existing approval covers only the same job. New sources do not inherit historical credit approval. Prepare the shot list and quote first; ask once only if scope/cap is missing. The user can include a budget and Unlisted upload in the command. A budget alone does not permit unpriced immediate charging unless the user explicitly accepts that uncertainty. Never invent cost or exceed the approved cap. Check provider status before retrying an uncertain request.
4. **Generate and composite.** Prefer source-video character replacement plus local matte/holdouts. Motion/performance transfer is a tool or repair, not a substitute for preserving the plate. Generate a diagnostic segment first; if it passes the approved identity/current shot requirements, continue the authorized batch. Follow workflow rules for overlaps and multiple people. Inspect actual results, not provider claims.
5. **Conform and finish.** Map selected output frames to their original source intervals. Restore unchanged people/props from the plate where possible. Restore captions deterministically after picture acceptance. Keep original audio/timing; change branding only when expressly requested.


```bash
  --source 'VIDEO_URL_OR_LOCAL_FILE' --package '/absolute/new-package' \
```



Continue independent authorized work. Pause dependent work for ambiguous target/identity, inaccessible required references, missing/higher spend approval, unresolved paid status, or material visual failure outside the repair budget. Report safety rejections; do not evade them by switching tools/wording. Offer a permitted alternative only within its actual scope. Save the exact next action in the job record. A queue entry, still, partial render, upload attempt or unchecked file is not completion.


Use only the affected stage on resume. The source controls the edit/photography; the reference lock controls the replacement.


Resolve the local file or URL. Reuse a download only when URL/ID and hash agree. If sign-in is required, use the authorized session and supported tools; do not bypass access controls. An extractor failure is not permission to substitute another upload.


Inspect scene candidates around each boundary, start/middle/end, and dense samples around pans/brief appearances. Merge false whip-pan splits; add real cuts the detector missed. Mark `reviewed: true`, `target_visibility: visible|partial|occluded|absent`, and `treatment: replace|composite|preserve`, then run `validate-plan`. A wholly hidden person needs no synthetic layer; use `occluded` where some replacement is still necessary.

Per-generation segments need source range, same-shot control/handle range, selected generated range, explicit frame mapping, acceptance and output hash. Several generation segments within one shot do not create new editorial cuts.


Read the production skill's character-continuity reference only for resolving/changing authorities. Its cartoon default does not override the accepted hyperrealistic preset. Verify local bytes/hashes and inspect images. A listing/old URL is not available media. Hydrate/find checksum-identical originals if cloud-only; do not silently substitute a convenient generated face. The bundled accepted film frame is a recoverable performance reference, not proof that unavailable original sheets were verified.

Record camera height/angle, perspective, face scale/eyeline, focus plane, motion/defocus blur, exposure, key/fill, white balance, contrast, grain and compression softness. Label estimates. Avoid studio gloss or oversharp replacement edges on soft television footage. Bystanders retain their original clothing.


One approval can cover the planned batch. Record the actual user statement, source/job, permitted provider/model, outputs/attempts, cap/units, retries and optional destination. A preset cap is not authorization. If immediate charging has no quote, disclose once and obtain explicit bounded acceptance. This chat's undisclosed-cost acceptance is not authority for new sources.

Write intent/operation ID and prompt before submission, then save provider IDs/responses immediately. Track `PREPARED`, `SUBMITTING`, `RUNNING`, `UNKNOWN`, `GENERATED`, `REJECTED`, `ACCEPTED`. On uncertainty, query that job/thread against its baseline before retrying. Reserve uncertain cost/attempts until resolved. Provider-reported settings and independently checked facts stay distinct. Never change persistent account mode without user authorization.


Use silent source-video controls; original audio stays the assembly master. Pick one diagnostic segment with face movement and a representative camera/occlusion challenge. If it passes accepted identity/current requirements, continue the approved batch without “next?” prompts.

Reuse the accepted diagnostic take in the final assembly for its mapped source span; do not regenerate it merely because it was called a pilot. Plan the uncovered head/tail frames too: a pilot beginning one frame after a shot boundary does not cover that boundary frame.

Start with about one second of shared moving **same-shot** action for internal joins where available. Keep extra tails outside the selected original edit; never borrow across a hard cut. At shot edges use available spans. If the provider requires longer control duration, record any technical held tail outside the used range. Output padding is not a real moving handle. Do not stretch/compress source acting to fill duration increments without explicit acceptance.

Additional bystander references are conditional:

- A target-only matte with source bystander holdout normally needs no new person reference: the source pixels are the authority.
- If the generated region crosses another face/body, interaction, mirror or reflection, add named source-derived references and holdout/occlusion planning. References alone do not guarantee preservation.
- Use dense source references for hand-to-shoulder/chest contact, foreground limbs, rear views and shared props. Do not copy a contact hand from a reference onto other moments.
- A fully defocused partial target can need a local wardrobe/silhouette composite rather than a generated frontal portrait. Disclose retained original silhouettes; do not call those complete identity replacement.

Prefer masks/roto, clean plates and source holdouts over full-frame regeneration for plate preservation. Inspect motion-blurred/transparent edges during playback, not just a checkerboard still.


Adapt per segment and attach actual role-labeled inputs:

```text
Replace only [TARGET] in [SHOT / SOURCE RANGE] with [CHARACTER].
Source video controls performance, timing, camera and plate.
[IDENTITY] controls face; [WARDROBE] controls costume/proportions;
[NEW SOURCE FRAME] controls pose/photography, not poses in other frames.
Keep other actors, props, environment geometry, camera motion, framing,
lens softness, blur, lighting, exposure and original actions.
[Actual starting pose, action, contact/occlusion and final pose.]
Complete the action at source times within first [USED DURATION].
[Identify true overlap and any technical padding. Do not stretch action.]
No extra gesture, cut, freeze, loop, fade, soundtrack, generated captions
or new logos. Preserve story-bearing labels. Exactly one authorized silent
result. Return artifact/job IDs and disclosed settings; no fidelity claims.
```

Compare at corresponding source times: target remnants, identity/wardrobe, phoneme/mouth timing, hands/contact, bystanders, eyeline, camera, lighting/blur and action completion. Preserve failed takes/logs. Repair locally or use only a covered retry; do not accept provider self-description as QA.


Preserve audio without synthesis, retiming or mastering. Prefer stream copy and maintain packet payload plus source start/tail. If the container cannot carry the codec, choose a suitable review container or disclose an authorized conversion. Re-encoded audio cannot be called bit-identical.

Captions are deterministic post-production. Inventory verified wording, cue onset/end frames, glyphs, line breaks, placement, fill/keyline/shadow and animation. Keep original pixels on unchanged sections; where replacement crosses text, clean the picture before restoring exact source cue geometry or a source-verified recreation. OCR/transcription proposes boxes/words, not truth. Do not silently correct source wording or guess a font name. Compare all cue first/last frames and phone readability; remove model-generated duplicates.

Preserve branding unless the current request changes it. Overlay cleanup does not authorize erasing story-bearing labels. If authorized, use a clean plate/track/inpaint or an accepted opaque screen-space backing with verified official artwork. Inspect crossings over faces/captions. An appended outro changes the timeline and needs fresh mapping/QA.


Preserve integer source PTS. Choose a timescale that represents the actual time base; do not hard-code this case's 16,000 ticks/second. Use `-fps_mode passthrough` for diagnostic raw-frame output as well: default FFmpeg sync can insert duplicates. CFR intermediates are acceptable only with explicit frame mapping and restored final source PTS. Do not automatically interpolate seams.

Match the declared color pipeline. Inspect matrix/primaries/transfer/range after final mux, including bitstream metadata. Never blindly tag HDR/log/wide-gamut footage BT.709. A metadata remux cannot fix incorrectly converted pixels.


Visual QA: full-speed shots, every internal join/cut, mouth/hands/contact, matte/occlusion, lens/color/grain, target coverage, original cues, compression and phone layout. Use a real player plus source comparison. Technical pass remains separate from human acceptance; document unresolved limits.




Update one job record: selected local file/hash, technical/visual results, human acceptance, destination URL/visibility/proof and exact next action. Preserve prior masters. Old QA never certifies changed bytes. Latest explicit revision instructions override stale historical top-level notes.
