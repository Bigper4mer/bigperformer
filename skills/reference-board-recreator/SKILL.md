---
name: reference-board-recreator
description: Recreate cinematic reference sheets from a user-supplied subject image using bundled Pose, Character, Object, Location, Creature, or Shot Board examples and prompt templates. Use when the user asks to make a character sheet, pose board, asset board, location board, creature sheet, or storyboard in the visual system represented by this skill's reference assets.
---

# Reference Board Recreator

Generate one polished reference board from the user's source image. Use the bundled board image only as the design reference and the user's image as the source of truth for the depicted person, object, place, creature, or scene.

## Choose the board

Map the request to the narrowest board type:

- **Pose Board** — consistent character poses, actions, expressions, angles, and palette.
- **Character Board** — identity, views, expressions, details, outfit flat-lays, lighting, and palette.
- **Object Board** — product, prop, vehicle, costume piece, or other production asset.
- **Location Board** — environment, interior, exterior, set, architecture, weather, and time-of-day studies.
- **Creature Board** — anatomy, views, life stages, behavior, scale comparison, and palette.
- **Shot Board** — a continuous 12-shot scene breakdown derived from one keyframe.

If “asset board” is ambiguous, infer from the supplied subject: use Object for a prop/product, Character for a person, Location for a setting, Creature for a non-human being, and Shot for a scene keyframe. Ask only when two interpretations would materially change the result.

## Bundled source material

For the selected type, read its complete prompt template and inspect its matching reference image before generating:

| Type | Prompt template | Visual reference |
|---|---|---|
| Pose | `assets/prompt-templates/01-pose-board.txt` | `assets/reference-boards/01-pose-board.jpg` |
| Character | `assets/prompt-templates/02-character-board.txt` | `assets/reference-boards/02-character-board.jpg` |
| Object | `assets/prompt-templates/03-object-board.txt` | `assets/reference-boards/03-object-board.jpg` |
| Location | `assets/prompt-templates/04-location-board.txt` | `assets/reference-boards/04-location-board.jpg` |
| Creature | `assets/prompt-templates/05-creature-board.txt` | `assets/reference-boards/05-creature-board.jpg` |
| Shot | `assets/prompt-templates/06-shot-board.txt` | `assets/reference-boards/06-shot-board.jpg` |

Resolve these paths relative to this skill directory. Do not load all twelve assets when only one board type is requested.

## Required inputs

The user's source image is required. If it is missing, ask the user to attach it; do not invent the subject. Optional user inputs include name, age, dimensions, mood, pose language, era, setting, and other metadata. When optional metadata is absent, use neutral descriptive labels supported by the image and avoid invented biography or factual claims.

## Generation workflow

1. Load the image-generation skill and use the available image-generation/editing tool.
2. Attach both the user's source image and the selected bundled reference-board image. Use local paths when available; otherwise include the smallest number of recent conversation images that covers the user's source.
3. Start with the selected prompt template, adapting only the subject-specific metadata and the user's stated constraints.
4. Add an explicit role statement to the generation prompt:
   - the user's source image controls identity, anatomy, clothing, object design, architecture, materials, and other subject facts;
   - the bundled board controls layout language, hierarchy, dark editorial styling, yellow accents, panel density, and presentation quality;
   - do not copy the example board's depicted person, object, creature, or location into the result.
5. Generate a single high-resolution board. Preserve the selected template's required panels and English labels unless the user asks for another language.
6. Inspect the rendered result visually. Check subject consistency, required panels, legibility, cropping, duplicate limbs or objects, malformed faces, continuity, and whether the board matches the bundled reference system.
7. If a correction is needed, make one targeted revision. Do not silently change the user's subject or requested board type.

## Quality gates

- The same subject remains recognizably consistent in every panel.
- The generated subject comes from the user's image, never from the bundled example.
- Required panel groups from the selected template are visibly present.
- Text hierarchy is readable at normal viewing size; do not claim every tiny generated label is exact when it is not.
- The layout feels like the supplied reference: near-black editorial board, fine grain, thin yellow accent, compact production UI, balanced density, and cinematic realism.
- The result is one finished board, not six separate images, unless the user asks for a collection.

## Collections

When the user requests several board types for the same subject, generate them one at a time so each type uses only its matching template and reference image. Keep the same source image and naming across the collection, inspect each output independently, and return clearly named files.

## Handoff

Show the finished image and identify the board type created. Briefly note which user source image and bundled reference type guided it. Save final deliverables in the current task's designated output directory when local files are produced.
