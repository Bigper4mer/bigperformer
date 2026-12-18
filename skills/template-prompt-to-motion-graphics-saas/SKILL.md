---
name: template-prompt-to-motion-graphics-saas
description: Generate, review, or improve Remotion motion graphics from natural-language prompts using the remotion-dev/template-prompt-to-motion-graphics-saas guidance system. Use for Remotion components, prompt-to-video or prompt-to-motion-graphics workflows, animated charts, kinetic typography, chat/message animations, social-media clips, scene transitions, spring physics, sequencing, and Three.js/Remotion scenes.
---

# Remotion Prompt To Motion Graphics

## Overview

Use this skill to turn motion-graphics prompts into polished Remotion code, or to improve existing Remotion animations with the upstream pattern guidance from `remotion-dev/template-prompt-to-motion-graphics-saas`.

The upstream repository did not contain a Codex `SKILL.md`; this local skill wraps its prompt guidance and code examples as references.

## Workflow

1. Clarify the target output only if it is impossible to infer from the request: component-only code, a full Remotion project change, a rendered video, or prompt guidance.
2. Identify the relevant motion categories from the user request.
3. Load only the relevant reference files from `references/guidance/`.
4. For implementation archetypes, inspect matching files in `references/examples/`.
5. Generate or edit Remotion code using the repo's constants-first style: put text, data, colors, timing, and layout constants near the top so the result is easy to revise.
6. When editing a repo, follow existing project structure and run the available typecheck, lint, preview, or render command before handoff.

## Reference Selection

Use `references/skill-registry.ts` for the upstream category list and detection prompt.

Load guidance files as needed:

- `references/guidance/charts.md`: bar charts, pie charts, histograms, metrics, progress, axes, labels, data visualization polish.
- `references/guidance/typography.md`: kinetic text, typewriter effects, animated titles, word carousels, text highlights.
- `references/guidance/messaging.md`: chat bubbles, WhatsApp/iMessage-style conversations, DMs, staggered message entrances.
- `references/guidance/transitions.md`: scene changes, fades, slides, wipes, `TransitionSeries`.
- `references/guidance/sequencing.md`: `Sequence`, `Series`, staggered timing, choreographed entrances.
- `references/guidance/spring-physics.md`: `spring()` motion, bounce, elastic overshoot, chained organic motion.
- `references/guidance/social-media.md`: TikTok, Reels, Shorts, Stories, vertical layouts, safe zones, mobile legibility.
- `references/guidance/3d.md`: Three.js and `@remotion/three` scenes, lighting, camera setup, 3D motion.

Use `references/examples/` for complete code patterns:

- `histogram.ts`, `gold-price-chart.ts`: animated chart references.
- `progress-bar.ts`: percent/loading animation.
- `text-rotation.ts`, `typewriter-highlight.ts`, `word-carousel.ts`: text animation references.
- `falling-spheres.ts`: Three.js/physics reference.
- `animated-shapes.ts`: SVG shape motion.
- `lottie-animation.ts`: Lottie usage.

Use `references/source-readme.md` if the task asks about the upstream app architecture, skill detection flow, setup commands, or deployment assumptions.

## Code Guidelines

- Prefer Remotion primitives (`AbsoluteFill`, `useCurrentFrame`, `useVideoConfig`, `Sequence`, `Series`, `interpolate`, `spring`) and established packages used by the surrounding repo.
- Prefer `spring()` for entrance, scale, position, and organic transitions; use `interpolate()` for linear progress, opacity, or deterministic value mapping.
- Keep layout stable across frames. Avoid animations that change document flow unexpectedly; animate transforms and opacity where possible.
- For charts, include readable labels and animate values with staggered timing.
- For text-heavy scenes, preserve readability with adequate size, contrast, spacing, and safe margins.
- For multi-scene work, prefer explicit sequencing and transition primitives instead of manual frame conditionals.
- For 3D scenes, use `ThreeCanvas`, lighting, and camera setup before adding meshes or animation.

## Output Expectations

When producing code directly, include the component and any required imports, constants, data arrays, and package assumptions. When modifying a project, keep edits scoped to the relevant Remotion files and report the verification command that passed or why it could not be run.
