#!/usr/bin/env python3
"""Read-only classifier for new Lovart artifacts; never calls the provider."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse


def artifacts(payload):
    found = {}
    candidates = list(payload.get("artifacts", []))
    for item in payload.get("items", []):
        candidates.extend(item.get("artifacts", []))
    candidates.extend(payload.get("downloaded", []))
    for item in candidates:
        url = item.get("content") or item.get("url")
        if isinstance(url, str) and url:
            found.setdefault(url, {"type": item.get("type"), "url": url})
    return found


def warning_records(payload):
    records = []
    for key in ("warning", "warnings"):
        value = payload.get(key)
        if value:
            records.extend(value if isinstance(value, list) else [value])
    return {json.dumps(record, sort_keys=True) for record in records}


def classify(before, after, expected_type, expected_count):
    old = artifacts(before)
    new = [value for url, value in artifacts(after).items() if url not in old]
    issues = []
    for key in ("thread_id", "project_id"):
        if before.get(key) and after.get(key) and before[key] != after[key]:
            issues.append(f"{key} differs from baseline")
    status = after.get("final_status") or after.get("status")
    if status != "done":
        issues.append(f"Generation is not done: {status}")
    if expected_count < 1 or len(new) != expected_count:
        issues.append(f"Expected {expected_count} new artifact(s), found {len(new)}")
    for item in new:
        if item["type"] != expected_type:
            issues.append(f"Unexpected new media type: {item['type']}")
        parsed = urlparse(item["url"])
        if parsed.scheme != "https" or not parsed.netloc:
            issues.append("New artifact URL is not an absolute HTTPS URL")
    old_failures = {json.dumps(x, sort_keys=True) for x in before.get("failures", [])}
    new_failures = [x for x in after.get("failures", [])
                    if json.dumps(x, sort_keys=True) not in old_failures]
    if new_failures:
        issues.append("New failure records require inspection")
    new_warnings = warning_records(after) - warning_records(before)
    if new_warnings:
        issues.append("New provider warnings require inspection")
    return {
        "status": "READY_FOR_MEDIA_QA" if not issues else "REVIEW_REQUIRED",
        "thread_id": after.get("thread_id"),
        "new_artifacts": new,
        "historical_artifact_count": len(old),
        "new_failure_count": len(new_failures),
        "new_warning_count": len(new_warnings),
        "issues": issues,
        "note": "URLs are candidates, not proof of identity, quality, rights, or upload approval.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", required=True, type=Path)
    parser.add_argument("--after", required=True, type=Path)
    parser.add_argument("--expected-type", required=True, choices=["image", "video", "audio"])
    parser.add_argument("--expected-count", type=int, default=1)
    args = parser.parse_args()
    try:
        report = classify(json.loads(args.before.read_text()), json.loads(args.after.read_text()),
                          args.expected_type, args.expected_count)
    except (OSError, ValueError, TypeError, AttributeError) as error:
        parser.exit(2, f"Cannot classify result files: {error}\n")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "READY_FOR_MEDIA_QA" else 1


if __name__ == "__main__":
    raise SystemExit(main())
