# Contracts and QA

## Machine-readable contracts

Maintain these contracts when the workflow uses dialogue or post-produced brand elements:

- `scene-map.json`: visual beats, exact frames, transitions, props, screen direction, and editorial purpose
- `mouth-cues.json`: speaker, sync mode, frame range, gesture peak, timing tolerance, primary/fallback text, audible boundaries, and selected take
- `voice-lock.json`: voice IDs, model, settings, seeds, request IDs, take results, and alignment paths
- `production_manifest.json`: source and asset checksums, picture geometry, approval state, audio assets, measured mastering values, export contract, and status

The selected take's actual wording is authoritative across all contracts and public captions.

## Fintech-quality creative review

Use these checks for enterprise briefs or work that depicts a financial, purchasing, or other high-trust decision. Apply the parts that affect the deliverable.

- Make the main decision and the next action clear. Use consistent typography, accessible contrast, readable holds, and motion that explains the interaction. Check the actual mobile or desktop placement, especially text, data, captions, marks, and CTA overlays.
- Verify any visible prices, savings, metrics, vendor terms, and consequential claims against approved evidence. Use illustrative values and labels where appropriate. Keep client data, credentials, purchase records, and unapproved logos out of production inputs and public frames.
- Review narration, captions, and visible data together. Check labels and amounts word for word, keep key information comprehensible when muted, and inspect for distracting flashes in the intended visual sequence.
- Keep source asset, license or approval, build version, export hash, QA result, and applicable saved platform state traceable in the existing record. Describe creative acceptance, exact-file validation, and public release separately. Treat this as a creative and production standard and use the applicable specialist review for regulatory or certification claims.

## Final media checks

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

After an encoder upgrade, test a short encode and probe the result. The locally verified FFmpeg 9.0.2/libx264 build omitted transfer/primaries with generic output flags alone; adding `-x264-params colorprim=bt709:transfer=bt709:colormatrix=bt709` preserved all tags. Apply this only to libx264 H.264 encodes whose declared contract is BT.709, then verify the actual mux. Do not apply it to HDR or other color contracts.

## Picture-only polish

Start from the accepted picture backbone, not an earlier captioned export. Change only requested graphics, grading or framing; preserve frame count, cadence, selected performances and audio policy. Use the official logo artwork rather than a model redraw. Keep grain/vignette restrained when requested and label synthetic grain honestly. Preserve existing photographic focus unless a deliberate depth mask or tracking pass can protect faces, hands and edges; a generic blur is not a substitute for depth of field.

Record the baseline path/hash and half-open replacement frame ranges. When untouched picture must remain exact, compare decoded frame hashes outside those ranges; SSIM is similarity evidence, not decoded identity. For copied audio/captions, compare payload and timing, not MP4 container hashes. Inspect every short repaired interval and adjacent frames for one-frame seams. Keep technical, visual, human-playback and saved-platform results as separate fields; an Unlisted upload can be verified while human acceptance is pending.

## Visual evidence

- Produce start/peak/end evidence for diegetic cues and representative voice-over frames.
- Verify caption animated bounds and shot-specific character clearance.
- Inspect official logo and bag emblem stability, perspective, occlusion, and duplication.
- Review the CTA and essential text at phone size and full speed.
- Review device inserts in stabilized space and full context at dense sampling; a low reprojection error is not a visual pass.
- Inspect the final thumbnail at feed size and confirm exact headline spelling, qualifier, and official logo source.

Run the final validator after the last mux, bitstream metadata edit, or file replacement. Recompute the checksum afterward. Do not report a checksum or color probe captured before the final mutation.

Contract tests should assert durable invariants and current state transitions. Do not freeze an entire evolving manifest in a brittle equality assertion when only approval scope, request counts, paths, and release status are contractual.

Do not mark delivery complete from automated checks alone. Record the final checksum, machine results, and the outcome of the full-speed review. If the user has not yet completed phone-speaker and headphone review, state `READY FOR HUMAN PLAYBACK REVIEW`, not complete. Do not publish unless separately authorized.
