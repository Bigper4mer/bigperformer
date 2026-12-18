---
name: gsap-video
description: "Use this skill to build a seekable Hyperframes composition."
---

# Build a seekable Hyperframes composition

Start from the current brief and available source files. Identify what is approved and what may change. Ask only for missing inputs that affect the result.

## Method

1. Set canvas, duration and fps in a timing contract.
2. Register a paused timeline, load fonts and assets before capture and derive every state from frame time.
3. Compare forward and reverse seeks at every shot boundary.

## Deliverable

Record canvas, frame rate, duration, key poses and dependencies. Verify repeatability by seeking to the same frame from both directions. Report any visible jumps or unreadable labels.

Preserve originals. Obtain approval before spending money, distributing files or publishing.


- Open the nearest project instructions, brief, existing manifests and asset tree. For revisions, record the starting source revision or hash and inspect the actual cut around the requested change. Identify approved shot boundaries, words, logo, protected faces and product surfaces, silent holds and audio cuts.
- Accept a URL, brand name, PDF, photos, product footage, or an existing cut. Extract the audience, buyer problem, offer, proof, CTA, terms that must survive, and placement. Use official product and brand sources for current facts. Treat customer quotes, pricing, savings, rankings, availability, scope, rights and certifications as evidence-dependent. Omit unsupported claims or record gaps in the internal brief.
- Lock role-specific sources for artwork, product geometry, palette, type, imagery, voice and casting. Study references for timing and visual decisions. Record viewed ranges and distinguish observed shots from transcript-derived story cues. Draw original frames and use approved logos and product details.
- For product ads, show the real product doing the thing people buy it for. For services, visualize a recognizable before-and-after action or deliverable. Treat illustrative UI or scenarios as illustrations and clarify where context requires it.
- Start with the existing package or copy the bundled brief example. The storyboard command checks timing, review frames and claim references before emitting a Markdown board. Use an illustrated board or contact sheet when useful.


Use these narrative beats as a starting point, then adapt their count and duration.

| Beat | Viewer should see |
| --- | --- |
| Hook | One concrete symptom. The first frame supplies useful context and motion starts immediately. |
| Proof | A product action, detail or plausible before-state that confirms the hook in the opening third. |
| Change | Action causing the solution, followed by evidence that the state changed. |
| Payoff | What the buyer gets or keeps, with material terms where relevant. |
| Close | Brand and one next step with enough reading time. |

Write exact spoken and on-screen copy, frame start and exclusive end, focal target, camera or object action, handoff to the next shot, sound cue and stills to review. Read dialogue aloud before generating. Budget time for a reaction, product reveal or title. Shorten words, extend a shot or edit the score if the cut is rushing. A 24 fps 30-second ad has 720 frames, indexed 0–719. A two-to-three-second CTA hold often works in short vertical delivery. The brief owns the final duration.

- Use a fixed gaze axis. Give foreground details a story function. Let the current word direct the eye to the relevant object. Carry a contour, position or direction into a match cut. Cut directly when the proof calls for it.
- Put one typographic thought on screen at a time. Start near 3× headline-to-kicker cap height where legibility permits. Break words by meaning. Critical copy must survive the size and crop of a real feed.
- Keep active images alive with a scan, a hand motion, small parallax or a shift of focus. Allow a readable reaction or final hold. Remove repeated whole-screen moves and drift that competes with the proof.
- Lock the edit map before paying for new performances or voice takes. Capture rights to source media, music and voices for the intended venue.


Keep one job record. Track claims and sources, exact input IDs and hashes, shot windows, approvals by provider/amount/scope, authorized destination, usage rights, revisions, outputs, measured checks and open issues. Keep credentials and private source attachments outside distributable packages. Put review media and release-ready assets in clearly named files.

Use one strong candidate by default. For a routine repair verify the changed region and its continuity. For a new edit, watch the whole cut for buyer comprehension, then watch for timing and legibility. Check audio separately.


- Build cues against edit frames. Align the opening landing, proof flips, character actions, transitions and final brand lock to intentional transients. Let short rests support punchlines and reading. If a score requires visible speed jumps, edit it at phrase boundaries or replace it. Use an instrumental with the intended usage rights. Reuse a matching selected track before generating another.
- Record selected voice, authorized owner and approved delivery. Align natural takes to the shot slots and proof words. If a line does not fit, rewrite or rebalance within approved timing before heavy time stretch. Keep source dialogue in replacement-only work when required. Build SRT or VTT from the final takes and read back cue timing and punctuation.
- Keep a 48 kHz stereo master and separate music, SFX and dialogue stems, all starting at the same 00:00 and ending at the locked runtime. Where needed, create a separate ducked background. Ride music under speech offline with phrase-length fades and optional frequency-selective carving. Check for hollow pumping, lost consonants, aggressive transients, clipped breaths and tail truncation.
- Keep HyperFrames audio clip levels static using the runtime's declared volume and edge-fade fields when supported. Bake creative level automation into a local stem or master. Never tween audio volume in GSAP. Use one picture stream and a separate full-length audio master per cut. Keep the cinematic cut's effects on the same frame map.
- A practical review target for social stereo is about −14 to −16 LUFS integrated with encoded true peak at or below −1 dBTP. Match requested platform or broadcast specs instead when supplied. Measure the final AAC readback separately. Use phone-speaker, headphone and audio-only listening for speech, transitions, bass, balance and ending.

Example local remux when the picture is already final and WAVs are the exact runtime:


Read the integrated loudness and true peak in the final summary. Verify the samples and edits against picture rather than using a trim option to hide a mismatched master. Use the verifier's alternate-cut comparison to prove picture identity.


- Deliver a review or approved MP4, alternate audio versions if requested, timed captions and a thumbnail or cover when requested. Include editable sources and relevant assets within rights. Mention dimensions, fps, duration, checks and unresolved approvals. Keep render completion, technical QA, human acceptance, uploaded state and public release distinct.
- For YouTube packaging, use a clearly dated Studio benchmark if requested or available. State the criterion, such as lifetime views, and look at the actual hook, cover and opening. Separate measured views/retention/CTR from an optimizer's score. It is legitimate to report a missing benchmark or score.
- Put the buyer's main concern in a short thumbnail headline, with one image that makes it specific. Check the artwork in the target crop. Use product/category terms naturally in title and first description lines. Add useful secondary terms, one action and a small set of relevant tags. Keep price, proof and claims consistent with the film.
- For an authorized upload verify the destination account, master hash, file version and visibility. Set the current audience and disclosure fields based on facts and current official requirements. Apply the approved custom thumbnail and timed captions through the live UI when available. Verify the saved state on the exact video, reopen the thumbnail, verify the captions in the viewer and check available resolution and restrictions. Record link, ID, visibility, source and asset hashes, plus any processing still pending. Resume an existing draft if applicable. Maintain the authorized privacy setting.
- Keep provider or release approvals in the job record. Source access does not by itself authorize generation, spending, uploading or public release. Use existing approvals within scope. Avoid duplicate requests with ambiguous provider status by checking job history first.


Extend an existing composition using its pinned dependencies. The optional starter installs pinned GSAP, HyperFrames and Inter via npm. It provides left-aligned masks, a foreground stage, image slots, camera drift and a still close. Its bundled Inter subset covers Latin glyphs. Use licensed local font files with the actual glyph coverage for other scripts. Replace the basic starter choreography with shot-specific art direction.

From the directory containing the brief, substitute the installed skill path for /path/to/skill:

    cd my-ad
    npm install
    npm run vendor
    npm run lint
    npm run check

The scaffold creates a fresh editable project and copies local logo and shot images. Reference paths relative to the brief. Use approved assets and keep their provenance. After scaffolding, edit the project directly. The scaffold refuses to overwrite a directory. The starter uses one timed root with discrete shot visibility on its single timeline. Mount isolated subcompositions when the project needs independently editable shots.

Use one token source for canvas, color, type, camera, margins, easing and beats. For HTML use CSS properties and frame-indexed JS or a brief. For Remotion, use the project's frame tokens. Derive review samples from actual shot timing. Recompose alternate aspect ratios with their own composition and overlays.


- Seek frame n at n/fps. Use one finite paused GSAP timeline per animated composition, registered on `window.__timelines[id]` where id matches the composition ID. Static compositions declare `data-no-timeline`. Wait for explicit `document.fonts.load()` and measurement before building. Register the finished timeline and call `window.__hfForceTimelineRebind?.()` if available.
- Set intentional, visible frame-zero CSS. Use explicit `fromTo()` endpoints and absolute positions in seconds derived from frames. Avoid overlapping writers on the same property, initial CSS transforms on GSAP-owned elements, frame-zero hide tweens, timers, unseeded randomness, CSS transitions and late fetches. Cold, forward and backward seeks should produce the same image. Test callbacks under the renderer's seek behavior.
- Animate transforms, opacity and masks. Avoid layout animation and animated large blurs. Use SplitText after fonts when splitting helps. For fixed canvas capture prefer fixed line breaks or disable responsive auto-splitting. If responsive splitting is necessary, build in onSplit and retest cold seeks.
- Use explicit clip times and descriptive IDs. Put coordinated content in timed scenes. Mount true subcompositions via `data-composition-src` with their own timeline and duration. Give every timed media element start and duration, and trim with `data-media-start`. Let HyperFrames own playback. Declare video audio explicitly and animate a wrapper around the media.
- In Remotion drive motion from `useCurrentFrame` and block for fonts and media. When using GSAP geometry, explicitly seek the paused timeline on each frame.
- For official logos, use original component masks or same-pivot SVG path matches. For MorphSVG, keep stable coordinates and land on the exact approved mark. For DrawSVG, validate path lengths and remove conflicting dash styles. Match on silhouette, key point or direction when it makes the visual argument clearer.


- Named easing starting points in cubic-bezier control points. Decisive enter (.22,1,.36,1), larger settle (.32,.72,0,1), headline reveal (.19,1,.22,1), exit (.3,0,.8,.15), tactile press (.25,.46,.45,.94,1), match movement (.645,.045,.355,1). Pin plugins to the same GSAP version as core. Choose easing by distance and intent.
- Try tactile interactions at 0.10–0.16 s, standard UI at 0.20–0.32 s, camera moves at 0.35–0.50 s, masked headlines at 0.45–0.65 s. For UI entrances use ~28–48 px travel on a 1080-wide canvas or a full masked cap height. Permit a deliberate whip or overshoot where comedy needs it. Exit in reading order and keep a line stable during reading.
- Portrait design budgets at 1080×1920. Organic x 60–930, y 180–1540 with captions above y 1520. Conservative paid x 120–888 and y 288–1248, with x ≤780 below y 840. The starter's paid rectangle uses x 120–780 throughout. Verify current platform overlays when a target placement is known. For 1920×1080 start at a 5% inset. Protect product details, logos, captions and CTA.
- Use tangible source materials for shots that need them. Cut out approved photos, use actual product footage or build 3D on brand geometry. Keep credible scale, contact, lighting and identity. Track wordmarks to surfaces with proper perspective. In a verification beat make the status change visible and timed to the triggering action.


Catalog blocks are optional. Check the current HyperFrames registry before adding a block. With Opus Motion Library, inspect the motion from its library root using `node cli/mgl.mjs info <motion>`. Export with reviewed brand props. Use `node cli/mgl.mjs export <motion> --as webm-alpha` for overlays and `--as mp4` for opaque plates. Check the local CLI's format, output, frame and prop flags. Test alpha in an actual composite and use an alpha-capable decoder when probing. Save props and check licensing. Consider Curl Flow for a plate, Kinetic Type Slam for a reading beat, Device Mockup for proof, and Achievement Unlock for a payoff when they serve the shot. Trim derived assets to the main frame clock.


1. Run `npx hyperframes doctor` for new toolchains. Run `npx hyperframes lint` and `npx hyperframes check` or the pinned version's `validate`. Resolve structural and relevant visual warnings. Use the installed CLI's help to confirm flags.
2. Use the seconds list printed by the storyboard helper in `npx hyperframes snapshot --at <seconds-list>`. Inspect frame 0, scene boundaries, peak frames, densest UI, protected holds and final CTA at native and phone sizes. For seek-sensitive animation, sample the same frames in both seek orders and on cold start. Check kerning, occlusion, perspective and focus.
