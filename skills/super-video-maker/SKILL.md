---
name: super-video-maker
description: Recipe and tool library for new AI-video productions and recipe-specific repairs using avatars, generated clips, Remotion or FFmpeg. Not a default dependency for routine Studio thumbnails or metadata.
---

# Super Video Maker

Use this recipe/tool library when a task needs its specific production machinery. Studio work starts with `$production-supervisor`; do not load this library for routine thumbnails, metadata or saved-upload verification.

For a new end-to-end recipe, read [PRODUCTION_GUIDE.md](PRODUCTION_GUIDE.md), select one recipe and load only its relevant playbooks. For a repair in an existing package, inspect its current recipe/job record and the specific tool documentation; preserve the approved script, media, timing and provider unless the requested change requires otherwise.

Route narrowly:

- FFmpeg repair/export: `FFMPEG_PLAYBOOK.md`, relevant operation.
- Remotion composition: `REMOTION_VIDEO_GUIDE.md`.
- New script/copy: `VIDEO_COPY_PLAYBOOK.md`; spoken delivery issues also use `SPOKEN_VO_HUMANIZER.md`.
- Provider selection or changed capability: `REFERENCE.md`, then live supported metadata if needed.
- Recipe selection: `recipes/README.md`; use existing skill-local tools rather than new implementations.

Require only credentials and runtimes for the selected provider. Never print secrets or make paid calls without scoped approval. Reuse existing successful outputs; check status before retrying uncertain requests. Run affected QA and verify the final artifact. Do not reset an existing job to intake or create a second record for the same work.

The detailed guide is retained unchanged for complete recipe-specific controls. No mandatory dependency on all listed providers is implied.
