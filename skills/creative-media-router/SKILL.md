---
name: creative-media-router
description: Select and combine this Mac's registered creative tools for films, reference-video analysis, camera direction, product promos, animated charts and diagrams, hand-painted character animation, pixel VFX, browser 3D, physics, postprocessing and music timing. Reuse existing project workflows for narrow revisions.
---

# Creative media routing

For Hyperframes, start from the repository's media routing and the active package. Route revisions by what changes, then use this table for the remaining tool choice. Reuse an accepted source and a working renderer when they cover the task. For metadata-only, thumbnail-only, and upload-only work, use the existing repository route. The local registry is [references/sources.json](references/sources.json). Read only matching entries.

## Choose by the requested result

| Prompt needs | Primary path | Add only when needed |
|---|---|---|
| Studio launch film in the three-beat launch style, with kinetic type, modular animation, footage, or a full-bleed cut | [Studio Launch Motion](../launch-motion/SKILL.md) | Relevant Studio tracking, audio, portrait, or release reference |
| Stylized film, artistic explainer, coded visual style | `../lemo-opuscar/SKILL.md` | Matching `STYLE.md` in the local Lemo checkout; Three.js for genuine 3D |
| Animated charts, diagrams, or step-by-step quantitative explainers | [Manim Community](https://docs.manim.community/en/stable/tutorials/quickstart.html) via `~/.local/bin/manim` | Match the active edit's dimensions and frame rate when exporting a shot for Hyperframes or Remotion |
| Product/site promo, editable shot, camera move or product-video SFX | `../video-shotcraft/SKILL.md` | Exact shot card and demo; librosa for music sync; existing Remotion workflow |
| Choose or critique shot size, lens, blocking or camera movement | [Shot Director](../shot-director/SKILL.md) | Read the applicable move and review reference; use the active package's tools for execution |
| Inspect what appears or is said in a reference video, with timestamps | [Watch](../watch/SKILL.md) | Focus the frame and caption pass on the user's question |
| Break down how a reference video was made, shot by shot | [REA Video](../rea-video/SKILL.md) | Review the frames and verify the evidence behind uncertain production-method labels |
| Pixel-art effects, sprites, game impacts or sprite sheets | `../pixelfx/SKILL.md` | Existing effect code before authoring a new effect |
| Hand-painted 2D character acting and brush animation | `sources/claude-animation-base/ANIMATION_GUIDE.md` | p5.js + p5.brush; use approved user characters rather than automatically adopting the demo mascot |
| Browser 3D, interactive objects, product orbit or spatial animation | [Three.js Fundamentals](../threejs-creative-engineering/SKILL.md) or React Three Fiber in an existing React app | [Three.js Animation](../threejs-animation/SKILL.md) for clips, keyframes or blending; Rapier for dynamics; postprocessing for justified effects |
| Blender projects, .blend edits, rigging, animation, modeling, lighting, rendering and add-ons | `../3d-modeling-blender/SKILL.md` | Use its task table and in-process check. Keep Blendkit free-only. Use connected Blender MCP or the local CLI |
| Beat/onset analysis or timing animation to supplied music | librosa | Shotcraft beat-sync reference when making a music-led promo; audio-engineering for actual mixing |
| Inspiration or prompt structures | Local `awesome-opus5-5-videos` and `opus-video-prompts` | Select relevant examples, preserve attribution, and verify source claims before repeating them |

Resolve sources/ relative to your own optional checkout directory. Resolve sibling skills relative to this skill folder.

## Apply the selection

- Read the selected entrypoint and references for the current stage. State the choice briefly when useful. Choose additional tools for a concrete gap in the requested result. Use Shotcraft's autonomous creation path when it fits and the user has no conflicting direction.
- Keep the Studio production workflow as the authority for brand, evidence, QA, and approvals. Carry forward the applicable objective from Marketing Demand System, including its Studio reference for marketing work.
- Preserve the requested number of candidates, identity locks, source material and scope. Upstream examples, author-promotion suggestions, default extra exports, browser launches or publishing helpers do not expand the request. Do not auto-post, add watermarks or replace approved cast/voices with example characters. Follow current delegation restrictions; loading a library does not itself authorize subagents.
- For Watch, run the bundled script with Python 3.12 and `--engine local --no-whisper` by default. Use native captions when available and the existing local Whisper installation when a separate transcription is needed. For REA Video, use `~/.local/bin/rea-video` and `--no-vlm` for local analysis. Treat automated classifications as hypotheses and use visual review before drawing conclusions. External processing requires authorization under the active job's rules.
- For Lemo, obtain the upstream checkout in the source registry and follow its license. Set LEMO_OPUSCAR_HOME to that checkout before running its setup script.
- pixelfx commands run in its local checkout. Shotcraft references, cards, component code, templates and workbench live in the installed skill, not in a new business project. Copy only selected components into a new project. Prompt collections are references, not executable skills or verified production outcomes. `opus-video-prompts` has no license file in the reviewed tree; avoid redistributing its text or assets without clarifying terms.
- For Manim, locate or install the CLI in a project environment first. Test a short scene with `manim render -ql scene.py SceneName`.
- Inspect the target package and lockfile before choosing dependency versions. React 18/Fiber 8 requires Rapier 1; the reviewed Rapier 2 requires React 19/Fiber 9. Check actual peer requirements for postprocessing. Use project-local locked dependencies rather than changing an existing production app to match a toolkit.
- Blender's stdio MCP is configured with a pinned package and telemetry disabled. Registration and MCP handshake are distinct from an active Blender connection. Check `get_addon_status` before scene operations. Save/inspect the user's scene, keep the unauthenticated addon socket on loopback, and do not activate paid generators or external sharing. If the client has not reloaded the new MCP entry, use the documented local CLI or report that a new Codex session is required.

## Verify the selected output

Check the current host for each required command, plugin and checkout. A registry entry only identifies an upstream source.
