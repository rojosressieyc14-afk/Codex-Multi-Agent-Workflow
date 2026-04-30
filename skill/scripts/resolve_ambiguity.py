#!/usr/bin/env python
from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Resolve one ambiguity entry in workflow/state/ambiguities.md.")
    parser.add_argument("--root", required=True, help="Repository root")
    parser.add_argument("--id", required=True, help="Ambiguity id like A01")
    parser.add_argument("--resolution", required=True, help="Resolved answer or decision")
    args = parser.parse_args()

    path = Path(args.root).resolve() / "workflow" / "state" / "ambiguities.md"
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    target_header = f"### {args.id}"
    in_target = False
    found = False
    status_updated = False
    resolution_updated = False
    insert_at = None

    for idx, line in enumerate(lines):
        if line.startswith("### "):
            if in_target and insert_at is None:
                insert_at = idx
            in_target = line.strip() == target_header
            if in_target:
                found = True
            continue
        if not in_target:
            continue
        if line.startswith("- status: "):
            lines[idx] = "- status: resolved"
            status_updated = True
        elif line.startswith("- resolution: "):
            lines[idx] = f"- resolution: {args.resolution}"
            resolution_updated = True

    if not found:
        raise SystemExit(f"ambiguity {args.id} not found in {path}")
    if in_target and insert_at is None:
        insert_at = len(lines)
    if not status_updated:
        raise SystemExit(f"ambiguity {args.id} missing status field in {path}")
    if not resolution_updated:
        lines.insert(insert_at, f"- resolution: {args.resolution}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"resolved {args.id} in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
