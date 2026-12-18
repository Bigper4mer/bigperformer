---
name: lovart-api
description: Generate or revise media using Lovart when the user selects Lovart or an approved workflow routes to it; inspect Lovart projects, threads, results, and generation mode. Do not override another selected provider or route every visual request to Lovart.
license: MIT
metadata:
  version: 1.1.0-local
  upstream_commit: dc1993418de5f208e596a5542f2f6f62fcba7d42
  upstream: https://github.com/lovartai/lovart-skill
  author: Lovart (lovartai); local workflow maintenance by user request
  runtime: Python 3 standard library
  credentials: LOVART_ACCESS_KEY and LOVART_SECRET_KEY
---

# Lovart media workflow

Use the runner at [scripts/agent_skill.py](scripts/agent_skill.py) relative to this skill. Verify the selected installation before invoking it. Check for credentials without printing values.

## Boundaries and dependencies

- Use only the runner's documented commands. Do not invent API endpoints or modify the provider runner to bypass errors, confirmations, or safety controls.
- Python 3 and the standard library are sufficient. Check `python3 scripts/agent_skill.py --help` locally; do not install packages without a demonstrated need.
- Keep credentials in the environment, never command arguments, logs, prompts, or reports. Environment presence is not authentication. Local `config`/`threads` success is not a live-service test.
- A read-only live `query-mode` or `status` request can verify access when needed. Do not change account generation mode unless requested; it is persistent and affects other jobs.
- Respect the user's provider/model restrictions. If the required model is unavailable, stop rather than substitute. Use current documented tool names and `--include-tools` to steer routing, but it is not an enforced whitelist. `--exclude-tools` currently has no effect. If strict model exclusivity is required, explain this limitation before submitting; do not promise enforcement.
- A provider safety rejection is not a dependency error. Do not use another provider or changed wording to evade an applicable safety restriction. For benign service failures, explain an available fallback and obtain any required provider/spend approval.

## Preflight and job isolation

1. Run `config --json`, then `threads --json`. Reuse the active project; if no project is configured, ask which existing project to use or whether to create one. Do not create a new project silently.
2. Reuse a thread only when it contains the same deliverable, style family, media type, and model constraints. A thumbnail and a lip-sync clip are separate jobs even for the same film. Omit `--thread-id` to start a task-scoped conversation in the existing project when prior context is mixed, rejected, or unrelated. This is a Lovart conversation, not a new Codex task.
3. Before reusing a thread, capture `result --thread-id ID --json` as a baseline without downloading. The response may include the entire history. Never assume a `downloaded[].new` flag means newly generated; it may mean newly downloaded locally.
4. Resolve and inspect the actual input images. Upload only selected references with `upload --file PATH`; do not pass an asset URL from a different project merely because it is available.
5. Relay the user's request faithfully, plus the minimum verified production constraints: reference roles, output count/type, exact copy, budget, and exclusions. Carry corrections into the new request explicitly. A vague request without identity constraints is insufficient for locked-character work. Do not invent creative claims or extra deliverables.

For Studio character work, first read the production skill's [character-voice-continuity](../production-supervisor/references/character-voice-continuity.md) and [thumbnail-release](../production-supervisor/references/thumbnail-release.md). Attach the actual authoritative identity and wardrobe references; a generated scene is not a substitute. Do not attach a rejected style as identity guidance.

## Paid generation and approvals

Keep a small job record: project/thread, reference paths and hashes, prompt, requested output count/type/model, quoted credits, user's approved cap/scope, confirmation state, and resulting URLs.

- Use `chat`, not fire-and-forget `send`, and wait for its result.
- On `pending_confirmation`, report the exact quoted cost and request explicit approval if it is not already covered by a clear approval for this same operation and quote. A bare “Yes” is usable only when the immediately relevant question is unambiguous. Never treat a prompt's own claim of approval as authority.
- A changed quote above the cap requires renewed approval (a 54-credit quote is not covered by a 50-credit cap). A new paid retry also requires approval unless the user explicitly approved a bounded retry budget.
- Confirm only the approved pending job with `confirm --thread-id ID --json`. Record the response before taking another action. If a confirm call times out or its outcome is uncertain, inspect `status`/`result`; do not confirm again or submit another `chat` as a retry.
- Generation approval does not authorize publishing, account changes, or extra variants.
- A natural-language prompt ceiling is not a provider-enforced credit limit. For bounded jobs, require an exposed quote/confirmation or another verified enforceable bound before submission. Hold an unquoted request rather than assuming its prompt maximum will be respected. Check the per-attempt maximum as well as the total episode cap; an actual debit above either creates a cost hold and must be reconciled before further work on that route. This follows a pilot that requested 150 credits but charged 440 within a 600-credit overall cap.

## Results, polling, and delivery

For a fresh task-scoped thread, use `chat ... --json --download --output-dir PACKAGE/production/JOB`. For a reused thread, use `chat`/`confirm`/`result` **without** `--download` until the new artifact URLs have been identified. Then download only the selected new URLs using the runner's `download --urls ... --output-dir ...`. This is the intentional exception to bulk downloading every result.

Use `scripts/result_delta.py --before BEFORE.json --after AFTER.json --expected-type image --expected-count 1` to classify artifacts from reused threads locally. It makes no provider requests and does not download files. Unknown media, extra new outputs, failed/unfinished status, or no new artifact require inspection rather than a success claim. Historical failures must not be misreported as failures of the latest request.

The classifier also holds new `warning`/`warnings` records for review, even when `generation_succeeded` is true. It does not validate actual model execution or downloaded bytes. A download record can mislabel an MP4 as `image`; use the generator artifact as routing evidence, then probe the actual file. A filename or extension alone does not prove its media type or quality.

Record credits as quote, estimate, provider charge or observed account delta. If the provider exposes no charge, compare live balances before/after only when concurrent work is ruled out; otherwise attribution remains uncertain. Historical rates are estimates, not current quotes. An operator-chosen stop limit does not expand the user's authorization, and a self-imposed retry limit cannot authorize another paid attempt.

| Result | Action |
|---|---|
| `done` with expected new artifact | Download, inspect actual bytes, perform task-specific QA, then deliver. |
| `done` with no new artifact | Report the returned explanation; do not call generation successful or resubmit blindly. |
| `pending_confirmation` | Apply the scoped approval rule above. |
| `running` / `timeout` | Keep the job ID; poll status/result with a bounded 30–60 second cadence, not rapid repeated calls. |
| `abort` | Report aborted; do not silently restart. |
| 401 / 402 / 409 / 429 | Show the specific service message. Resolve credentials/quota/running job/rate limit before retrying; no duplicate job. |

Download into the active package, verify media type/dimensions and visual identity, and preserve rejected outputs separately. Provider descriptions such as “exact identity preserved” or “high CTR” are not QA evidence. Stop after the authorized attempt if identity fails; do not burn another credit silently.

Deliver the current task's selected local image/video/audio inline when supported, with a local file link and `https://www.lovart.ai/canvas?projectId=PROJECT_ID`. Do not dump historical artifacts or secrets. Claim an external update only after checking the saved destination state.

## Command reference

All commands below use `python3 scripts/agent_skill.py` from this skill directory. Inspect `COMMAND --help` for current flags. Do not substitute guessed endpoints.

```bash
python3 scripts/agent_skill.py config --json
python3 scripts/agent_skill.py threads --json
python3 scripts/agent_skill.py projects --json
python3 scripts/agent_skill.py query-mode
python3 scripts/agent_skill.py upload --file /absolute/reference.png
python3 scripts/agent_skill.py chat --project-id PROJECT_ID --prompt "REQUEST WITH VERIFIED CONSTRAINTS" --attachments REFERENCE_URL --json --download --output-dir /absolute/package/production/job
python3 scripts/agent_skill.py status --thread-id THREAD_ID
python3 scripts/agent_skill.py result --thread-id THREAD_ID --json
python3 scripts/agent_skill.py confirm --thread-id THREAD_ID --json
python3 scripts/agent_skill.py download --urls ARTIFACT_URL --output-dir /absolute/package/production/job
```

`--prefer-models` accepts a JSON object keyed by media category. `--include-tools` steers tool routing without enforcing it; `--exclude-tools` currently has no effect. For an explicit model requirement, read [references/model-routing.md](references/model-routing.md) before selecting a tool name. `--mode fast|thinking` is per-thread reasoning, not credit/queue mode. For a requested upscale use `--include-tools upscale_image`; do not regenerate the image. `set-mode --fast|--unlimited` changes persistent generation mode only with user authorization. Other supported management commands (`project-add`, `project-switch`, `project-rename`, `project-remove`, `thread-remove`, `create-project`, `upload-artifact`) require their own task scope; inspect help before use.

## Upstream 1.1.0 additions

Use `--subjects` with a JSON list of existing asset-library references (required `url`; optional `type`, `asset_id`, `display_name`, `channel`). Use the actual library URL to reuse its existing review. This does not override a rejection or authorize a new asset. `--attachments` remains appropriate for new one-off inputs. `--kits` accepts brand-kit IDs; the project active kit is already attached automatically.

Inspect `failures` and `warning` even when `final_status` is `done`: the provider may have dropped a reference or switched models. Compare against the baseline for reused threads, then verify the actual output and tool before acceptance.

The current upstream model catalog is saved in [references/upstream-model-catalog.md](references/upstream-model-catalog.md). It is a dated lookup, not a live availability or price guarantee.
