---
name: cinematic-commercial-workflow
description: Plan and produce cinematic commercials with ChatGPT/Codex, Lovart, ElevenLabs, Blender, and Remotion or Hyperframes. Use for reference-led commercial production or precise 3D motion planning; thumbnail-only and bounded media repairs use their existing specialist skills.
---

# Cinematic Commercial Workflow

Turn a creative brief into an editable commercial package and verified media. Use only the user's selected production stack: ChatGPT/Codex, Lovart, ElevenLabs, Blender, Remotion and Hyperframes. Do not introduce Higgsfield, Claude, Premiere, or their plugins as dependencies.

## Route the work

| Stage | Tool and guidance |
| --- | --- |
| Concept, script, shot prompts, code | ChatGPT/Codex; adapt the brief rather than imitate the tutorial's brand or cast |
| Reference sheets, still anchors, cinematic clips | Lovart; read `../lovart-api/SKILL.md` before provider operations and use its canonical runner |
| Exact object/camera motion, 3D assets | Blender; read [blender-motion.md](references/blender-motion.md) and `../3d-modeling-blender/SKILL.md` |
| Approved speech and sound effects | ElevenLabs; verify available account/model/voice capabilities and cost before requests |
| New assembled commercial | Remotion by default; load the installed Remotion skill for the requested coding/render stage |
| HTML composition or existing Hyperframes package | Hyperframes; use the package's commands and preserve `window.__timelines` registration |

Choose one timeline engine for the job. Do not build both versions unless requested. Read [tutorial-adaptation.md](references/tutorial-adaptation.md) only when explaining the source technique or planning motion transfer, transformations, or match cuts.

For a new brief, reference sheet or shot prompt, read [production-prompts.md](references/production-prompts.md). It provides short patterns for ChatGPT/Codex to customize, plus a decision table for revisions. Do not load it for an unchanged export or metadata-only task.

For Studio media, read `../production-supervisor/SKILL.md`, then only the relevant stage references. Reuse approved brand art, character and voice locks. Do not invent company claims, clients or results; mark unsupported consequential claims `AUDIT REQUIRED` in drafts. Thumbnail-only work routes directly to `thumbnail-design`.

## Production flow

1. Resolve the audience, message, CTA, duration, aspect ratio, frame rate and authorized budget from the request and current package. Ask only for missing decisions that materially change production. A spec commercial must not imply a real client relationship.
2. Inspect actual reference images and source media. Reuse approved assets before generating character, product and location sheets. Create only the views the planned shots need. Label each reference's role: identity, wardrobe, product geometry, location, look or motion. Keep stable asset IDs and map them to the actual attachment order in each request; do not let a style image override identity. Obtain identity/look acceptance before generating dependent clips.
3. Write a shot plan and prompts: purpose, duration, reference roles, subject/action, camera/lens, lighting/look, start/end continuity, audio mode and avoidances. Describe the start, main action and end pose explicitly. Choose whether the shot is continuous or contains an intentional edit; split conflicting actions into separate shots. Keep exact logos, URLs and typography in deterministic post graphics. Optical styling is optional and should fit the brief.
4. Review a local storyboard or animatic before paid previews when the sequence itself is uncertain. Then produce one inexpensive preview per requested shot within authorized scope. Verify whether draft quality actually exists for the selected Lovart model; do not assume low-resolution output costs less. Classify defects before revising: ambiguous instruction, lost identity, wrong trajectory, or an isolated unusable moment. Preserve working prompt sections and select usable segments rather than automatically batch variants.
5. Use Blender before submission when precise trajectories or timing are central, or after a failed shot demonstrates the need. Render simple motion blocking rather than detailed geometry unless appearance itself matters. Verify Lovart's selected input mode accepts that kind of reference before proposing transfer.
6. Promote selected shots to the agreed delivery quality only when needed and authorized. A new final-quality generation is a new take: recheck motion and identity instead of inheriting preview approval. Preserve earlier takes. Add ElevenLabs audio after wording and voice selection; default to voice-over unless visible speech is requested. Keep dialogue, SFX and music separate, with picture-frame cue points. Reuse authorized music or verify the available ElevenLabs music capability and rights when requested. Treat audible duration and actual lip motion as separate evidence. Do not claim that adding TTS creates lip-sync.
7. Assemble selected takes, audio, captions, brand graphics and CTA in the chosen timeline. Reuse the package's runtime and lockfile. Inspect cut boundaries, continuity, identity, readable safe zones and the final CTA at native frame rate.
8. Validate the actual final export: dimensions, frame rate, duration, audio, full decode and playback. Deliver editable sources plus the selected local master and checks passed. Technical QA, human full-playback acceptance, saved-platform verification and public release remain distinct.

## Spend and failure handling

- Verify current provider access, required capabilities and quoted/max cost before paid requests. A local catalog or nonempty credential variable is not live proof. Keep keys out of commands, prompts and logs.
- Use one existing job record for input paths/hashes, prompts, shot/take IDs, provider request IDs, approved scope/cap, quoted and observed usage, outputs/hashes and QA. Link evidence rather than duplicate manifests. Do not convert credits to dollars without a verified rate.
- Reuse explicit approval within its scope. Extra attempts need approval unless covered by a bounded retry budget. After an uncertain response, inspect the existing job status/results before retrying; stop when the authorized attempt/budget is exhausted or the required capability is unavailable.
- Lovart routing flags are preferences, not an enforced whitelist. Verify the actual returned tool/model and dropped-reference warnings. Never claim exact motion or object replacement from a provider description alone.
- If reference transfer is unavailable, propose the local Blender render or a controlled editorial match cut within the selected stack. Disclose the creative change and obtain any required approval before changing the agreed shot or spend.
- Skill installation and workflow testing do not authorize paid generation, uploads, account changes or publishing. Publishing requires the requested destination and applicable explicit authorization.
