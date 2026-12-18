---
name: audio-engineering
description: Audio engineering playbook for dialogue cleanup, EQ, compression, mastering targets, and ad/podcast-ready delivery. Use when mixing, mastering, restoration, or audio chain troubleshooting is requested.
---

# Audio Engineering Skills

## Objective

Prepare clear, intelligible mixes for the intended listeners and playback device.

## Core Audio Chains (Commercial Standard)

### 1. Dialogue Processing (AI Voice Agents & Interviews)

- **Noise Reduction:** RX Advanced (Voice De-noise) before any dynamic processing.
- **Subtractive EQ:** High-pass filter at 80Hz. Cut boxiness around 250-400Hz.
- **Compression:** Fast attack (2-5ms) / Medium Release (100ms) with a 3:1 ratio to keep vocal upfront.
- **Additive EQ:** Slight air boost (+2dB) at 10kHz+ for clarity.
- **De-Esser:** Target 6kHz-9kHz to tame sibilance.
- **Limiting:** Ceiling at -1dBTP (True Peak), targeting -16 LUFS to -14 LUFS for streaming platforms.

### 2. Commercial / Ad Mixing

- **Duckng/Sidechain:** Ensure music bed dips 4-6dB when dialogue is present (Sidechain compression triggered by the vocal bus).
- **SFX (Sound Effects):** Layer risers, impacts, and whooshes. EQ out the mid-range of SFX to make room for dialogue.
- **Master Bus:** Mild bus compression (Glue compressor, slow attack, fast release) and a final True Peak Limiter.

## Platform Standards (Delivery)

- **YouTube/Social Media:** Target -14 LUFS integrated. Max True Peak at -1.0 dBTP.
- **Podcast/Audio-only:** Target -16 LUFS integrated. Max True Peak at -1.0 dBTP.

## Synthesis & AI Audio

- Use ElevenLabs / Lovo AI for primary voice generation, but ALWAYS process the raw export through the **Dialogue Processing** chain above to remove structural synthesis artifacts and add warmth.


Record a per-speaker policy: retain source voice/words/delivery, replace voice only, or rewrite dialogue. A visual character replacement does not imply permission or a need to synthesize that speaker's voice. Apply the generation/alignment steps below only to changed dialogue; reuse valid timing for unchanged recordings.

For a picture-only revision, copy the accepted encoded audio stream when compatible with the export, then compare the extracted audio payload hash before and after. If mixing or encoding is necessary, disclose that change and verify audible timing and content instead of claiming byte identity. Preserve the user's selected voice and take; do not audition alternatives without a reason.


For timing complaints, inspect the dry dialogue, transcript, source beat and picture before editing. Forced alignment maps known words onto audio; it does not identify the speaker or create phoneme-accurate mouth shapes. A silent reaction may be intentional. Trim quiet boundaries and adjust pauses within the approved timing policy before regenerating speech; preserve breaths, punch lines and the picture edit. Store any time-stretch limits in the package rather than copying another film's bounds.


For each cue record:

- stable cue ID
- speaker
- sync mode: `diegetic`, `voiceover`, or `brand_voiceover`
- start-inclusive/end-exclusive frame range
- gesture or mouth peak
- allowed frame tolerance
- primary and shorter fallback wording
- maximum audible duration
- selected take, actual wording, request ID, and alignment path

No dialogue may occupy speech-free chase, inspection, card, or transition beats unless the picture analysis supports it.


- For every diegetic cue, inspect a full-frame dense sheet and a mouth-region sequence at one-to-three-frame intervals around the proposed onset and ending.
- Record verified mouth-active ranges separately from the broad editorial window. A gesture peak does not prove the mouth is open.
- Place the audible onset inside a verified mouth-active range. Do not land on a closed-mouth bridge between two active ranges.
- If the existing wording misses the only usable mouth range, use the approved shorter fallback and regenerate only that line. Preserve the prior take and document the override.
- Treat TTS character timing as take-selection evidence. Treat forced alignment on the final assembled dialogue as the definitive caption/transcript timing.


- Generate each line independently; never extract words from a composite take.
- Capture timestamp alignment from the TTS response.
- Compute the first and last non-space audible character boundaries.
- Compare audible duration to the approved window. Do not use MP3 or container duration as the fit test.
- Limit time adjustment to the approved threshold; use the approved shorter fallback when needed.
- If a locked diegetic line still cannot fit, preserve the accepted take and repair its timing or the affected shot within authorization. Omitting or rewriting that line requires permission or an already approved fallback.
- Preserve fixed settings and seeds per character. Never substitute a voice without approval.

For long provider takes, download the native complete audio using the supported download control and decode it to verify content/duration. A streamed preview may be incomplete despite a plausible MP3/container duration. Preserve incomplete downloads as rejected copies; do not pay to regenerate a take merely because its preview download was truncated. Explicit expressive tags guide delivery, but the selected take still needs listening and exact-word review.


Assemble selected takes at their picture frames into a dialogue-only 48 kHz preview. Confirm the correct character speaks and that the audible beginning and ending fit the evidence window. Voice-over cues must remain explicitly identified in internal contracts, even though production labels never appear on-screen.

Align the final assembled dialogue after timing edits. Use that result for transcript and caption timing; a validated local aligner is suitable when available.

Build the transcript from the selected take's actual wording in playback order. Save the alignment with the audio hash, transcript and request ID when provided. Reuse it while those inputs are unchanged; changed audio or wording invalidates it. Inspect an uncertain paid alignment request before resubmitting, and use existing valid results rather than paying again.


Spot each foreground cue against the delivered picture. Record the visible trigger, effect onset, direction, and tail. If a new plate changes the physical action, retime or remove the obsolete contact. For moving objects, export or evaluate the render pose at output frames and use it to shape stereo position, level, and tail length. Separate the short contact from the engine or movement body so the contact can read without raising the whole mix.

When the master feels uneven, compare scene-level or momentary loudness and repeated limiting against the picture as well as integrated LUFS and true peak. Address overloaded attacks in the relevant stem, maintain atmosphere through quieter beats, and recheck on headphones and in mono or phone playback. Keep a before/after measurement on the actual final encoded mix.


Premaster isolated dialogue with processing proportionate to the recording: approximately 80 Hz high-pass, controlled low-mid reduction, moderate compression, de-essing, restrained air, and true-peak-safe limiting. Center dialogue, place owned effects intentionally, and duck music beneath speech.

Render a 24-bit/48 kHz premaster WAV. Measure that actual file, feed its measured values into the second loudness pass, control true peak with codec margin, and render a 24-bit final WAV. Never reuse measurements from an earlier render. Encode AAC only once during final muxing.

Render the ducked score and SFX bus separately before adding dialogue. That background-only stem must:

- use the same ducking automation as the final mix
- contain the intended effects as well as music
- contain no dialogue
- be padded and trimmed to the exact picture duration
- be probed for duration, sample rate, channel count, and audible content

After any remux or metadata repair, remeasure the actual final AAC rather than assuming the earlier audio measurement still describes the deliverable.

When loudnorm is used as an analyzer, report its INPUT integrated loudness/true-peak fields as the measurement of the existing file. Its hypothetical normalized OUTPUT fields do not describe the unchanged input. Encoder target bitrate and actual probed average bitrate are separate facts; do not certify AAC384kbps solely from a384k setting.

Use the user-approved platform target. For the established Shorts workflow, verify approximately -14 LUFS integrated, LRA no greater than 10 LU, and measured true peak no higher than -1.0 dBTP.
