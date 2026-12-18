#!/usr/bin/env python3
"""Inventory local skill metadata; cached plugin files are not enabled-plugin evidence."""

import argparse
import hashlib
import json
import os
import re
import signal
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import yaml


def timed_read(path):
    def expired(signum, frame):
        raise TimeoutError("file read exceeded 3 seconds; possibly unavailable local storage")

    previous = signal.signal(signal.SIGALRM, expired)
    signal.setitimer(signal.ITIMER_REAL, 3)
    try:
        return path.read_bytes()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, previous)


def inventory(roots):
    rows, issues = [], []
    for scope, root in roots:
        visited = set()
        if not root.is_dir():
            continue
        for directory, dirs, files in os.walk(root, followlinks=True):
            current = Path(directory)
            real = current.resolve()
            if real in visited:
                dirs[:] = []
                continue
            visited.add(real)
            for name in dirs + files:
                p = current / name
                if p.is_symlink() and not p.exists():
                    issues.append({"path": str(p), "issue": "broken symlink"})
            dirs[:] = sorted(d for d in dirs if d not in {".git", "node_modules", ".venv", "__pycache__"})
            if "SKILL.md" not in files:
                continue
            p = current / "SKILL.md"
            row = {"scope": scope, "path": str(p), "resolved_path": str(p.resolve())}
            try:
                raw = timed_read(p)
                text = raw.decode("utf-8-sig")
                match = re.match(r"\A---\s*\n(.*?)\n---(?:\n|$)", text, re.S)
                if not match:
                    raise ValueError("missing YAML frontmatter")
                data = yaml.safe_load(match.group(1))
                if not isinstance(data, dict):
                    raise ValueError("frontmatter is not a mapping")
                for field in ("name", "description"):
                    if not isinstance(data.get(field), str) or not data[field].strip():
                        raise ValueError("missing or invalid " + field)
                row.update(name=data["name"], description=data["description"], sha256=hashlib.sha256(raw).hexdigest(), metadata_valid=True)
            except (OSError, ValueError, yaml.YAMLError) as exc:
                row["metadata_valid"] = False
                issues.append({"path": str(p), "issue": str(exc)})
            rows.append(row)
    return rows, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[1] / "references/installed-skills.json")
    args = parser.parse_args()
    home = Path.home()
    rows, issues = inventory([
        ("codex-global", home / ".codex/skills"),
        ("agents-global", home / ".agents/skills"),
        ("project", args.project / ".agents/skills"),
        ("plugin-cache-not-presumed-enabled", home / ".codex/plugins/cache"),
    ])
    counts = dict(Counter(r["scope"] for r in rows))
    summary = {
        "scanned_at": datetime.now(timezone.utc).isoformat(),
        "counts": counts,
        "entries": len(rows),
        "metadata_valid": sum(r["metadata_valid"] for r in rows),
        "issue_count": len(issues),
        "limits": "Metadata and file presence only. No assertion that all dependencies run or cached plugins are enabled.",
    }
    payload = {"summary": summary, "issues": issues, "skills": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({**summary, "output": str(args.output), "issues": issues}, indent=2))


if __name__ == "__main__":
    main()
