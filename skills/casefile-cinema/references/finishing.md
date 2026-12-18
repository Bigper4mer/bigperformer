# Finishing, verification and delivery

## Picture

Build a frame-accurate edit with half-open shot intervals [start,end). The initial format preset is UHD 3840x2160 / 24fps; never keep an obsolete 90-second lock after a human-approved 120-second revision. Do not accelerate speech to force a fit.

Reuse complete accepted performances and silent reaction excerpts. Group short compatible upscale sources only if the original cut positions and decoded frame identity are verified. Preserve requested, returned, usable and final-edit durations separately. Some generated 1080p media is 1916 pixels wide; pad symmetrically instead of stretching if that is the intended appearance.

Keep exact logo, prices, comparison terms, email UI and quote typography as deterministic vector/text layers at final resolution. Do not ask a video model to preserve exact small text through every frame.

Before final screen/paper rendering, use sequential feature tracking with forward-backward checks, robust plane fitting and measured local smoothing. Independent frame-by-frame homographies can jitter. Keep hand/contour mattes independent of the plane; check moving occlusions and joins densely. A background replacement cannot repair deformed pixels inside a face/blazer.

A few silent handoffs can use very short dissolves; retain purposeful action cuts and sound bridges elsewhere. Do not dissolve over speech merely to conceal a mismatch. Tone-map an HDR excerpt into the approved SDR look before upscale. BT.709 metadata alone does not tone-map HDR.

## Audio and captions

Select full native voice downloads; decode and verify actual audio duration, not just container headers. Explicit expressive tags guide performance but the returned take still needs listening. Forced alignment maps known words to time; it is not diarization, voice conversion or viseme synthesis.

Use complete synchronized audio for on-camera performances. Narration and offscreen lines can be placed separately. Remove accidental generated audio from silent shots. Preserve intentional reaction silence. Use an original instrumental, editorially extend at musical boundaries when appropriate, and duck under dialogue.

Format target: -16 LUFS +/-1 LU integrated and <=-1 dBTP in the final encoded file. Measure PCM, encode, then measure actual AAC using loudness analyzer INPUT fields. The analyzer's hypothetical normalized OUTPUT values are not the existing file's loudness. Keep dialogue and music/effects premaster stems and document any final master gain.

Align selected final speech, manually correct names and punctuation, and create readable English SRT/VTT. Ignore unsupported ASR phrases over music. Caption word count, cue count and spoken-cue count are distinct metrics. Changed dialogue invalidates old alignment/captions.

## Export command

`export` accepts an already-conformed, BT.709-tagged picture/audio master matching the project geometry/frame count. It refuses existing output names. It does not master audio, assemble the edit, tone-map HDR or perform AI upscaling.

Default delivery: two-pass H.264 High, 45Mbps target / 60Mbps maximum, yuv420p, explicit BT.709 limited range and AAC configured 384kbps / 48k stereo, faststart. These are this format's UHD24 preset, not universal platform requirements. AAC's actual average may be lower than the configured bitrate; report both when auditing. Highest-quality archive remains a ProRes 422 HQ/10-bit plus PCM master created by the selected NLE/finishing pipeline.

The helper fully decodes, probes, hashes and measures the output. A pass is technical, not human acceptance. Run `inspect` separately for any other export. Compare media hash to its QA record; changed bytes require affected checks again.

## Delivery and pin

Prepare approved title, concise funny description with a truthful service benefit, framed/transparent official logo, readable premium thumbnail, manual captions, requested visibility and truthful platform disclosure. Production commentary need not be added to the public description; required platform questions must be answered truthfully.

For an authorized YouTube upload: wait for save, reopen the exact video ID, verify Unlisted visibility, exact saved thumbnail/title, 4K processing and viewer decode, published manual caption track, disclosure and actual dated platform checks. A draft caption is not a published track; an initial “No issues” result is not legal clearance or a future guarantee. Public release and human playback acceptance remain separate.

If pinning is authorized: use one useful joke/question plus relevant CTA, post under the intended channel, pin the exact comment and reload to verify “Pinned by” or the Unpin action. Capture the permalink and proof. Posting a normal comment alone does not satisfy pinning. Do not expose internal budgets, customer information or production logs in the comment.
