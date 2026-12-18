# Source-preserving replacement workflow

Use only the affected stage on resume. The source controls the edit/photography; the reference lock controls the replacement.

## Source and shot map

Resolve the local file or URL. Reuse a download only when URL/ID and hash agree. If sign-in is required, use the authorized session and supported tools; do not bypass access controls. An extractor failure is not permission to substitute another upload.

`prepare` creates pristine media in `assets/source/`, native `timing.json`, `scene-map.json`, one `job-record.json`, and `production/`, `review/`, `qa/`, `final/` directories. Keep decoded-frame, half-open ranges `[start_frame, end_frame_exclusive)`: start at zero, end at source frame count, no gaps/overlaps. Preserve PTS and audio offset/tail, not just rounded duration or average FPS.

Inspect scene candidates around each boundary, start/middle/end, and dense samples around pans/brief appearances. Merge false whip-pan splits; add real cuts the detector missed. Mark `reviewed: true`, `target_visibility: visible|partial|occluded|absent`, and `treatment: replace|composite|preserve`, then run `validate-plan`. A wholly hidden person needs no synthetic layer; use `occluded` where some replacement is still necessary.

Per-generation segments need source range, same-shot control/handle range, selected generated range, explicit frame mapping, acceptance and output hash. Several generation segments within one shot do not create new editorial cuts.

## Reference and optics lock

Build an explicit lock from approved references. Separate face construction, costume, contact scale and scene lighting. Log the controlling image for each role.

Read the production skill's character-continuity reference only for resolving/changing authorities. Its cartoon default does not override the accepted hyperrealistic preset. Verify local bytes/hashes and inspect images. A listing/old URL is not available media. Hydrate/find checksum-identical originals if cloud-only; do not silently substitute a convenient generated face. The bundled accepted film frame is a recoverable performance reference, not proof that unavailable original sheets were verified.

Record camera height/angle, perspective, face scale/eyeline, focus plane, motion/defocus blur, exposure, key/fill, white balance, contrast, grain and compression softness. Label estimates. Avoid studio gloss or oversharp replacement edges on soft television footage. Bystanders retain their original clothing.

## Provider, authorization and resume

Use the selected capable video-edit provider. This user used Lovart; prefer the configured project for the established workflow unless they select another available route. Load `../lovart-api/SKILL.md` only when selected. Use its canonical runner and current live capability/status checks. Do not copy old project/thread IDs, artifact URLs or model claims. New source: task-scoped provider conversation. Resumed shot: recorded job.

One approval can cover the planned batch. Record the actual user statement, source/job, permitted provider/model, outputs/attempts, cap/units, retries and optional destination. A preset cap is not authorization. If immediate charging has no quote, disclose once and obtain explicit bounded acceptance. This chat's undisclosed-cost acceptance is not authority for new sources.

Write intent/operation ID and prompt before submission, then save provider IDs/responses immediately. Track `PREPARED`, `SUBMITTING`, `RUNNING`, `UNKNOWN`, `GENERATED`, `REJECTED`, `ACCEPTED`. On uncertainty, query that job/thread against its baseline before retrying. Reserve uncertain cost/attempts until resolved. Provider-reported settings and independently checked facts stay distinct. Never change persistent account mode without user authorization.

## Handles and multiple people

Use silent source-video controls; original audio stays the assembly master. Pick one diagnostic segment with face movement and a representative camera/occlusion challenge. If it passes accepted identity/current requirements, continue the approved batch without “next?” prompts.

Reuse the accepted diagnostic take in the final assembly for its mapped source span; do not regenerate it merely because it was called a pilot. Plan the uncovered head/tail frames too: a pilot beginning one frame after a shot boundary does not cover that boundary frame.

Start with about one second of shared moving **same-shot** action for internal joins where available. Keep extra tails outside the selected original edit; never borrow across a hard cut. At shot edges use available spans. If the provider requires longer control duration, record any technical held tail outside the used range. Output padding is not a real moving handle. Do not stretch/compress source acting to fill duration increments without explicit acceptance.

Additional bystander references are conditional:

- A target-only matte with source bystander holdout normally needs no new person reference: the source pixels are the authority.
- If the generated region crosses another face/body, interaction, mirror or reflection, add named source-derived references and holdout/occlusion planning. References alone do not guarantee preservation.
- Use dense source references for hand-to-shoulder/chest contact, foreground limbs, rear views and shared props. Do not copy a contact hand from a reference onto other moments.
- A fully defocused partial target can need a local wardrobe/silhouette composite rather than a generated frontal portrait. Disclose retained original silhouettes; do not call those complete identity replacement.

Prefer masks/roto, clean plates and source holdouts over full-frame regeneration for plate preservation. Inspect motion-blurred/transparent edges during playback, not just a checkerboard still.

## Generation brief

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

## Audio, captions and branding

Preserve audio without synthesis, retiming or mastering. Prefer stream copy and maintain packet payload plus source start/tail. If the container cannot carry the codec, choose a suitable review container or disclose an authorized conversion. Re-encoded audio cannot be called bit-identical.

Captions are deterministic post-production. Inventory verified wording, cue onset/end frames, glyphs, line breaks, placement, fill/keyline/shadow and animation. Keep original pixels on unchanged sections; where replacement crosses text, clean the picture before restoring exact source cue geometry or a source-verified recreation. OCR/transcription proposes boxes/words, not truth. Do not silently correct source wording or guess a font name. Compare all cue first/last frames and phone readability; remove model-generated duplicates.

Preserve branding unless the current request changes it. Overlay cleanup does not authorize erasing story-bearing labels. If authorized, use a clean plate/track/inpaint or an accepted opaque screen-space backing with verified official artwork. Inspect crossings over faces/captions. An appended outro changes the timeline and needs fresh mapping/QA.

## Conform and QA

Use one assembly map for exact source coverage/selected ranges. Reject gaps, duplicated overlap, target flashes, dropped end actions and accidental extensions. A duplicate frame used to fill a gap is a disclosed repair, not exact performance preservation.

Preserve integer source PTS. Choose a timescale that represents the actual time base; do not hard-code this case's 16,000 ticks/second. Use `-fps_mode passthrough` for diagnostic raw-frame output as well: default FFmpeg sync can insert duplicates. CFR intermediates are acceptable only with explicit frame mapping and restored final source PTS. Do not automatically interpolate seams.

Match the declared color pipeline. Inspect matrix/primaries/transfer/range after final mux, including bitstream metadata. Never blindly tag HDR/log/wide-gamut footage BT.709. A metadata remux cannot fix incorrectly converted pixels.

Run `workflow.py verify` on the source-length master. It compares audio payload/timestamps at a common video-origin normalization. For an authorized appended end card, verify the base first, then the extended mapping/audio boundary and new hash separately. Lossy final bytes cannot prove unchanged bystanders; compare pre-encode plate regions where that fidelity is claimed.

Visual QA: full-speed shots, every internal join/cut, mouth/hands/contact, matte/occlusion, lens/color/grain, target coverage, original cues, compression and phone layout. Use a real player plus source comparison. Technical pass remains separate from human acceptance; document unresolved limits.

## Optional delivery

Local replacement does not imply upload. When requested, preserve Unlisted unless explicitly changed. Use the production skill's `references/thumbnail-release.md` and new-upload detail only as needed. Reopen the exact saved video ID/channel, then verify visibility, processing, truthful synthetic disclosure, checks, captions and viewer playback. Do not infer new-upload state from an old video's underlay.

Requested thumbnails use `thumbnail-design` with the actual film cast/era. A real-portrait poster differs from a newly synthesized group pose. Report generation safety rejections and do not evade them; obtain needed authorization for a changed method. Do not claim measured CTR from design quality.

Update one job record: selected local file/hash, technical/visual results, human acceptance, destination URL/visibility/proof and exact next action. Preserve prior masters. Old QA never certifies changed bytes. Latest explicit revision instructions override stale historical top-level notes.
