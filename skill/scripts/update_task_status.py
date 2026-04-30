#!/usr/bin/env python
from __future__ import annotations

import argparse
from pathlib import Path


ALLOWED = {"pending", "in_progress", "done", "blocked"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Update one task status in workflow/state/plan.md.")
    parser.add_argument("--root", required=True, help="Repository root")
    parser.add_argument("--task-id", required=True, help="Task id like T01")
    parser.add_argument("--status", required=True, choices=sorted(ALLOWED), help="New task status")
    args = parser.parse_args()

    path = Path(args.root).resolve() / "workflow" / "state" / "plan.md"
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()

    in_target = False
    replaced = False
    target_header = f"## Task {args.task_id}"
    for idx, line in enumerate(lines):
        if line.startswith("## Task "):
            in_target = line.strip() == target_header
            continue
        if in_target and line.startswith("- status: "):
            lines[idx] = f"- status: {args.status}"
            replaced = True
            break

    if not replaced:
        raise SystemExit(f"task {args.task_id} not found in {path}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"updated {args.task_id} -> {args.status} in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
