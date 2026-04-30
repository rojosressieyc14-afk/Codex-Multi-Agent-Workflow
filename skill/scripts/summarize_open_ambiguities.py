#!/usr/bin/env python
from __future__ import annotations

import argparse
from pathlib import Path


def parse_entries(text: str) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if line.startswith("### A"):
            if current:
                entries.append(current)
            current = {"id": line.replace("### ", "", 1)}
        elif current and line.startswith("- "):
            key, _, value = line[2:].partition(":")
            current[key.strip()] = value.strip()
    if current:
        entries.append(current)
    return entries


def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize open ambiguity items.")
    parser.add_argument("--root", required=True, help="Repository root")
    args = parser.parse_args()

    path = Path(args.root).resolve() / "workflow" / "state" / "ambiguities.md"
    text = path.read_text(encoding="utf-8")
    entries = [e for e in parse_entries(text) if e.get("status") == "open"]

    if not entries:
        print("No open ambiguities.")
        return 0

    print("# Open Ambiguities")
    for entry in entries:
        print(f"\n## {entry.get('id', 'UNKNOWN')}")
        print(f"- task_id: {entry.get('task_id', '')}")
        print(f"- source: {entry.get('source', '')}")
        print(f"- question: {entry.get('question', '')}")
        print(f"- current_assumption: {entry.get('current_assumption', '')}")
        print(f"- revisit_after: {entry.get('revisit_after', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
