#!/usr/bin/env python
from __future__ import annotations

import argparse
import re
from pathlib import Path


def ensure_file(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text("# Progress\n\n## Log\n\n", encoding="utf-8")


def next_round(text: str) -> int:
    nums = [int(m.group(1)) for m in re.finditer(r"## Round (\d+)", text)]
    return (max(nums) + 1) if nums else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Append a structured progress entry.")
    parser.add_argument("--root", required=True, help="Repository root")
    parser.add_argument("--task-id", required=True, help="Task id like T01")
    parser.add_argument("--action", required=True, help="Action taken this round")
    parser.add_argument("--result", required=True, help="Result summary")
    parser.add_argument("--next", required=True, dest="next_step", help="Next step")
    parser.add_argument("--notes", default="", help="Optional notes")
    args = parser.parse_args()

    path = Path(args.root).resolve() / "workflow" / "state" / "progress.md"
    ensure_file(path)
    text = path.read_text(encoding="utf-8")
    round_no = next_round(text)

    lines = [
        "",
        f"## Round {round_no}",
        f"- task_id: {args.task_id}",
        f"- action: {args.action}",
        f"- result: {args.result}",
        f"- next: {args.next_step}",
    ]
    if args.notes:
        lines.append(f"- notes: {args.notes}")
    text = text.rstrip() + "\n" + "\n".join(lines) + "\n"
    path.write_text(text, encoding="utf-8")
    print(f"appended Round {round_no} to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
