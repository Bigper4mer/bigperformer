# bigperformer$

**94 Codex skills for video production, Hyperframes and editing** · [Download ZIP](https://github.com/Bigper4mer/bigperformer/releases/latest/download/bigperformer.zip) · [Browse all 94](CATALOG.md)

## Copy into Codex to install all 94 globally

```text
Download https://github.com/Bigper4mer/bigperformer/releases/latest/download/bigperformer.zip into a fresh temporary folder. Extract it and inspect install.py and manifest.json. From the extracted bigperformer folder run python3 install.py --check, then python3 install.py to install all 94 skills globally under ~/.agents/skills. Preserve existing folders. Run python3 tools/check_install.py, list conflicts and tell me how to reload Codex. Do not run individual skills or install third-party services.
```

### Only in the current project

```text
Identify my current project root before changing directories. If it is unclear, ask me. Download https://github.com/Bigper4mer/bigperformer/releases/latest/download/bigperformer.zip into a fresh temporary directory, extract it and inspect install.py and manifest.json. From the extracted bigperformer directory run python3 install.py --project "<absolute project root>" --check and then repeat without --check using the same verified path. Install all 94 skills only in that project's .agents/skills. Preserve existing folders. Never fall back to a global install. Run python3 tools/check_install.py --project "<absolute project root>" with that same path and report conflicts.
```

**Already installed an earlier release?** The default installer preserves existing folders, including the old summaries. Follow [Upgrade existing skills](#upgrade-existing-skills) to replace untouched copies with the expanded workflows.

**Service availability** · The [Sora skill](skills/sora/) supports local shot planning and clip inspection. [OpenAI discontinued the Sora API](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation). Image generation and transcription require a compatible SDK, credentials and provider access. Installing skills does not install external applications, purchase credits or enable paid services.

## What you get

Start with a rough cut, a script or a delivery problem. Each [skill folder](skills/) contains a SKILL.md entrypoint. Open its neighboring files for the implementation. The [manifest](manifest.json) records per-folder counts and hashes for all 3,976 packaged files.

| Open a real example | Inside |
| --- | --- |
| [Motion Director](skills/motion-director/) | 1,155 files with [templates](skills/motion-director/templates/), previews and [scripts](skills/motion-director/scripts/) |
| [Creative Director](skills/creative-director/) | 594 files including the [campaign reference library](skills/creative-director/references/legendary-campaigns/) |
| [Video Shotcraft](skills/video-shotcraft/) | 1,210 files with [demos](skills/video-shotcraft/demos/), components and a workbench |
| [Content Analyst](skills/content-analyst/) | [Review method](skills/content-analyst/SKILL.md), [measurement](skills/content-analyst/references/measurement.md) and [research](skills/content-analyst/references/research.md) |
| [Production Supervisor](skills/production-supervisor/) | [Preflight script](skills/production-supervisor/scripts/media_preflight.py), tests, audio, caption and release checks |

## Browse the stack

[Hyperframes](CATALOG.md#hyperframes) · [Editorial](CATALOG.md#editorial) · [Documentary](CATALOG.md#documentary) · [Motion and graphics](CATALOG.md#motion-and-graphics) · [Generation and photography](CATALOG.md#generation-and-photography) · [Delivery and accessibility](CATALOG.md#delivery-and-accessibility) · [Remotion](CATALOG.md#remotion)

<details>
<summary>Hyperframes · 9</summary>

[video](skills/video/SKILL.md) · [hook-builder](skills/hook-builder/SKILL.md) · [motion-director](skills/motion-director/SKILL.md) · [super-video-maker](skills/super-video-maker/SKILL.md) · [image](skills/image/SKILL.md) · [design-taste-frontend](skills/design-taste-frontend/SKILL.md) · [vox-documentaries](skills/vox-documentaries/SKILL.md) · [papier-mache-story-studio](skills/papier-mache-story-studio/SKILL.md) · [hyperframes-checklist](skills/hyperframes-checklist/SKILL.md)

</details>

<details>
<summary>Editorial · 17</summary>

[content-analyst](skills/content-analyst/SKILL.md) · [short-form-editorial-video](skills/short-form-editorial-video/SKILL.md) · [video-editing-nle](skills/video-editing-nle/SKILL.md) · [audio-engineering](skills/audio-engineering/SKILL.md) · [video-production](skills/video-production/SKILL.md) · [production-supervisor](skills/production-supervisor/SKILL.md) · [replace-character](skills/replace-character/SKILL.md) · [creative-media-router](skills/creative-media-router/SKILL.md) · [creative-director](skills/creative-director/SKILL.md) · [director-agent](skills/director-agent/SKILL.md) · [shot-director](skills/shot-director/SKILL.md) · [writing-beats](skills/writing-beats/SKILL.md) · [watch](skills/watch/SKILL.md) · [rea-video](skills/rea-video/SKILL.md) · [transcribe](skills/transcribe/SKILL.md) · [vfx-compositing](skills/vfx-compositing/SKILL.md) · [computer-vision-opencv](skills/computer-vision-opencv/SKILL.md)

</details>

<details>
<summary>Documentary · 14</summary>

[documentary-film](skills/documentary-film/SKILL.md) · [documentary-research](skills/documentary-research/SKILL.md) · [documentary-finishing](skills/documentary-finishing/SKILL.md) · [casefile-cinema](skills/casefile-cinema/SKILL.md) · [vox-director](skills/vox-director/SKILL.md) · [vox-doc-script](skills/vox-doc-script/SKILL.md) · [vox-style-editing](skills/vox-style-editing/SKILL.md) · [image-prompt-writer](skills/image-prompt-writer/SKILL.md) · [motion-graphics-pro](skills/motion-graphics-pro/SKILL.md) · [youtube-downloader](skills/youtube-downloader/SKILL.md) · [b-roll-finder](skills/b-roll-finder/SKILL.md) · [sfx-designer](skills/sfx-designer/SKILL.md) · [newspaper-montage](skills/newspaper-montage/SKILL.md) · [whiteboard-map-drawing](skills/whiteboard-map-drawing/SKILL.md)

</details>

<details>
<summary>Motion and graphics · 22</summary>

[gsap-video](skills/gsap-video/SKILL.md) · [launch-motion](skills/launch-motion/SKILL.md) · [gsap-ad-studio](skills/gsap-ad-studio/SKILL.md) · [gsap-core](skills/gsap-core/SKILL.md) · [gsap-frameworks](skills/gsap-frameworks/SKILL.md) · [gsap-performance](skills/gsap-performance/SKILL.md) · [gsap-plugins](skills/gsap-plugins/SKILL.md) · [gsap-react](skills/gsap-react/SKILL.md) · [gsap-scrolltrigger](skills/gsap-scrolltrigger/SKILL.md) · [gsap-timeline](skills/gsap-timeline/SKILL.md) · [gsap-utils](skills/gsap-utils/SKILL.md) · [motion-graphics](skills/motion-graphics/SKILL.md) · [opus-motion](skills/opus-motion/SKILL.md) · [route-animation](skills/route-animation/SKILL.md) · [lemo-opuscar](skills/lemo-opuscar/SKILL.md) · [pixelfx](skills/pixelfx/SKILL.md) · [template-prompt-to-motion-graphics-saas](skills/template-prompt-to-motion-graphics-saas/SKILL.md) · [threejs-animation](skills/threejs-animation/SKILL.md) · [threejs-creative-engineering](skills/threejs-creative-engineering/SKILL.md) · [3d-modeling-blender](skills/3d-modeling-blender/SKILL.md) · [scenario-blender-expert](skills/scenario-blender-expert/SKILL.md) · [scenario-blender-grease-pencil](skills/scenario-blender-grease-pencil/SKILL.md)

</details>

<details>
<summary>Generation and photography · 9</summary>

[ai-media-generation](skills/ai-media-generation/SKILL.md) · [ai-storyboard-director](skills/ai-storyboard-director/SKILL.md) · [cinematic-commercial-workflow](skills/cinematic-commercial-workflow/SKILL.md) · [imagegen](skills/imagegen/SKILL.md) · [lovart-api](skills/lovart-api/SKILL.md) · [produce-ai-video](skills/produce-ai-video/SKILL.md) · [reference-board-recreator](skills/reference-board-recreator/SKILL.md) · [sora](skills/sora/SKILL.md) · [video-shotcraft](skills/video-shotcraft/SKILL.md)

</details>

<details>
<summary>Delivery and accessibility · 10</summary>

[animated-content](skills/animated-content/SKILL.md) · [audio-descriptions](skills/audio-descriptions/SKILL.md) · [video-accessibility](skills/video-accessibility/SKILL.md) · [video-captions](skills/video-captions/SKILL.md) · [video-optimization](skills/video-optimization/SKILL.md) · [video-thumbnail](skills/video-thumbnail/SKILL.md) · [thumbnail-color-grading](skills/thumbnail-color-grading/SKILL.md) · [thumbnail-design](skills/thumbnail-design/SKILL.md) · [youtube-seo](skills/youtube-seo/SKILL.md) · [yt-package](skills/yt-package/SKILL.md)

</details>

<details>
<summary>Remotion · 13</summary>

[remotion-best-practices](skills/remotion-best-practices/SKILL.md) · [remotion-captions](skills/remotion-captions/SKILL.md) · [remotion-create](skills/remotion-create/SKILL.md) · [remotion-docs](skills/remotion-docs/SKILL.md) · [remotion-interactivity](skills/remotion-interactivity/SKILL.md) · [remotion-license](skills/remotion-license/SKILL.md) · [remotion-maps](skills/remotion-maps/SKILL.md) · [remotion-markup](skills/remotion-markup/SKILL.md) · [remotion-multimedia](skills/remotion-multimedia/SKILL.md) · [remotion-render](skills/remotion-render/SKILL.md) · [remotion-saas](skills/remotion-saas/SKILL.md) · [remotion-studio](skills/remotion-studio/SKILL.md) · [remotion-upgrade](skills/remotion-upgrade/SKILL.md)

</details>

## From a rough cut to a review

```mermaid
flowchart LR
    A[Script or footage] --> B[Content Analyst]
    B --> C[Hook and edit]
    C --> D[Motion and sound]
    D --> E[Mobile review]
    E -->|Repair| C
    E -->|Approved| F[Release]
    F --> G[Compare retention]
    G --> B
```

## Choose a workflow

| Goal | Start here | Finish with |
| --- | --- | --- |
| Rebuild a Short | [Hook builder](skills/hook-builder/SKILL.md) | [Editorial cut](skills/short-form-editorial-video/SKILL.md) and [clearance](skills/hyperframes-checklist/SKILL.md) |
| Build a motion spot | [Motion direction](skills/motion-director/SKILL.md) | [GSAP video](skills/gsap-video/SKILL.md) and [launch motion](skills/launch-motion/SKILL.md) |
| Repair an existing edit | [NLE editing](skills/video-editing-nle/SKILL.md) | [Audio](skills/audio-engineering/SKILL.md) and [delivery QA](skills/production-supervisor/SKILL.md) |
| Make an explainer | [Research](skills/documentary-research/SKILL.md) | [Paper collage](skills/vox-documentaries/SKILL.md) and [captions](skills/video-captions/SKILL.md) |

## Check vertical text clearance

From the repository root, run `python3 tools/clearance.py bounds.json` to try the sample. Replace the sample with your measured union of visible text and checkmarks for each frame in a 1080 × 1920 master. List left, top, right and bottom in pixels, from the first frame through the frame before endExclusive. This conservative test checks coordinates only. Inspect the rendered video on a phone for contrast, reading time and interface changes.

## Try it in Codex

> Use $content-analyst to review the first three seconds muted. Then trace the promise to the payoff with sound. Name the first timestamp where a viewer could lose the thread, the smallest useful edit and the moment to protect. Say what you could inspect.

> Use $motion-director to plan a 12-second launch film from my brief. Show the shot sequence and suitable local templates. Wait for approval before rendering or using paid tools.

For automatic content review, add this rule to your project's AGENTS.md.

> Apply $content-analyst when planning, editing, preparing to upload or reviewing audience-facing video. Review the exact export before upload. Compare performance against a matched baseline once metrics are available. Ask before publishing or spending money.

## Install from a terminal

Use Python 3.9+ and the extracted folder containing install.py. On Windows substitute `py -3` for `python3`. The installer uses the standard library and copies local files. It never installs runtimes or connects to providers.

| Scope | Preview | Install |
| --- | --- | --- |
| Global for this user | `python3 install.py --check` | `python3 install.py` |
| One project | `python3 install.py --project "/path/to/project" --check` | `python3 install.py --project "/path/to/project"` |

The explicit `--global` flag and the original positional project path also work. To install a selection manually, copy whole skill directories into the target .agents/skills folder. Some workflows call neighboring skills.

## Upgrade existing skills

Use the destination that holds your original installation. The first releases used project folders. A local v1 copy can take precedence over a global install.

```sh
python3 install.py --project "/path/to/project" --upgrade --check
python3 install.py --project "/path/to/project" --upgrade
```

For a global upgrade omit `--project "/path/to/project"`. The installer compares every existing folder to known fingerprints from earlier releases. It moves unchanged older versions to a dated or uniquely named backup folder at the selected root before replacing them. Modified folders are preserved. Review conflicts and move any custom version somewhere safe before installing its replacement. The optional demo composer now requires an explicit upload flag and your own S3 bucket. If your copy contains custom settings, preserve them privately and review any differences before using the composer. The independent route-animation skill replaces the old map summary. If you installed v1, archive that obsolete summary separately.

## Verify and troubleshoot

Run `python3 tools/check_install.py` for a global install or `python3 tools/check_install.py --project "/path/to/project"` for a project. This compares every file with the release, including scripts, templates and assets. It lists missing, modified and extra files. Generated caches and your own configuration can also cause differences. Review them before upgrading. The checker does not invoke paid services or test dependencies.


Open a fresh Codex session in the intended folder and ask for `$content-analyst`. Also try `$motion-director` and ask it to list available templates without running them. Check the reported paths if you already have same-named skills. Re-running the installer skips existing folders. A skip confirms a name collision only. For a checksum failure, download a fresh [release](https://github.com/Bigper4mer/bigperformer/releases/latest) and extract into an empty directory. Keep custom edits outside the downloaded archive. To uninstall, move only the folders installed by this release outside the skills directory.

## Scope and credits

This edition packages 92 adapted source workflows, a standalone [vertical checklist](skills/hyperframes-checklist/) and an original [route animation tool](skills/route-animation/). The restricted third-party map engine is excluded. Private footage, identity presets, workstation inventories, private casebooks and selected sample media are excluded. Supply your own cleared references. Some upstream guides describe optional host tools or external libraries. Read each guide and inspect scripts before execution. Skills do not grant account access, permission to publish or a budget.

Install [Hyperframes](https://github.com/heygen-com/hyperframes), [GSAP](https://gsap.com/docs/v3/), [Remotion](https://www.remotion.dev/docs/), [Blender](https://www.blender.org/) or [FFmpeg](https://ffmpeg.org/) only when a workflow calls for them. Some provider workflows require accounts, credentials, paid access or other software. Verify dependencies on your machine.

Serge Shima’s [Visual Skills](https://github.com/smixs/visual-skills) and [Creative Director](https://github.com/smixs/creative-director-skill) are adapted under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes include portable routing, metadata normalization and removal of project-specific material. Retain credits when sharing. Individual tools, sample assets and fonts retain their own licenses and attribution. See the [Lemo terms](skills/creative-media-router/references/upstream/lemomo-ai--lemo-opuscar/LICENSE) for restrictions including noncommercial documentation. Review the applicable license before reusing any component commercially.
