# Production handoff

## Tool choices

| Work | Studio route |
| --- | --- |
| Research, script, prompts, orchestration | ChatGPT/Codex and accessible primary sources; use authorized Drive documents when supplied |
| New generated stills or motion | Lovart; load `../lovart-api/SKILL.md` and use its canonical runner only for actual provider operations |
| Approved narration and requested SFX | ElevenLabs; verify live voice/model access, rights and quoted/max cost |
| Timeline, sourced text, maps, captions, brand CTA | Existing package's Remotion or Hyperframes runtime; choose one engine |
| Precise 3D motion, if needed | Optional local Blender, through the existing Blender skill; no requirement for ordinary documentary work |

Prefer the existing engine and dependency lockfile. For a new HTML documentary use Hyperframes; choose Remotion for a React/frame-based timeline. Load only the installed specialist guidance required for the selected route. Do not add Google Flow, Google AI Studio TTS, CapCut, Higgsfield, Jev or TypeSafe to reproduce the tutorial. A later explicit user choice can change the stack; this skill itself does not authorize a provider switch.

Reuse evidence documents, licensed archival media, approved visuals and local maps/diagrams before generating. Photorealism and 4K are optional requested deliverable choices, not universal defaults or proof of output dimensions. Approved Studio paper-diorama and character/voice locks outrank tutorial aesthetics. Inspect actual reference images before submission; establish new authority only when needed through the production skill's character/voice reference.

## Prompts and stable mapping

Use scene IDs and role-labeled asset IDs rather than rename instructions such as `Rename the Image 1`. Maintain an explicit per-request attachment order. Never sort downloaded files by incidental filenames to align a film. Check each result against its request ID, scene ID, actual format and decoded media. Keep provider filenames if necessary and record the local mapping.

Still prompt pattern:

```text
SCENE / OUTPUT: scene ID, intended aspect and requested output dimensions
STYLE BLOCK: approved visual family, palette, texture and lighting
REFERENCES: ordered asset IDs; identity / wardrobe / location / prop / style roles
SHOT: subject, composition, factual period/location constraints, camera view
EVIDENCE STATUS: documentary source, explicit illustration or reconstruction
POST GRAPHICS: reserve safe space for exact sourced text/logo/map labels
AVOID: identity drift, unsupported factual details, modern artifacts if historical
```

Motion prompt pattern:

```text
SCENE / INPUT: scene ID and selected approved still or clip
DURATION / INPUT MODE: supported by the verified selected model
SHOT: starting composition, main action, camera path, ending pose
CONTINUITY: locked identity/props, screen direction and next-shot relation
AUDIO: silent picture for separate narration unless approved otherwise
AVOID: unwanted cuts, unstable anatomy, logo/text mutation, fabricated evidence
```

Do not use the source's generic `Visual: Documentary Style` as the entire motion direction. Keep exact narration in the script/audio record; do not assume including it in a Lovart prompt supplies the locked ElevenLabs voice or lip-sync. Video durations must match current model capabilities, not an inherited 4/6/8/10-second menu. Render facts, typography and official brand art in post; AI-drawn numbers and receipts cannot carry evidence.

## Approval and economical execution

For prompt-only work, deliver prompts without provider calls. For production, prepare the shot list, inputs, model/input capability, proposed request count, maximum spend/credits, bounded retries and destination before a missing approval is requested. Reuse existing explicit same-job approval within its scope. `FULL PRODUCTION`, `NEXT` and a request for prompts are not blanket authorization for unquoted paid generation, cloned voices, uploads or Public release.

Run the production skill's bounded preflight once for the selected scope. Local credentials/catalogs do not prove live provider access. Verify actual routing, required reference support and dropped-input warnings; do not infer Flow-agent batch capabilities in Lovart. Start with one candidate per needed scene, or one representative pilot when a new visual treatment is uncertain. Batch only independent requests covered by the approved scope. No automatic variants or full rebuild on a local defect.

Maintain the existing record of input hashes, prompt version, scene/take IDs, approval scope/cap, provider job IDs, actual usage, output hashes and QA. After an ambiguous timeout, inspect job status/results before another submission. Stop at the authorized attempt/cost limit or unavailable capability; prepare an in-stack fallback for review. Never certify new bytes using an old pass.

## Narration, assembly and delivery

Export only approved spoken lines to ElevenLabs in story order. Reuse locked voice IDs and pronunciation decisions; do not silently audition a deep narrator. Keep narration, music and SFX separate. Measure take duration, align scene/caption cues to real audio and check pronunciation of names, dates, amounts and technical terms. Voice-over does not drive a visible character's mouth; dialogue/lip-sync uses the relevant production reference only when requested.

Assemble selected takes and evidence graphics in the chosen engine. Preserve Hyperframes `window.__timelines`; use the package README's exact Remotion render script. Follow affected package validators. Inspect actual rendered frames, cut windows, mobile reading safe zones, reconstruction labels and CTA holds. For a changed final export, use the production skill's contracts/QA reference and verify dimensions, frame rate, duration, audio, full decode and native-rate playback.

Deliver editable timeline/code, selected local master, linked source/claim record and completed QA appropriate to the requested stage. Report human playback acceptance separately. For an authorized upload, use the existing Studio release reference and verify the saved destination, metadata, visibility, captions and playable output. An upload attempt or technical pass does not establish Public release.
