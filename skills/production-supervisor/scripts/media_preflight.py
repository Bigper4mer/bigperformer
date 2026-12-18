#!/usr/bin/env python3
"""Bounded, local-only Studio media dependency and character-reference preflight."""
import argparse
from decimal import Decimal, InvalidOperation
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys

DEFAULT_STYLE_FAMILY = "project_cast"

REQUIRED_ROLES = {"identity_and_linework", "wardrobe_prop_contact_scale_authority"}


def command(argv, timeout=8):
    try:
        run = subprocess.run(argv, capture_output=True, text=True, timeout=timeout)
        return {"ok": run.returncode == 0, "returncode": run.returncode,
                "summary": (run.stdout or run.stderr).splitlines()[:1]}
    except subprocess.TimeoutExpired:
        return {"ok": False, "summary": ["Timed out; not a pass"]}
    except OSError:
        return {"ok": False, "summary": ["Executable unavailable"]}


def bounded_file(path, kind):
    """Cloud-backed file reads happen in a killable child, not an unbounded read."""
    try:
        run = subprocess.run([sys.executable, str(Path(__file__).resolve()), kind, str(path)],
                             capture_output=True, text=True, timeout=10)
        if run.returncode:
            raise ValueError("File unavailable or invalid")
        return json.loads(run.stdout)
    except subprocess.TimeoutExpired as error:
        raise ValueError("File read timed out; hydrate the file and retry") from error


def probe_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        header = stream.read(24)
        digest.update(header)
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    value = {"sha256": digest.hexdigest(), "bytes": path.stat().st_size}
    if header.startswith(b"\x89PNG\r\n\x1a\n") and len(header) == 24:
        value["dimensions"] = list(struct.unpack(">II", header[16:24]))
    return value


def validate_references(package, lock, probe=probe_file, expected_style_family=DEFAULT_STYLE_FAMILY):
    issues, records = [], []
    if not isinstance(lock, dict):
        return records, ["Character lock must be a JSON object"]
    entries = lock.get("reference_priority", [])
    if not isinstance(entries, list) or not all(isinstance(entry, dict) for entry in entries):
        return records, ["Reference priority must be a list of objects"]
    roles = {entry.get("role") for entry in entries}
    if not REQUIRED_ROLES.issubset(roles):
        issues.append("Missing authoritative identity or wardrobe role")
    if not expected_style_family or lock.get("style_family") != expected_style_family:
        issues.append("Style family differs from the explicitly expected workflow; review the selected lock")
    prohibited = set(lock.get("prohibited_references", []))
    for entry in entries:
        file = entry.get("file", "")
        if not isinstance(file, str) or not file:
            issues.append("Reference file must be a nonempty path string")
            continue
        path = (package / file).resolve()
        if not path.is_relative_to(package.resolve()):
            issues.append("Reference path must resolve inside the package")
            continue
        if path.name in prohibited or Path(entry.get("source_path", "")).name in prohibited:
            issues.append(f"Prohibited style reference: {path.name}")
            continue
        expected = entry.get("sha256", "")
        if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
            issues.append(f"Missing or invalid checksum: {file}")
            continue
        try:
            actual = probe(path)
            records.append({"role": entry.get("role"), "file": file, **actual})
            if actual["sha256"] != expected:
                issues.append(f"Reference checksum mismatch: {file}")
            if actual["bytes"] == 0:
                issues.append(f"Empty reference: {file}")
        except (OSError, ValueError) as error:
            issues.append(f"Cannot read {file}: {error}")
    return records, issues


def quote_within_cap(quoted, approved):
    try:
        values = [Decimal(str(x)) for x in (quoted, approved)]
        return all(x.is_finite() and x >= 0 for x in values) and values[0] <= values[1]
    except (InvalidOperation, ValueError):
        return False


def main():
    if len(sys.argv) == 3 and sys.argv[1] in ("_probe-file", "_json-file"):
        path = Path(sys.argv[2])
        value = probe_file(path) if sys.argv[1] == "_probe-file" else json.loads(path.read_text())
        print(json.dumps(value))
        return 0
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", required=True, type=Path)
    parser.add_argument("--kind", required=True, choices=["thumbnail", "video", "youtube"])
    parser.add_argument("--provider", choices=["none", "lovart"], default="none")
    parser.add_argument("--character-lock", default="character-lock.json",
                        help="Package-relative reference lock, e.g. thumbnail-character-lock.json")
    parser.add_argument("--expected-style-family", default=DEFAULT_STYLE_FAMILY,
                        help="Exact user-approved style family; default preserves the cartoon workflow")
    parser.add_argument("--node", type=Path, help="Optional explicit Node runtime for video work")
    parser.add_argument("--quoted-credits")
    parser.add_argument("--approved-credits")
    args = parser.parse_args()
    package = args.package.resolve()
    blockers, checks = [], {}
    if not package.is_dir():
        blockers.append("Package directory is unavailable")
    checks["python"] = {"path": sys.executable, "version": sys.version.split()[0]}
    if args.kind in ("thumbnail", "video"):
        try:
            lock_path = (package / args.character_lock).resolve()
            if not lock_path.is_relative_to(package):
                raise ValueError("Character lock must resolve inside the package")
            lock = bounded_file(lock_path, "_json-file")
            checks["character_lock"] = str(lock_path)
            checks["references"], issues = validate_references(
                package, lock, lambda path: bounded_file(path, "_probe-file"),
                expected_style_family=args.expected_style_family)
            checks["expected_style_family"] = args.expected_style_family
            blockers.extend(issues)
            checks["visual_reference_review"] = "REQUIRED: file checks cannot verify identity or clean guides"
        except (OSError, ValueError, TypeError, KeyError) as error:
            blockers.append(f"Character lock unavailable or invalid: {error}")
    if args.kind in ("video", "youtube"):
        for name in ("ffmpeg", "ffprobe"):
            executable = shutil.which(name)
            check = command([executable, "-version"]) if executable else {"ok": False}
            checks[name] = {"path": executable, **check}
            if not check["ok"]:
                blockers.append(f"Required runtime unavailable: {name}")
    if args.kind == "video":
        bundled = Path.home() / ".cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node"
        candidates = [str(args.node)] if args.node else [shutil.which("node"), str(bundled)]
        attempted = []
        for executable in dict.fromkeys(x for x in candidates if x):
            check = {"path": executable, **command([executable, "--version"])}
            attempted.append(check)
            if check["ok"]:
                break
        checks["node"] = attempted
        if not any(x["ok"] for x in attempted):
            blockers.append("No working Node runtime; do not reinstall the render stack blindly")
    if args.provider == "lovart":
        runner = Path(__file__).resolve().parents[2] / "lovart-api/scripts/agent_skill.py"
        check = command([sys.executable, str(runner), "--help"])
        checks["lovart_runner"] = {"path": str(runner), **check}
        if not check["ok"]:
            blockers.append("Canonical Lovart runner is unavailable")
        credentials = {key: bool(os.environ.get(key)) for key in ("LOVART_ACCESS_KEY", "LOVART_SECRET_KEY")}
        checks["credential_presence_only"] = credentials
        checks["provider_authentication"] = "NOT TESTED: use authorized read-only provider metadata"
        if not all(credentials.values()):
            blockers.append("Lovart credential environment is incomplete; values are not displayed")
    if args.quoted_credits is not None or args.approved_credits is not None:
        allowed = quote_within_cap(args.quoted_credits, args.approved_credits)
        checks["quote_within_entered_cap"] = allowed
        if not allowed:
            blockers.append("Quote exceeds cap or cost data is invalid; explicit approval required")
    print(json.dumps({"status": "LOCAL_PREFLIGHT_PASS" if not blockers else "BLOCKED",
                      "package": str(package), "kind": args.kind, "checks": checks,
                      "blockers": blockers,
                      "boundary": "No network, generation, render, upload, or approval granted. Human visual QA and actual user authorization remain separate."}, indent=2))
    return int(bool(blockers))


if __name__ == "__main__":
    raise SystemExit(main())
