---
name: sora
description: Use when the user asks to generate, remix, poll, list, download, or delete Sora videos via OpenAI’s video API using the bundled CLI (`scripts/sora.py`), including requests like “generate AI video,” “Sora,” “video remix,” “download video/thumbnail/spritesheet,” and batch video generation; requires `OPENAI_API_KEY` and Sora API access.
---

# Sora Video Skill

Use `scripts/sora.py` for deterministic video generation/remix workflows.

## Decision gate

- Video id + change request -> remix
- Video id + status/assets request -> poll/download
- Multiple prompts -> batch
- Otherwise -> create

## Credit-first defaults

- Model default: `sora-2`
- Start with 4s and standard size
- Use `sora-2-pro` only when higher fidelity is required
- Iterate with single-change prompts
- Keep batch concurrency bounded

## Workflow

1. Collect prompt, model, size, seconds, and optional reference image.
2. Validate guardrails and API access before creating jobs.
3. Run create/remix.
4. Poll until terminal state.
5. Download required variant(s) and clean temp files.

## Guardrails

- Require `OPENAI_API_KEY`.
- Respect API content restrictions.
- Do not modify `scripts/sora.py` unless user asks.

## References

- `references/cli.md`
- `references/video-api.md`
- `references/prompting.md`
- `references/troubleshooting.md`
