---
name: video-production
description: End-to-end AI-assisted video production workflow with scripting, scene planning, Remotion implementation, iteration, and final rendering. Use when producing promotional, explainer, or social video content.
---

# Video Production

Produce short-form videos with a deterministic Remotion workflow.

## Required sequence

1. Define creative brief
- Goal, audience, format, runtime, CTA.

2. Create treatment + scene plan
- Scene-by-scene beats with timings.

3. Build in Remotion
- Implement reusable scene components.

4. Validate in studio
- Run local preview and iterate.

5. Render final output
- Render only approved composition.

## Efficiency rules

- Start with low-resolution previews.
- Iterate on one scene or one parameter at a time.
- Reuse templates/components before creating new ones.
- Render full-quality output only after approval.

## Default commands

```bash
npm run dev
npx remotion render <CompositionName> out/video.mp4
```

## Quality checks

- Story clarity without audio
- Readable typography and hierarchy
- Natural timing and transitions
- Brand consistency
