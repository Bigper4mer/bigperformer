---
name: production-supervisor
description: "Use this skill to coordinate continuity, revisions and release evidence."
---

# Coordinate continuity, revisions and release evidence

Start from the current brief and available source files. Identify what is approved and what may change. Ask only for missing inputs that affect the result.

## Method

1. Record the approved file, shot ranges, character and voice references, destination and prior defect.
2. Freeze unaffected beats.
3. Compare decoded frames and audio outside the edit.
4. Keep review, approval, upload and release as distinct states.

## Deliverable

Return an edit decision with source timecodes, action, reason and verification. Distinguish an untested recommendation from a change verified against the export.

Preserve originals. Obtain approval before spending money, distributing files or publishing.


Create a new kebab-case package for a new video. Keep revisions of an existing film in its package with versioned outputs and preserve approved masters. Use this conventional layout when compatible with the repository:

```text
package/
  assets/brand/source/
  assets/brand/derived/
  audio/generated/
  audio/intermediate/
  audio/sfx/
  final/
  qa/
  renders/
  review/
```



For a bounded revision, reuse the current brief, locks, approved assets and valid QA for unchanged bytes. Read only the affected section below; the full review order applies to new production, not every edit. Keep one package job record and link evidence rather than creating parallel logs.


Run a bounded preflight before paid generation or a long render:

- A nonempty API-key variable is not proof of access. Make a safe live account/model/voice metadata request and stop on authentication failure; never print the key.
- Verify required FFmpeg encoders, filters, color-tagging support, fonts, and helper runtimes. Do not discover a missing text or compositing filter during final output.
- Probe every reference file and inspect a reference-board composite before generation. Crop or mask registration marks, editor guides, and unrelated logos so the model cannot reproduce them.
- Confirm source and output paths, available space, and a short encode/decode canary.
- Reuse a completed preflight within the same job only while the relevant inputs and environment are unchanged. Recheck after changes, failures or uncertain state; current account/quote checks remain required before a new paid submission.
- Record which steps consume paid requests and guard against duplicates. Existing successful output or an uncertain paid response requires status/result inspection before resubmission; do not assume the provider supports an idempotency key unless documented.



1. Open the exact delivered master and inspect the user's named windows plus adjacent cuts at native frame rate. User-visible flashes override a previous automated pass.
3. Give a short timecoded intervention plan. Follow the user's requested scope: diagnosis only does not authorize edits; an approved fix should repair the smallest responsible timeline/compositing segment.
4. Prefer clean cuts when approved. Retiming the overall edit does not authorize stretching character dialogue out of sync. Narrator remains voice-over and never drives visible character mouths. Speech cues must be mapped to the correct locked voice before lipsync.
5. Render a short canary of the repaired window, inspect native-rate and phone-size playback, then render one versioned final. Recheck the final mux; do not accept the canary as final proof.
6. Finish the requested ending explicitly: count the fully readable CTA hold separately from fade time, leave the URL unobscured, and carry a verified music bed through the close with a fade. Reuse approved music with recorded provenance; duck against dialogue without changing its alignment.



- Verify the source checksum before rendering.
- Probe the actual media with `ffprobe`; do not trust filenames or prior notes.
- Create dense contact sheets around cuts, gestures, mouths, props, transitions, and final poses.
- Use exact frame numbers for synchronization. State the range convention.
- Preserve source timing unless the user explicitly approves retiming.
- If scaling is required, scale once with a declared algorithm and preserve color metadata.
- Correct illegible generated text only with neutral, claim-free post graphics unless approved evidence supports stronger wording.
- For chained generated clips, use the actual decoded final frame of clip N as the start reference for clip N+1. Do not rely on a nominal end anchor that differs from the delivered clip.
- Preserve approved versions. New tracking, dialogue, caption, or mastering passes receive new filenames until the replacement passes review.


- Map the reference and output timelines independently when holds or cuts move. Spot Foley and tracked inserts from output frames. Keep one scene map and update the relevant ranges, plate in-points, and holds when reconforming footage.
- Keep deterministic graphics, typography, footage, and sound separate. When reusing artwork or an existing voice take, preflight the actual files needed for the affected stage and validate their decoded contents. Use the package's approved references and pose data for a small insert, then check forward and reverse seeks if the composition itself changes.
- For an isolated motion repair, rerender the affected span when viable. Verify adjacent frames and presentation timestamps after joining. Use decoded frame comparisons outside the changed span if the handoff promises exact picture preservation.



Explicit approval is required for paid generation, publishing, consequential claims, or external communications. Existing explicit same-job approval remains valid within its scope and cap; do not request it again merely because work resumed. Before paid generation, report the maximum request scope and verify the live account, required models or voices, current credits, and applicable rights. If a paid capability is unavailable, use the approved fallback rather than silently changing the production.


1. Source, scene, claim, and toolchain evidence
2. Message, dialogue, and tracked-surface contracts
3. Silent picture and tracked-overlay lock
4. Dialogue generation and dialogue-only picture preview
5. Dense speaker/mouth review and timing correction
6. User approval of wording, speaker identity, and timing
7. One definitive forced alignment on the approved assembled dialogue
8. Word-timed captions and deterministic brand/text corrections
9. Background-only stem, premaster, measured second pass, and final mux
10. Automated final-mux QA plus full-speed phone review
11. Platform copy and thumbnail, when requested


Maintain these contracts when the workflow uses dialogue or post-produced brand elements:


The selected take's actual wording is authoritative across all contracts and public captions.


Use these checks for enterprise briefs or work that depicts a financial, purchasing, or other high-trust decision. Apply the parts that affect the deliverable.

- Make the main decision and the next action clear. Use consistent typography, accessible contrast, readable holds, and motion that explains the interaction. Check the actual mobile or desktop placement, especially text, data, captions, marks, and CTA overlays.
- Verify any visible prices, savings, metrics, vendor terms, and consequential claims against approved evidence. Use illustrative values and labels where appropriate. Keep client data, credentials, purchase records, and unapproved logos out of production inputs and public frames.
- Review narration, captions, and visible data together. Check labels and amounts word for word, keep key information comprehensible when muted, and inspect for distracting flashes in the intended visual sequence.
- Keep source asset, license or approval, build version, export hash, QA result, and applicable saved platform state traceable in the existing record. Describe creative acceptance, exact-file validation, and public release separately. Treat this as a creative and production standard and use the applicable specialist review for regulatory or certification claims.


Verify the declared output contract with `ffprobe` and a full decode:

- width, height, frame rate, exact frame count, and duration
- H.264/AAC or the approved codecs
- yuv420p and declared color metadata
- explicit color range, matrix, transfer, and primaries; `bt709` matrix alone is not a complete BT.709 tag
- no audio beyond the picture endpoint
- no decode errors, unintended blank or black frames, long freezes, clipped speech, cue overlap, or frozen transitions
- loudness, LRA, and measured true peak against the approved target
- dialogue audibility over representative bed passages
- exact duration and no-dialogue status of the separate background score/SFX stem



Start from the accepted picture backbone, not an earlier captioned export. Change only requested graphics, grading or framing; preserve frame count, cadence, selected performances and audio policy. Use the official logo artwork rather than a model redraw. Keep grain/vignette restrained when requested and label synthetic grain honestly. Preserve existing photographic focus unless a deliberate depth mask or tracking pass can protect faces, hands and edges; a generic blur is not a substitute for depth of field.

Record the baseline path/hash and half-open replacement frame ranges. When untouched picture must remain exact, compare decoded frame hashes outside those ranges; SSIM is similarity evidence, not decoded identity. For copied audio/captions, compare payload and timing, not MP4 container hashes. Inspect every short repaired interval and adjacent frames for one-frame seams. Keep technical, visual, human-playback and saved-platform results as separate fields; an Unlisted upload can be verified while human acceptance is pending.


- Produce start/peak/end evidence for diegetic cues and representative voice-over frames.
- Verify caption animated bounds and shot-specific character clearance.
- Inspect official logo and bag emblem stability, perspective, occlusion, and duplication.
- Review the CTA and essential text at phone size and full speed.
- Review device inserts in stabilized space and full context at dense sampling; a low reprojection error is not a visual pass.
- Inspect the final thumbnail at feed size and confirm exact headline spelling, qualifier, and official logo source.

Run the final validator after the last mux, bitstream metadata edit, or file replacement. Recompute the checksum afterward. Do not report a checksum or color probe captured before the final mutation.

Contract tests should assert durable invariants and current state transitions. Do not freeze an entire evolving manifest in a brittle equality assertion when only approval scope, request counts, paths, and release status are contractual.

Do not mark delivery complete from automated checks alone. Record the final checksum, machine results, and the outcome of the full-speed review. If the user has not yet completed phone-speaker and headphone review, state `READY FOR HUMAN PLAYBACK REVIEW`, not complete. Do not publish unless separately authorized.




| Observed problem | First action | Escalation and acceptance evidence |
| --- | --- | --- |
| Cropped mouth patch distorts or drifts | Restore the approved full-frame performance; inspect dry dialogue timing | If facial articulation still fails, replace the full affected performance within scope. Judge full-frame playback, not an isolated mouth crop. |
| Dialogue starts late or has dead space | Align actual selected words; inspect acoustic onset/offset and intentional pauses | Retiming limits belong to the package. Forced alignment is timing evidence, not speaker identification or viseme generation. |
| Character appears to talk without audio | Compare source beat, waveform and cue map | If the beat is intentionally silent, use a closed-mouth reaction. Do not invent dialogue to fill it. |
| Blazer/body and adjacent background deform | Separate subject-pixel defects from mask/plate defects | A clean background plus continuous full-subject matte repairs the plate only. Repair damaged subject pixels separately. Review all affected frames and joins. |
| Joke loses a necessary visual reference | Inspect the actual reference frame and original editorial function | Create an approved new scene that retains the joke's action, with new composition/artwork. Qualify unverified character identity; do not relabel a generic worker as a confirmed actor/character. |
| Music/effects stem needs replacement | Preserve dry approved dialogue; identify the exact background stem | Use an authorized original or licensed bed, record provenance and applicable download allowance, fit and duck it, then measure the final encoded mix. |
| Logo has an opaque white rectangle | Derive alpha from the official artwork; inspect deliberate white details | Add the requested outline or rounded backing and check both light/dark contexts. |
| Provider says done but output looks wrong | Inspect status, warnings, actual returned tool and downloaded media | Metadata is not fidelity. Probe dimensions/cadence/audio, inspect identity and motion, then stop at the authorized attempt bound. |
| Export matches the app name but misses the requested format | Identify the placement and version, then declare dimensions, crop treatment and safe area | Inspect the encoded frame at the intended placement. Keep a named 4:5 Feed cut distinct from 9:16 vertical variants when both are in the job. |
| Mix meets the loudness target but effects feel late or overpower the edit | Spot the visible contact and isolate the affected cue, stem, or shot window | Recheck onset against picture and compare momentary levels. Use integrated loudness and true peak to verify the final encoded file. |
| Current review points to a stale cut or old upload | Match the requested change, file hash, and platform ID to the latest evidence | Verify each published version in its own record. A newer local reframe only becomes the release after it is uploaded and verified. |

Methods that worked for one shot are candidates, not universal defaults. Keep a successful matte or full-frame performance when it is already accepted. Do not add lip-sync, motion interpolation, new voices, or a rebuild to every revision.


1. Lock the source edit, replacement cast/style, approved references and audio policy. Inspect the actual reference images; keep identity and scene-composition roles explicit. A cartoon lock overrides a hyperrealistic default.
2. Create and inspect scene stills before animation when that is the approved workflow. If audio drives the animation, select the final dialogue take before the paid performance pass. Expressive TTS and speech-to-speech voice conversion are separate operations.
4. Request one bounded candidate. Record requested/generated/edit durations separately; provider minimum duration may require handles that are trimmed back to the locked interval. Apply the package's clip limit to the entire generated clip including handles. The Confidentiality film's 15-second limit is not a universal provider rule.
5. Conform only the changed interval. Preserve earlier accepted repairs, audio, captions and bystanders according to the job policy. Do not start from an older upload merely because its browser tab is open.
6. Run affected technical and visual QA, followed by the authorized delivery stage. Record human playback acceptance independently.


Record provider/project/thread, input hashes, selected model, count/duration, quote or clearly labeled estimate, actual user approval and attempt bound in the existing job record. Reuse explicit same-job approval within its scope; a new source or materially changed paid request needs its own scope.

Check live balance and service state before a new paid submission. When no quote is exposed, resolve whether the existing approval covers that uncertainty before submitting. Do not invent an exact charge from a historical credit rate. Capture returned charges or attributable account deltas after generation; preserve uncertainty if other work was running. Downloads and generation may have separate allowances. No purchases, overages or automatic retries are implied.

After a timeout or uncertain charge, inspect the existing job before any resubmission. For a safety rejection, preserve/report the outcome and stop that request; do not route the same rejected content through another model/provider or rewrite it to evade the restriction.


- Bind each QA result to the actual final file hash. Declare replacement intervals as `[start, end)` and verify source/output frame timing and count.
- Use decoded frame hashes for an exact untouched-picture claim; label approximate similarity honestly. Copy and compare accepted audio/caption payloads and timing where compatible.
- Inspect repaired frames and adjacent cuts densely, then review native-rate pacing, captions, edges and audio. Automated success cannot establish subjective identity or human acceptance.
- For an authorized upload, save and reopen the exact new video ID. Verify requested visibility, persisted thumbnail, processing, truthful disclosure and manual captions in the viewer. Keep existing approved copy unless the user changes it.
- Record actual platform restrictions and checks with their time/video ID. An initial “No issues found” result is not legal clearance or a guarantee of future checks. Re-creation is a creative revision, not a detection-bypass technique.


For a reported anatomy or prop error, inspect the preparation, contact, release and next cut separately. Keep a connected shoulder, elbow and hand in frame; crop a stamp base only if the knob and hand still tell the story. For a laptop turn, check the physical topology after the reveal: the live display and keyboard must face the same viewer, with the base extending forward from the hinge. If the source puts screen art on the outer lid, use a physically correct, matched prop insert. A brief horizontal blur can bridge edge-on rotation. Resolve the blur before viewers need to read the screen.

Index every output frame for an exhaustive audit. Review cuts on both sides and investigate one-frame flashes and abrupt grade changes. Compare retained frames against the accepted cut if only specific intervals changed. Apply restrained grain to the picture before overlaying crisp captions and logos. Let actor attention or evidence motivate focus moves.

Measure Foley onsets on the isolated cue and pin them to visible contact or first travel. Remove an unsupported pop at the cue source and keep dialogue and score separate. After the last mux, verify the sample timing, loudness, color tags, captions and actual final hash. Rerun the affected checks after a correction and verify that the release uses that exact file.


For an explicit learning/hardening request, review the selected and rejected artifacts plus their QA records. Record each lesson as **symptom → cause supported by evidence → intervention → observed result → limit**. Use a small case record for project-specific values; update an existing stage reference only for a reusable decision. Link this playbook rather than duplicating it across skills.

On the next related job, apply the lesson as one observable check before the first candidate. An exact frame or audio packet comparison can prevent a deterministic regression. For creative judgment, use the relevant shot, sound, or placement at review size. When a correction repeats, promote the proven check to the earliest stage that could have caught it and verify that the check would have exposed the prior failure. Retire superseded advice from that stage to keep the route short.

Separate rejected methods, technically verified methods, human-accepted results and untested alternatives. Add runnable regression checks for deterministic helper defects; test decisions with realistic consuming-agent scenarios when delegation is authorized. Label self-review and structural validation honestly when independent evaluation is unavailable. Do not claim a skill is behaviorally proven from a frontmatter validator or prose-matching tests.

Update persistent memories only when the user explicitly requests a memory update, following the runtime's memory-write mechanism. Keep secrets out of all evidence. Skill changes do not authorize external tests, new paid calls, uploads or account changes.
