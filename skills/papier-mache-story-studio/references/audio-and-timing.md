# Dialogue, pacing, music and mix

## Dialogue is the timing authority

Reuse approved voices and selected takes. Record speaker/voice authority, original files, sample rate, words, phrase/word times and any permitted edits. Never silently replace a selected render because a provider selector has a similar name. Plan scene actions around the actual processed dialogue, not a provisional runtime. If the user has said to wait for their audio plan, do not lock dependent timing early.

Maintain source-frame, output-frame and sample clocks explicitly. Prefer rational/integer timebases; at 48kHz/30fps one frame is exactly 1,600 samples, but this is not true at every frame rate. Use rational conversion/rounding with documented boundary conventions. Store edit segments as half-open [start,end) ranges; map lips, captions, Foley, GIFs, camera and effects through the same edit map. Source events deleted by an edit are omitted, not silently clamped into a pile of events at the cut.

For regular/tight versions, keep the same message, selected words, identity and normal voice speed unless the user asks otherwise. Remove waveform-verified dead air and excessive static holds, not breaths that carry meaning, punchline timing or continuous walks/paper actions. Protect action ranges before choosing cuts. Compare word coverage and exact retained dialogue samples. Use small fades in verified quiet gaps to prevent clicks. Re-time captions and hooks; do not merely copy a regular SRT to the tight cut. Keep internal cut labels out of public titles unless requested.

## Soundtrack arc and source research

Use an original score with an actual narrative arc: curiosity, investigation, acceleration, reveal, resolution. Choose instrumentation that leaves space for the voices. The reference's final candidate used an adventure/heist ensemble and a complementary unpitched percussion layer; this is a useful option, not a mandatory genre for every niche.

If research is requested or needed, inspect relevant current videos and actual sound design where tools permit. Separate observed audio behavior, automated analysis and creative inference. High view counts do not prove that score choices caused performance. Borrow craft principles, not recordings, melodies or sonic branding. Avoid repetitive research for routine repairs.

Suno or another provider is optional. Discover current capability/account state and pricing before new paid work. Scope approval per job. Record prompts, provider job IDs, takes, native files, exact debit and chosen source. A prompt specifying BPM/key/length/no vocals is an intention; measure/listen to the returned audio. Do not call a first returned take “listening-selected best” unless it was actually auditioned.

Layer only compatible sources. A sparse percussion stem can support a full score; stacking unrelated full mixes often creates competing keys, grooves, low end and vocal masking. Check phase, transients, apparent tempo/key and arrangement by listening. Expose added percussion in selected story windows with eased fades rather than full-time loudness.

If downloads are confusing, inspect provider selection state and actual received files before retrying generation or unlocking again. In the source run WAV selection added to an already selected M4A; the browser returned only M4A and a subsequent download wait stalled. Reopening the unlocked track and selecting only WAV solved it without regeneration. Treat downloads/unlocks/credit debits as distinct events; this behavior is provider-version-specific.

## Musical conform independent from dialogue cuts

Keep an underlying musical phrase continuous across conversational gaps. Edit a shorter version at musically suitable points, crossfade the actual join and preserve the ending. Apply modest pitch-preserving tempo conform to music only when it sounds acceptable; do not stretch dialogue just to fit a score. Inspect real beats before calling cuts bar-aligned.

For a centered crossfade of length c around source boundaries a and b, blend [a−c/2,a+c/2) into [b−c/2,b+c/2) and resume after b+c/2. This removes exactly b−a; a naïve concatenation can unintentionally remove an extra crossfade length. Verify sample counts and musical feel after conform.

## Ducks that preserve momentum

The failed mix compounded a roughly −10.75dB automatic reduction with an extra −18.42dB editorial dip, briefly approaching −29dB. Do not stack broad threshold ducks and editorial mutes without inspecting their combined envelope.

A tested **starting preset**, to adjust by listening:
- Merge dialogue phrases separated by less than 600ms.
- Up to 4dB broadband music reduction with 200ms pre-roll, 180ms smoothly eased attack, 180ms hold and 850ms release.
- Apply separate, speech-aware mid-band space only if needed: the source used 500–4,000Hz EQ reduction up to 6dB on music and 4dB on percussion. This is additional to the broadband duck; do not claim every frequency is reduced by only 4dB.
- Preserve bass/high rhythmic presence and inspect gain slopes plus phrase gaps. Foley/hook accents must not mask words or become jumpscares.

Normalize/level source buses before automating; a duck preset is not a cure for a badly balanced score. Maintain dialogue, music, percussion, effects and combined background stems. Sidechain based on authoritative dialogue timing rather than only an unstable amplitude threshold. Inspect starts/ends, breath gaps and the formerly over-ducked correction beat in headphones, speakers and a phone/mono presentation.

## Master and verify encoded results

A practical SDR social-video target is about −14 LUFS integrated with true peak ≤−1dBTP; use codec margin (the source limiter ceiling was −1.8dBTP). Adapt to platform/brief rather than treating targets as universal requirements. Loudness target, limiter ceiling and actual encoded measurement are distinct.

The source's first linear-gain-only master would have exceeded true peak at the loudness target. Measure, apply transparent transient limiting if needed, remeasure PCM, encode/mux and remeasure the actual encoded AAC. Account for oversampling latency and exact sample counts; avoid clipped peaks, extra padding, truncated tails or discontinuities.

Save native sources plus 24-bit/48kHz working stems and listening copies where supported. In a score-only revision, verify isolated dialogue PCM and picture are preserved; common final mastering/encoding means final AAC speech is not byte-identical. Full decode checks, loudness/peak measurements and mono numerical checks do not replace human listening for intelligibility, musical excitement, vocals, artifacts or acceptable ducking.
