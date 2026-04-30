#!/usr/bin/env python
from __future__ import annotations

import argparse
import re
from pathlib import Path


def next_id(text: str) -> str:
    nums = [int(m.group(1)) for m in re.finditer(r"### A(\d+)", text)]
    return f"A{(max(nums) + 1) if nums else 1:02d}"


def ensure_file(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("# Ambiguities\n\n## Open\n\nNo open ambiguities yet.\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Append an ambiguity entry.")
    parser.add_argument("--root", required=True, help="Repository root")
    parser.add_argument("--source", required=True, help="planner|implementer|tester|master")
    parser.add_argument("--task-id", required=True, help="Task id like T01")
    parser.add_argument("--question", required=True, help="Open question")
    parser.add_argument("--assumption", required=True, help="Current assumption")
    parser.add_argument("--why-not-blocking", required=True, help="Why work can continue")
    parser.add_argument("--revisit-after", default="current runnable slice", help="When to revisit")
    parser.add_argument("--status", default="open", choices=["open", "resolved"], help="Entry status")
    parser.add_argument("--resolution", default="", help="Resolution text when resolved")
    args = parser.parse_args()

    path = Path(args.root).resolve() / "workflow" / "state" / "ambiguities.md"
    ensure_file(path)
    text = path.read_text(encoding="utf-8")
    text = text.replace("## Open\n\nNo open ambiguities yet.\n", "## Open\n", 1)
    ambiguity_id = next_id(text)

    lines = [
        "",
        f"### {ambiguity_id}",
        f"- source: {args.source}",
        f"- task_id: {args.task_id}",
        f"- question: {args.question}",
        f"- current_assumption: {args.assumption}",
        f"- why_not_blocking: {args.why_not_blocking}",
        f"- revisit_after: {args.revisit_after}",
        f"- status: {args.status}",
    ]
    if args.status == "resolved":
        lines.append(f"- resolution: {args.resolution}")
    text = text.rstrip() + "\n" + "\n".join(lines) + "\n"
    path.write_text(text, encoding="utf-8")
    print(f"appended {ambiguity_id} to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
