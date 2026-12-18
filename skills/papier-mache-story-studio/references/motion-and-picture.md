# Micro-actions, camera, light and hooks

## Animation from a unified clock

Evaluate pose as a deterministic function of source time/frame. Arbitrary seeks must match sequential playback; reset state or seed procedural variation. Accumulating physics, CSS timers or native GIF clocks must not drift away from the render clock. Select the renderer available in the project; adapt existing working machinery rather than rebuilding it for every story.

Block locomotion and prop contacts before secondary animation. Each important action has a preparation, onset, readable contact/reveal and settle. Layer subtle breathing, eye attention/blinks, head attention, shoulder weight, gesture follow-through, clothing lag and paper flex only where they support acting. Do not apply identical perpetual oscillation to every part. Preserve deliberate joke pauses and leg/hand action cadence.

Tie Foley to actual events, not guessed narration timestamps: heel contact, paper first contact, slide, page turn, folder open/close, calendar tap, stamp, object landing. Give cues IDs, material, contact point, source frame, sound-file onset offset, gain and pan. The source episode's frame numbers are examples in source-code/events.json, never new-story defaults. Mouth/expression states follow selected take phonemes or measured speech timing, with whole-head substitutions if that is the chosen method.

Transitions should carry cause and effect: a paper sweep reveals the next evidence plane, a prop move motivates an insert, a glance motivates a focus pull. Use scene geography and match action before adding decorative wipes.

## Optical hierarchy

Keep world, actor, evidence and caption/UI planes separate. Use a few motivated pushes, pans and rack-focus changes to move attention. Give the audience time to read important evidence. Pull focus between appropriate layers, then resolve both papers before a comparison/stamp that needs both. Keep faces sharp when their reaction matters. Caption layers stay sharp and outside world blur, shake, grade masks and lens distortions unless an explicitly designed exception is reviewed.

Evaluate camera position, zoom and their changes on adjacent frames at shot boundaries, edit points and cue onset. Multiplying a nonzero pan by an abrupt boolean can cause a jump even when the pan itself is eased. The source project had an 18-unit discontinuity at 8.2s; easing in the pan amplitude over 8.2–8.55s fixed the entrance. Use continuous onset/exit envelopes and inspect the actual encoded frames. Do not smooth intentional cuts into drifting camera moves.

Lens breathing, subtle perspective/zoom, restrained depth blur and a low-energy streak can add depth. Motivate effects from a visible window/practical/source, prevent ghosts across faces and text, and avoid constant flares, random shakes or repeated bright flashes. No effect is compulsory merely because the reference used one.

Inspect anatomy and prop geometry through the action, especially the active shoulder, elbow and glove at contact and release. A stamp insert can end at the handle when the connected arm and single flat slide remain legible. Check the actual physical side of a device: a laptop reveal should expose the keyboard, trackpad and inside display from the same side of its hinge. Use a matched insert when source geometry is wrong. A short sideways blur belongs on the turn and should clear before the evidence needs to read. Check adjacent encoded frames and align paper scrapes to visible travel.

## Lighting, compositing and color

A useful starting setup: soft warm key, cool window fill/spill or rim, warm practical accent. Adjust to the niche and scene. Anchor masks and lights to the correct world layer, preserve cast shadows and grounding, avoid cutout halos. Separate source light direction and color grading; global overlays cannot repair contradictory baked shadows.

Use restrained highlight warmth/shadow coolness, gentle toe/shoulder and controlled saturation that preserve skin and paper texture. Inspect clipped whites, muddy shadows, noisy masks and color consistency across insert shots and hooks. Grade the picture before sharp captions where possible. Export a declared color space/range; for the source's SDR path use BT.709 primaries/transfer/matrix, limited-range yuv420p. Verify actual encoded tags, not just command arguments. Some FFmpeg/libx264 combinations need explicit x264 colorprim/transfer/colormatrix parameters.

## Strategic visual hooks

Choose a few unexpected, relevant beats: an invoice that returns, an empty chair reveal, an exaggerated paper pile, a witty character reaction or a short matching reaction insert. Align the visual reveal/arrival and one appropriate sound accent with the story turn. A quiet beat can improve contrast. Avoid clutter over explanation, duplicate captions and constant interruption; retention improvement is a hypothesis until measured.

Inspect media metadata and decoded frames: JPEG screenshots of GIFs are stills. If animation is wanted and only a screenshot exists, find a matching animated source with suitable usage rights or create original animation. Keep provenance. Download availability, platform embed permission and an automated copyright check are not blanket reuse rights.

For full bleed, fill the frame with a deliberate cover crop that preserves the subject and necessary text. For cutouts, remove the background consistently across frames, refine alpha edges and add a designed filled background or integrated scene shadow; inspect temporal matte flicker. Do not stretch faces or leave accidental bars. Low-resolution memes can be intentionally brief but are not equivalent to a premium photographic asset.

Map hook time from the source timeline into each output edit; control GIF/video frame selection explicitly for deterministic rendering. Audio comes from a licensed/generated cue or an authorized original track, not an assumption that all GIFs include sound. Do not clone reference recordings or sonic logos.

## Resource-aware rendering

Render a representative synchronized 15–20s scene including walking, a hand/prop contact, dialogue, focus and one hook before the full render. Shorten to what proves the risk when appropriate. On limited hardware, cache static/blurred backgrounds at a suitable resolution, cull fully occluded layers and keep diagnostic geometry sharp. Do not degrade foreground silhouettes to hide compute limits.

When only audio changes, copy valid picture streams and verify frame packet clocks/payload identity. When a local picture defect changes a few frames, patch only if the container/timing workflow supports reliable identical replacement and affected QA. One-off repair scripts are not general-purpose production stages.

## Continuous miniature staging profile

When requested, replace static holds and unrelated photographic cutaways with a reusable miniature that matches the accepted architecture, materials and lighting. Establish an empty room, then add distinct requirements through individual prop arrivals, readable contacts and settles. Keep furniture scale and floor positions coherent; distinguish a proposed delivery route from a completed delivery. Physically anchor assembly, timing and terms tags to the planning model; author their lettering separately from generative motion.

Give each shot a deliberate beat-by-beat action and purposeful camera path. Breathing and blinks support the cast but do not replace meaningful gestures. Keep shoulder/neck/body connections intact, and inspect the new gesture with optics off; native rigid limb motion is preferable to a broken deformation. A shoulder reaction requires an angle-specific connected body, not a disembodied head card. Anchor a recurring question badge to the checklist it refers to.

Recheck important print at phone size, then inspect dense contact and shot-transition frames. Use actual waveform tails as well as word alignment when trimming a close; alignment may end before an audible final consonant or syllable. When the user requests a one-second hold after the last word, preserve the complete native performance, round the hold to the output frame clock and let the music finish without adding another joke.

Do not hold two complete arm images at partial opacity as a substitute for articulation; this creates ghost hands. Use one opaque angle-specific pose or a coherent single-surface deformation. Split depth deliberately when a hand or pencil reaches over the model: keep the torso/rear arm behind, and draw the connected reaching segment in front where physical contact requires it. Inspect the shoulder, cuff, wrist, grip and pencil tip together.
