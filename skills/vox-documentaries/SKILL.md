---
name: vox-documentaries
description: Create or customize narrated editorial explainers with textured paper, photographic cut-outs, highlighted documents, charts and drawn routes. Use for Vox-style or newspaper-collage documentaries, or to inspect this workspace's explainer toolkit.
---

# Editorial documentary explainers

## Start a project

The [local starter](starter/vox.py) creates an editable 20-second style study with five schematic backgrounds. Use your own cleared textures and voice for production. Set SKILL_DIR to the absolute folder containing this guide. From a writable workspace outside the installation run

```sh
python3 "$SKILL_DIR/starter/vox.py" check
python3 "$SKILL_DIR/starter/vox.py" new tide-study --title "How tides move" --seconds 60
python3 "$SKILL_DIR/starter/vox.py" preview tide-study
```

Open tide-study/index.html. Update style.json and rerun preview to refresh the project settings. The seconds argument records the intended film length. It does not time the demo to narration. Keep the synthetic chart out of factual claims.

## Start from the request

- Create a working directory with a brief, sources, narration, a frame-indexed shot list and an assets folder. Record canvas, duration and frame rate. Prototype a five-second segment using a headline, a paper layer and a single map or chart before investing in the full timeline.
- Reuse a supplied topic, length, script, assets and existing approvals. Do not force the source bundle's ten-topic interview when the user has already specified the brief. For an unspecified topic, offer a small useful selection; ask only for missing choices that materially change the film.
- For Studio film production, follow the repository's scoped Studio production skill and current project locks. This kit supplies the visual grammar; it does not replace approved characters, identity, voices or factual evidence.

## Load only the relevant original reference

Paths below are relative to the parent skills directory. Read a selected guide fully before applying it.

| Need | Reference |
|---|---|
| Narration structure | [vox-doc-script](../vox-doc-script/SKILL.md) |
| Paper-collage staging and pacing | [vox-style-editing](../vox-style-editing/SKILL.md) |
| Typography, curves, cameras and charts | [motion-graphics-pro](../motion-graphics-pro/SKILL.md) and its `references/easing.md` |
| Photo/cut-out prompt specifications | [image-prompt-writer](../image-prompt-writer/SKILL.md) |
| Real images and footage | [b-roll-finder](../b-roll-finder/SKILL.md) |
| Document pile, selective focus and annotation | [newspaper-montage](../newspaper-montage/SKILL.md) |
| Geographic maps and routes | [whiteboard-map-drawing](../whiteboard-map-drawing/SKILL.md) |
| Sound placement | [sfx-designer](../sfx-designer/SKILL.md) and `assets/CREDITS.md` |
| Explicit request to import a YouTube source | [youtube-downloader](../youtube-downloader/SKILL.md); verify rights and installed tools first |

## Adapt to the actual runtime

Original names such as `workspace.asset.import`, `context.write`, `whiteboard.define`, `connector.request`, `scene.get` and `document.check` belong to another editor. No such integration was installed. Read/write local project files, use available tools, and implement motion in the selected existing Hyperframes/Remotion package. Do not claim an upstream connector is enabled. Internet map tiles are optional; verified local geography can support offline maps. A schematic process diagram is not a geographic map.

Use a voice, textures and fonts cleared for this project. See the sibling sfx-designer directory for bundled examples and credits.

## Carry through to a film

Use one central question, a concrete hook, an explanation, a turn and a close. Keep the photographic paper aesthetic, strong type and one accent unless the user changes the style. Separate real evidence from generated illustration. Record source URLs, dates, licences and permitted uses in the project's credits; keep synthetic data visibly labeled. The supplied generic Pixabay credit is provenance supplied by the bundle, not a verified per-file rights chain.

Review script and assets under existing approvals. Generate paid assets or narration only within explicit current authorization. Derive final scene and caption timing from actual narration; the 20-second demo timing is illustrative. Verify final encoded dimensions, frame rate, audio, pacing, annotation alignment and safe zones with the chosen renderer. Report rendered, technical QA, human acceptance and publication separately. Installation does not authorize spending or publishing.
