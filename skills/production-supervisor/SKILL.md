---
name: production-supervisor
description: Produce and repair Studio videos with locked characters, voices and verified delivery. Use for Studio YouTube uploads, launch QA, and post-launch review. Route thumbnail-only work to thumbnail-design.
---

# Studio Video Production

Work from the existing package and approval record. New films get separate packages; revisions get versioned outputs. Preserve approved media and unrelated work.

## Load only the requested stage

| Task | Read when needed |
| --- | --- |
| Thumbnail only | `../thumbnail-design/SKILL.md`; stop loading video guides |
| New film or timeline repair | [production-workflow.md](references/production-workflow.md), relevant section |
| Launch film with modular motion graphics, kinetic type, B-roll, or a portrait adaptation in the three-beat launch style | [Studio Launch Motion](../launch-motion/SKILL.md) |
| Reproduce the deadpan live/cartoon presenter format | [Casefile Cinema](../casefile-cinema/SKILL.md), then only its current-stage reference; reuse the existing episode approvals and authorities |
| Repair a recurring defect, or turn production evidence into a workflow improvement | [repair-playbook.md](references/repair-playbook.md) |
| Missing/changing character or voice authority | [character-voice-continuity.md](references/character-voice-continuity.md) |
| Dialogue, lip-sync or mastering | [audio-dialogue.md](references/audio-dialogue.md) |
| Captions or platform copy | [captions-social.md](references/captions-social.md), relevant section |
| Tracked screen, prop or logo | [compositing-tracking.md](references/compositing-tracking.md) |
| Changed video export or enterprise creative QA | [contracts-qa.md](references/contracts-qa.md) |
| YouTube upload, public launch, post-launch review or existing-video update | [thumbnail-release.md](references/thumbnail-release.md), relevant checklist or minimal-update section |

Reuse instructions already read, approved locks, selected takes and valid QA for unchanged artifacts. Recheck affected inputs after edits, mismatched hashes, reported defects or tool failures. Verify live destination state for each external update. Never use cached evidence to certify a changed file.

## Execute narrowly

- Inspect actual source frames for the requested change. Existing approved locks outrank generic style defaults; do not rediscover references or audition voices without a reason.
- Run `scripts/media_preflight.py` by absolute skill path for the selected scope before generation/rendering. Check only required dependencies; preserve working runtimes and lockfiles. Local checks are not provider authentication or visual acceptance.
- For a routine revision, produce one candidate using the existing brief and revise concrete defects. No automatic strategy audit, variant batch or full-film rebuild.
- Keep one existing job record: inputs/hash, requested delta, approval scope, output/hash, checks and next action. Link evidence; avoid duplicate manifests or repeated logs.
- For existing-footage revisions, lock which speakers retain source audio and which receive replacement voices. A user-selected existing render is the starting asset, not a request to regenerate it; record its provider job/file identity. Read the audio and compositing references only for the affected layer.
- Honor explicit same-job approval within its scope and cost cap. Inspect uncertain paid-call status before retrying. No implied public release or unrelated external actions.
- Keep claims sourced, official logo art intact and selected-take wording authoritative. Mark unsupported consequential claims `AUDIT REQUIRED` during drafting.

Finish with the output, checks actually passed and any remaining limitation. A render, local pass or upload attempt alone is not verified delivery. Human playback and public release remain separate where applicable.
