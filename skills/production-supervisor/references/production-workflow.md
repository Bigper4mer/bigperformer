# Production Workflow

## Package isolation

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
  scripts/
  scene-map.json
  mouth-cues.json
  voice-lock.json
  production_manifest.json
```

Keep API keys only in an ignored `.env.local`. Never print or serialize credentials, request authorization tokens, or copy them into manifests.

## Resume only the affected stage

For a bounded revision, reuse the current brief, locks, approved assets and valid QA for unchanged bytes. Read only the affected section below; the full review order applies to new production, not every edit. Keep one package job record and link evidence rather than creating parallel logs.

## Production preflight

Run a bounded preflight before paid generation or a long render:

- A nonempty API-key variable is not proof of access. Make a safe live account/model/voice metadata request and stop on authentication failure; never print the key.
- Verify required FFmpeg encoders, filters, color-tagging support, fonts, and helper runtimes. Do not discover a missing text or compositing filter during final output.
- Probe every reference file and inspect a reference-board composite before generation. Crop or mask registration marks, editor guides, and unrelated logos so the model cannot reproduce them.
- Confirm source and output paths, available space, and a short encode/decode canary.
- Reuse a completed preflight within the same job only while the relevant inputs and environment are unchanged. Recheck after changes, failures or uncertain state; current account/quote checks remain required before a new paid submission.
- Record which steps consume paid requests and guard against duplicates. Existing successful output or an uncertain paid response requires status/result inspection before resubmission; do not assume the provider supports an idempotency key unless documented.

Run `scripts/media_preflight.py` from the production skill for bounded local runtime and reference-hash checks. A timeout, including an unhydrated cloud-backed file, is a blocker rather than a pass. Check only task-required dependencies. For video work, use a verified bundled Node runtime when the PATH runtime is broken; do not silently reinstall or upgrade a functioning lockfile. The preflight does not test provider authentication, codecs/filters, fonts, browser login, or final-mux quality; perform the applicable checks separately.

## Targeted playback repair

1. Open the exact delivered master and inspect the user's named windows plus adjacent cuts at native frame rate. User-visible flashes override a previous automated pass.
2. Check half-open frame ranges, accidental one-frame sequences, source in/out points, gaps/overlaps, end-frame sampling, and CFR/VFR timestamps. Do not assume dropped frames or apply interpolation merely because a flash occurs near a cut.
3. Give a short timecoded intervention plan. Follow the user's requested scope: diagnosis only does not authorize edits; an approved fix should repair the smallest responsible timeline/compositing segment.
4. Prefer clean cuts when approved. Retiming the overall edit does not authorize stretching character dialogue out of sync. Narrator remains voice-over and never drives visible character mouths. Speech cues must be mapped to the correct locked voice before lipsync.
5. Render a short canary of the repaired window, inspect native-rate and phone-size playback, then render one versioned final. Recheck the final mux; do not accept the canary as final proof.
6. Finish the requested ending explicitly: count the fully readable CTA hold separately from fade time, leave the URL unobscured, and carry a verified music bed through the close with a fade. Reuse approved music with recorded provenance; duck against dialogue without changing its alignment.

For Case Is Open, the approved V9 contract is 24 fps/28 seconds, end-card hold 24–27 seconds and fade 27–28 seconds. This is a project-specific decision, not a universal duration or a reason to restore the superseded 46-second edit.

## Picture analysis

- Verify the source checksum before rendering.
- Probe the actual media with `ffprobe`; do not trust filenames or prior notes.
- Create dense contact sheets around cuts, gestures, mouths, props, transitions, and final poses.
- Use exact frame numbers for synchronization. State the range convention.
- Preserve source timing unless the user explicitly approves retiming.
- If scaling is required, scale once with a declared algorithm and preserve color metadata.
- Correct illegible generated text only with neutral, claim-free post graphics unless approved evidence supports stronger wording.
- For chained generated clips, use the actual decoded final frame of clip N as the start reference for clip N+1. Do not rely on a nominal end anchor that differs from the delivered clip.
- Preserve approved versions. New tracking, dialogue, caption, or mastering passes receive new filenames until the replacement passes review.

## Editable motion-graphics revisions

- Map the reference and output timelines independently when holds or cuts move. Spot Foley and tracked inserts from output frames. Keep one scene map and update the relevant ranges, plate in-points, and holds when reconforming footage.
- Keep deterministic graphics, typography, footage, and sound separate. When reusing artwork or an existing voice take, preflight the actual files needed for the affected stage and validate their decoded contents. Use the package's approved references and pose data for a small insert, then check forward and reverse seeks if the composition itself changes.
- For an isolated motion repair, rerender the affected span when viable. Verify adjacent frames and presentation timestamps after joining. Use decoded frame comparisons outside the changed span if the handoff promises exact picture preservation.

For the Studio launch-film format, use [Studio Launch Motion](../../launch-motion/SKILL.md) for boarding, layer design, and the case study.

## Approval gates

Explicit approval is required for paid generation, publishing, consequential claims, or external communications. Existing explicit same-job approval remains valid within its scope and cap; do not request it again merely because work resumed. Before paid generation, report the maximum request scope and verify the live account, required models or voices, current credits, and applicable rights. If a paid capability is unavailable, use the approved fallback rather than silently changing the production.

## Review order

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
