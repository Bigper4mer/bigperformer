---
name: replace-character
description: Replace a specified character throughout an existing video with a reference-locked character, preserving the source edit, dialogue, camera style, and captions. Use for video URLs or files, character/performance transfer, and resuming replacement jobs. Includes the approved hyperrealistic Studio presenter preset. Not a new-script or voice-cloning workflow.
---

# Replace Character

Run the replacement through a reviewable local master from one user command. This is an agent-operated workflow: the helper automates preparation and technical verification, not generative VFX or provider authentication.

## Invocation

```text
$replace-character VIDEO_URL with the presenter
$replace-character /path/to/video.mp4 replace TARGET with /path/to/character-lock.json
$replace-character VIDEO_URL replace TARGET with the presenter; budget 500 credits; upload unlisted
$replace-character resume /path/to/package
```

Natural language such as “replace Michael in this video with our presenter” also activates this skill. `TARGET` identifies the source person; the replacement identifies the desired character. Infer a unique target from footage and the request; ask once if multiple plausible people remain. “Any video” means adapt to the input, not a promise that every shot/provider supports identical replacement.

## Defaults

- New package: descriptive kebab-case folder under `.`. Resume a matching existing job instead of duplicating it.
- Replacement: use only the supplied character identity, wardrobe and scene references. Require an explicit lock for generation. See the [reference schema](../production-supervisor/references/character-voice-continuity.md#preflight-contract) for compatible roles and checksums.
- Preserve every original cut, camera move, bystander, dialogue word, original audio offset/tail, subtitle style/timing, aspect ratio, resolution and native presentation timestamp. Match visible lens/lighting traits; do not invent focal lengths. A CFR review preview is not the timing authority.
- No new voice, music, branding, outro, thumbnail or upload unless requested. For established remix packaging, supply approved artwork and use the [thumbnail skill](../thumbnail-design/SKILL.md).
- One selected take per segment; no speculative variants. Keep same-shot handles outside the final edit. No automatic paid retry unless a bounded retry budget is explicitly authorized.
- Finish the authorized batch without asking “next?” after each good clip. Technical/visual review can be agent-led; final human playback acceptance stays labeled pending.

## Execute

Read [workflow.md](references/workflow.md) for a new replacement. For resume, read the existing job record, selected takes, latest QA and unresolved notes first; load only the affected stage. project continuity notes provides evidence and cautions, not universal settings or new-job authorization.

For a rejected mouth overlay, body/background deformation, audio timing complaint or an approved original-art cutaway, use the production skill's [repair playbook](../production-supervisor/references/repair-playbook.md). Keep the latest accepted master as the revision baseline so later fixes retain earlier approved repairs.

1. **Prepare and inspect.** Use `scripts/workflow.py prepare` for a new package. Review candidate cuts and classify all target appearances, including rear views, blur, pans, partial limbs and foreground occlusion. Scene scores are not final cuts. Maintain one shot map and job record.
2. **Lock and preflight.** Copy verified identity/wardrobe authorities into the package, inspect them, and distinguish these roles from the new scene anchor. Resolve missing/cloud-only assets before spending. Reuse accepted style; do not silently humanize a cartoon or blend source-actor likeness into a new character. Use the Studio production skill's bounded preflight for the selected path.
3. **Authorize once, then continue within scope.** Existing approval covers only the same job. New sources do not inherit historical credit approval. Prepare the shot list and quote first; ask once only if scope/cap is missing. The user can include a budget and Unlisted upload in the command. A budget alone does not permit unpriced immediate charging unless the user explicitly accepts that uncertainty. Never invent cost or exceed the approved cap. Check provider status before retrying an uncertain request.
4. **Generate and composite.** Prefer source-video character replacement plus local matte/holdouts. Motion/performance transfer is a tool or repair, not a substitute for preserving the plate. Generate a diagnostic segment first; if it passes the approved identity/current shot requirements, continue the authorized batch. Follow workflow rules for overlaps and multiple people. Inspect actual results, not provider claims.
5. **Conform and finish.** Map selected output frames to their original source intervals. Restore unchanged people/props from the plate where possible. Restore captions deterministically after picture acceptance. Keep original audio/timing; change branding only when expressly requested.
6. **Verify and deliver.** Run `workflow.py verify` on the source-length master plus visual, seam, caption and optical QA. Provide an actual player and versioned MP4. Upload only when requested; verify saved video/channel, visibility and processing. Technical pass, human acceptance and publication are separate states.

## Helpers

```bash
python3 ../replace-character/scripts/workflow.py prepare \
  --source 'VIDEO_URL_OR_LOCAL_FILE' --package '/absolute/new-package' \
  --target 'TARGET' --replacement 'presenter'
python3 ../replace-character/scripts/workflow.py status --package '/absolute/package'
python3 ../replace-character/scripts/workflow.py validate-plan --package '/absolute/package'
python3 ../replace-character/scripts/workflow.py verify \
  --package '/absolute/package' --master '/absolute/package/final/master-v001.mp4'
```

`prepare` saves pristine media/hash/native timing, copies a supplied `--character-lock` when present, detects **candidate** cuts, and creates an unreviewed shot map/resumable record. If the target must first be identified from footage, omit `--target`; it stays unresolved until visual identification is recorded. It never submits generation, authorizes cost, uploads, overwrites an existing job, or passes visual review. `validate-plan` detects gaps, overlaps, unreviewed shots and omitted visible-target replacements. `verify` checks source hash, native frame timing/count, dimensions/color, copied audio packet payload/timing and full decode; it cannot establish identity, lip-sync or untouched bystander pixels. Run `--help` for options.

## Stop conditions

Continue independent authorized work. Pause dependent work for ambiguous target/identity, inaccessible required references, missing/higher spend approval, unresolved paid status, or material visual failure outside the repair budget. Report safety rejections; do not evade them by switching tools/wording. Offer a permitted alternative only within its actual scope. Save the exact next action in the job record. A queue entry, still, partial render, upload attempt or unchecked file is not completion.
