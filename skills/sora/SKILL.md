---
name: sora
description: Prepare an offline video shot plan, migrate old Sora prompts or inspect an exported Sora clip locally. Explain the discontinued API when asked for live generation, remix, polling or downloads.
---

# Sora archive and shot planning

[OpenAI discontinued the Sora API](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) on September 24, 2026. Do not request a key, submit jobs or promise a new Sora video. For a generation request explain the limitation and return a provider-neutral shot plan. Do not switch providers, transfer references or spend credits without authorization.

## Turn a brief into a reusable shot

Read [prompting](references/prompting.md) for camera vocabulary and [cinematic shots](references/cinematic-shots.md) for coverage. Identify the subject, initial position, one visible action, framing, lens, camera direction, lighting, final frame and duration. Keep approved identity, geometry and audio decisions explicit. Distinguish intended output from a measured export.

Run from this folder to save a local plan in a new file. Substitute project-specific values.

```sh
python3 scripts/sora.py plan --subject "Paper ferry" --action "Cross from left to right" --camera "Locked overhead" --end "Stop beside the east pier" --seconds 6 --out shot.json
```

Use [shot direction](../shot-director/SKILL.md) when multiple shots require continuity. Keep one source of truth for screen direction and do not invent missing footage.

## Inspect an existing export

Use `python3 scripts/sora.py inspect /path/to/export.mp4` with FFprobe installed. Compare the measured dimensions, frame rate, duration, audio streams and digest with the expected file. For visual evaluation, inspect the first, middle and last frame plus contact points and edits. Record changes in geometry, texture, gesture and sound separately. Metadata cannot prove identity, rights, authorship or visual quality.

The archived API command forms allow local dry runs for prompt recovery only. Old service examples in reference material are historical. Do not use them as instructions for live access.
