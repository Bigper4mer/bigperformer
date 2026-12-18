"""Install the portable skills into a Codex project without replacing existing folders."""
from pathlib import Path
from shutil import copytree
import argparse
import sys

def install():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Existing project directory")
    parser.add_argument("--check", action="store_true", help="Display the plan without copying")
    args = parser.parse_args()
    project = args.project.expanduser().resolve()
    if not project.is_dir():
        parser.error("Choose an existing project directory.")
    source = Path(__file__).resolve().parent / "skills"
    skills = sorted(source.glob("*/SKILL.md"))
    if len(skills) != 94 or any(f.is_symlink() for f in source.rglob("*")):
        parser.error("Unexpected bundle contents. Extract the complete release ZIP first.")
    target = project / ".agents" / "skills"
    if target.parent.is_symlink() or target.is_symlink() or source in target.parents:
        parser.error("Choose a project with a direct skills path outside the source skills folder.")
    existing = [f.parent.name for f in skills if (target/f.parent.name).exists() or (target/f.parent.name).is_symlink()]
    print(f"Destination {target}")
    if existing:
        print("Preserving existing folders:", ", ".join(existing))
    count = 0
    for f in skills:
        if f.parent.name in existing:
            continue
        if not args.check:
            copytree(f.parent, target/f.parent.name)
        count += 1
    print("Would install" if args.check else "Installed", count, "skills.")
    if not args.check and count:
        print("Start a fresh Codex session in this project and try $content-analyst.")

if __name__ == "__main__":
    try:
        install()
    except OSError as error:
        sys.exit(f"Installation interrupted. Check the destination before retrying. {error}")
