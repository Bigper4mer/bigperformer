# bigperformer$

**94 skills for Hyperframes, video editing and short-form storytelling.**

[Browse the catalog](CATALOG.md) · [Download the stack](https://github.com/Bigper4mer/bigperformer/releases/latest/download/bigperformer.zip) · [Start with Content Analyst](skills/content-analyst/SKILL.md)

## Try one edit

Give your assistant a video you can share and this prompt.

> Use $content-analyst to review the first three seconds muted, then trace the promise through the ending with sound. Give me the first timestamp where a viewer could lose the thread, the smallest useful edit, and the moment to protect. Tell me which parts you could actually inspect.

## Install all 94 skills

Download and extract the ZIP. Open a terminal in the extracted folder containing `install.py`. Replace the example path with your existing project folder. The installer uses Python 3.9 or newer and the standard library. It copies files locally, skips existing skill folders and makes no network requests.

```sh
python3 install.py "/path/to/your/project" --check
python3 install.py "/path/to/your/project"
```

On Windows use `py -3` in place of `python3`. Open the project in a new Codex session and try the example above. If the installer skips a folder, the existing version remains active. Back up and move that folder first if you want to install the bundled version.

## Install selected skills manually

1. Unzip the download. Open the **skills** folder.
2. Copy the skill folders you want into `.agents/skills/` inside your project. Keep each folder intact, including references. Check for an existing folder with the same name before copying.
3. Start a new Codex session in that project. Invoke a skill with `$content-analyst` or its folder name. Other assistants can read the individual SKILL.md files as playbooks.

For automatic review, add the following to the project's AGENTS.md after installing Content Analyst.

> Apply $content-analyst when planning, editing, preparing to upload, or reviewing audience-facing video. Check the exact export before upload and compare the published results with a matched baseline when metrics are available. Ask before publishing or spending money.

## Choose a workflow

| Goal | Start here | Finish with |
| --- | --- | --- |
| Rebuild a Short | [Hook builder](skills/hook-builder/SKILL.md) | [Editorial cut](skills/short-form-editorial-video/SKILL.md) and [clearance](skills/hyperframes-checklist/SKILL.md) |
| Build a motion spot | [Motion direction](skills/motion-director/SKILL.md) | [GSAP video](skills/gsap-video/SKILL.md) and [launch motion](skills/launch-motion/SKILL.md) |
| Repair an existing edit | [NLE editing](skills/video-editing-nle/SKILL.md) | [Audio](skills/audio-engineering/SKILL.md) and [delivery QA](skills/production-supervisor/SKILL.md) |
| Make an explainer | [Research](skills/documentary-research/SKILL.md) | [Paper collage](skills/vox-documentaries/SKILL.md) and [captions](skills/video-captions/SKILL.md) |

## Check vertical text clearance

From the repository root, run `python3 tools/clearance.py bounds.json` to try the sample. Replace the sample with your measured union of visible text and checkmarks for each frame in a 1080 × 1920 master. List left, top, right and bottom in pixels, from the first frame through the frame before endExclusive. This conservative test checks coordinates only. Inspect the rendered video on a phone for contrast, reading time and interface changes.

## Scope and credits

This portable edition combines detailed guides with compact, independently written task instructions. It includes no client footage, credentials, paid integrations, model weights or bundled vendor runtimes. Use your own assets, approvals and accounts. Install [Hyperframes](https://github.com/heygen-com/hyperframes), [GSAP](https://gsap.com/docs/v3/), [Remotion](https://www.remotion.dev/docs/), [Blender](https://www.blender.org/) or [FFmpeg](https://ffmpeg.org/) only as needed.

Image and video prompting materials are adapted from [Serge Shima’s Visual Skills](https://github.com/smixs/visual-skills) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Entry instructions were shortened and project-specific routing removed. Retain credit and identify changes when sharing those materials. Public source links in individual guides credit the relevant creators. Third-party names describe workflows and do not imply endorsement.
