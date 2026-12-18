---
name: imagegen
description: 'Use when the user asks to generate or edit images via the OpenAI Image API (for example: generate image, edit/inpaint/mask, background removal or replacement, transparent background, product shots, concept art, covers, or batch variants); run the bundled CLI (`scripts/image_gen.py`) and require `OPENAI_API_KEY` for live calls.'
---

# Image Generation Skill

Use `scripts/image_gen.py` for deterministic image generation/editing with credit-efficient defaults.

## Decision gate

- Input image present or edit/inpaint request -> edit path
- Many prompts/variants -> batch path
- Otherwise -> single generate path

## Credit-first defaults

- Model: `gpt-image-2.6-flare` unless user requests otherwise
- Start with `quality=low` for exploration
- Increase quality only for final render or text-critical outputs
- Keep iterations single-change only
- Use batch only when necessary and cap concurrency

## Workflow

1. Collect prompt, constraints, avoid list, and input images/masks.
2. Run dry-run payload check first when parameters are complex.
3. Execute CLI with controlled output path.
4. Validate output against constraints.
5. Iterate with one targeted change.

## Guardrails

- Require `OPENAI_API_KEY` for live calls.
- Never modify `scripts/image_gen.py` unless user asks.
- Keep temp files under `tmp/imagegen/`; final files under `output/imagegen/`.

## References

- `references/cli.md`
- `references/image-api.md`
- `references/prompting.md`
- `references/sample-prompts.md`
