"""Install verified skill directories for this user or one project without merging folders."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "skills"


def inventory(folder):
    result = {}
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError(f"Expected a direct directory at {folder}")
    for item in sorted(folder.rglob("*")):
        if item.is_symlink():
            raise ValueError(f"Symlink in {folder}")
        if item.is_file():
            result[item.relative_to(folder).as_posix()] = hashlib.sha256(item.read_bytes()).hexdigest()
        elif not item.is_dir():
            raise ValueError(f"Unsupported file in {folder}")
    return result


def fingerprint(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def check_source():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    skills = manifest["skills"]
    if len(skills) != 94 or set(skills) != {p.name for p in SOURCE.iterdir()} or SOURCE.is_symlink():
        raise ValueError("Unexpected skill inventory. Extract the complete archive.")
    for name, expected in skills.items():
        folder = SOURCE / name
        actual = inventory(folder)
        if fingerprint(actual) != expected["sha256"] or len(actual) != expected["files"]:
            raise ValueError(f"Missing or changed files in {name}. Extract a clean release.")
        head = (folder / "SKILL.md").read_text(encoding="utf-8").split("---", 2)
        if len(head) != 3 or f"name: {name}" not in head[1].splitlines() or "description:" not in head[1] or not head[2].strip():
            raise ValueError(f"Incorrect entrypoint for {name}")
    return manifest


def install():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", help="Existing project directory")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--global", dest="user", action="store_true", help="Install for this user (default)")
    mode.add_argument("--project", help="Install only for the specified project")
    parser.add_argument("--check", action="store_true", help="Preview the operation without writing")
    parser.add_argument("--upgrade", action="store_true", help="Back up and replace only intact v1 folders")
    args = parser.parse_args()
    if args.path is not None and (args.project is not None or args.user):
        parser.error("Choose one destination.")
    path = args.project if args.project is not None else args.path
    if path is not None and not path.strip():
        parser.error("Choose a nonempty project path.")
    base = Path.home() if path is None else Path(path).expanduser()
    if not base.is_dir() or base.is_symlink():
        parser.error("Choose an existing direct directory.")
    base = base.resolve()
    if path is not None and base == Path.home().resolve():
        parser.error("Choose a project other than your home directory, or use --global.")
    target = base / ".agents" / "skills"
    if SOURCE in target.parents or target in SOURCE.parents or target == SOURCE:
        parser.error("Keep the source and destination separate.")
    for part in (target.parent, target):
        if part.is_symlink() or (part.exists() and not part.is_dir()):
            parser.error(f"Expected a direct directory at {part}")
    manifest = check_source()
    print("Destination", target)
    pending, preserve, upgrades = [], [], []
    for name in manifest["skills"]:
        dest = target / name
        if not os.path.lexists(dest):
            pending.append(name)
        elif args.upgrade and not dest.is_symlink() and dest.is_dir() and name in manifest["legacy"]:
            try:
                original = fingerprint(inventory(dest)) == manifest["legacy"][name]
            except (ValueError, OSError):
                original = False
            if original and manifest["legacy"][name] != manifest["skills"][name]["sha256"]:
                upgrades.append(name)
            else:
                preserve.append(name)
        else:
            preserve.append(name)
    if preserve:
        print("Preserving:", ", ".join(preserve))
    if upgrades:
        print("Back up and upgrade:", ", ".join(upgrades))
    if args.check:
        print(f"Would install {len(pending)}, upgrade {len(upgrades)}, skip {len(preserve)}.")
        return
    if upgrades:
        backup = Path(tempfile.mkdtemp(prefix="bigperformer-backup-", dir=base))
        print("Previous versions:", backup)
    installed, failed = [], []
    for name in pending + upgrades:
        dest = target / name
        try:
            target.mkdir(exist_ok=True, parents=True)
            with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
                staged = Path(tmp) / name
                shutil.copytree(SOURCE / name, staged)
                if fingerprint(inventory(staged)) != manifest["skills"][name]["sha256"]:
                    raise ValueError("Copy verification failed")
                if name in upgrades:
                    if fingerprint(inventory(dest)) != manifest["legacy"][name]:
                        raise ValueError("Existing folder changed since preview")
                    dest.rename(backup / name)
                try:
                    if os.path.lexists(dest):
                        raise ValueError("Destination already exists")
                    staged.rename(dest)
                except (ValueError, OSError):
                    if name in upgrades and not os.path.lexists(dest):
                        (backup / name).rename(dest)
                    raise
            installed.append(name)
        except (ValueError, OSError) as error:
            failed.append(name)
            print("Failed", name, error, file=sys.stderr)
    print(f"Installed or upgraded {len(installed)}, skipped {len(preserve)}, failed {len(failed)}.")
    if failed:
        sys.exit(1)
    if installed:
        print("Open a fresh Codex session and try $content-analyst.")


if __name__ == "__main__":
    try:
        install()
    except (OSError, KeyError, ValueError) as error:
        sys.exit(f"Installation stopped. {error}")
