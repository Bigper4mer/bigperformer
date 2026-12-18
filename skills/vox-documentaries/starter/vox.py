#!/usr/bin/env python3
"""Inspect the portable style study, refresh its preview, or start an isolated explainer."""
import argparse
import json
import math
from pathlib import Path
import re
import shutil
import sys

KIT = Path(__file__).resolve().parent
WORKSPACE = Path.cwd()


def read_style(path):
    style = json.loads(path.read_text())
    for key in ("accentColor", "paperColor", "inkColor", "alertColor"):
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", style[key]):
            raise ValueError(f"{key} must be a six-digit hex color")
    for key in ("cameraPushPercent", "paperOutlinePx", "cutoutTiltDegrees",
                "visualChangeSeconds", "sfxPerMinute"):
        value = style[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
            raise ValueError(f"{key} must be a finite nonnegative number")
    if not isinstance(style["steppedMotion"], bool):
        raise ValueError("steppedMotion must be true or false")
    for key in ("title", "language", "titleFont", "supportFont"):
        if not isinstance(style[key], str) or not style[key].strip():
            raise ValueError(f"{key} must be nonempty text")
    return style


def write_preview_style(folder, style, asset_base):
    config = {**style, "assetBase": asset_base}
    (folder / "style.js").write_text("window.VOX_STYLE = " + json.dumps(config, indent=2) + ";\n")


def check_source():
    read_style(KIT / "style.json")
    for name in ("paper_ground", "black_paper_ground", "yellow_paper_ground",
                 "grid_paper_ground", "newspaper_page_blur"):
        if not (KIT / "assets" / (name + ".svg")).is_file():
            raise ValueError("Missing background " + name)
    print("Verified background files and style settings.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("inspect", help="check backgrounds and print the preview path")
    commands.add_parser("check", help="check background files and local style")
    preview = commands.add_parser("preview", help="refresh preview settings from style.json")
    preview.add_argument("project", nargs="?", type=Path, help="optional project folder")
    new = commands.add_parser("new", help="create an isolated explainer starter in this workspace")
    new.add_argument("slug", help="lowercase project-folder name")
    new.add_argument("--title", required=True)
    new.add_argument("--seconds", type=int, default=60, help="intended final duration; not demo duration")
    new.add_argument("--style", type=Path, default=KIT / "style.json")
    args = parser.parse_args()
    if args.command in ("inspect", "check"):
        check_source()
        if args.command == "inspect":
            print(KIT / "preview/index.html")
    elif args.command == "preview":
        if args.project is None:
            read_style(KIT / "style.json")
            print(KIT / "preview/index.html")
        else:
            folder = args.project.resolve()
            if not (folder / "project.json").is_file() or not (folder / "preview.js").is_file():
                raise ValueError("Not an explainer starter project")
            write_preview_style(folder, read_style(folder / "style.json"), "assets/")
            print(folder / "index.html")
    elif args.command == "new":
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
            parser.error("slug must contain lowercase letters, digits and single hyphens")
        if not args.title.strip() or not 5 <= args.seconds <= 7200:
            parser.error("provide a nonempty title and duration from 5 to 7200 seconds")
        style = read_style(args.style)
        style["title"] = args.title
        dest = WORKSPACE / args.slug
        # mkdir fails before any writes when a project already exists.
        dest.mkdir(exist_ok=False)
        for name in ("assets", "renders", "qa"):
            (dest / name).mkdir()
        for name in ("index.html", "preview.js"):
            shutil.copy2(KIT / "preview" / name, dest / name)
        for source in (KIT / "assets").glob("*.svg"):
            shutil.copy2(source, dest / "assets" / source.name)
        (dest / "style.json").write_text(json.dumps(style, indent=2) + "\n")
        write_preview_style(dest, style, "assets/")
        metadata = {"title": args.title, "intendedDurationSeconds": args.seconds,
                    "width": 1920, "height": 1080, "fps": 30,
                    "status": "brief-and-style-study", "scriptApproved": False,
                    "narrationAsset": None, "demoDurationSeconds": 20,
                    "toolkit": "vox-documentaries"}
        (dest / "project.json").write_text(json.dumps(metadata, indent=2) + "\n")
        (dest / "PROJECT_CONTEXT.md").write_text(
            f"# {args.title}\n\nIntended final duration: {args.seconds}s. Initial format: 1920x1080, 30fps.\n\n"
            "This package contains an editable 20-second style study, not an approved script or finished film. "
            "Use $vox-documentaries and any applicable project instructions. Set audience, central question, sources, "
            "aspect ratio, approved script, voice and asset rights before production. "
            "Keep the demo's synthetic chart and schematic out of factual claims.\n\n"
            "Edit style.json as the record of settings; regenerate style.js with "
            f"python3 \"{KIT}/vox.py\" preview {args.slug} from the workspace root. "
            "Adapt preview.js for the actual visuals, then use the selected production renderer "
            "and actual narration timings. Preview controls change only the current browser view.\n")
        (dest / "credits.md").write_text(
            "# Source credits\n\nEditable demonstration backgrounds are provided for layout studies. "
            "Record rights and source URLs for production assets here.\n")
        print(f"Created {dest}\nOpen index.html for the style study; fill PROJECT_CONTEXT.md before production.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)
