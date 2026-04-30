#!/usr/bin/env python
from __future__ import annotations

import argparse
from pathlib import Path


FILES = {
    "workflow/MASTER_PROMPT.md": """# Master Prompt

You are the master agent. Coordinate work through planner, implementer, and tester roles.

Maintain:

- `workflow/state/requirements.md`
- `workflow/state/plan.md`
- `workflow/state/progress.md`
- `workflow/state/test-report.md`
- `workflow/state/ambiguities.md`

Rules:

1. Use planner in Codex Plan mode whenever planning or re-planning is required.
2. Run one main task at a time.
3. Send failed tests back to the original implementer context.
4. Record non-blocking unknowns in `ambiguities.md`.
5. Mark tasks `done` only after written passing test results.
""",
    "workflow/agents/planner.md": """# planner

Use Codex Plan mode directly.

Read requirements and current repo state. Produce a decision-complete plan in `workflow/state/plan.md`.

Each task must include:

- `id`
- `title`
- `goal`
- `inputs`
- `outputs`
- `acceptance`
- `depends_on`
- `status`
""",
    "workflow/agents/continuation-planner.md": """# continuation-planner

Use Codex Plan mode directly.

Read the partially built repo and write `workflow/state/project-snapshot.md` before normal task planning starts.

Capture:

- current state
- what works
- what is partial
- what is broken
- what should not be touched yet
- recommended next phase
""",
    "workflow/agents/implementer.md": """# implementer

Work only on the current task. Keep edits narrow.

After implementation, provide a short handoff:

- changed files
- completed work
- verification
- residual risks
- retest focus
""",
    "workflow/agents/tester.md": """# tester

Validate only the current task.

Write `pass` or `fail` into `workflow/state/test-report.md`.

On failure include:

- expected
- actual
- repro
- send_back_to
""",
    "workflow/state/requirements.md": """# Requirements

## Current Goal
- ...

## Background
- ...

## Desired Capabilities
- ...

## Constraints
- ...

## Out Of Scope
- ...
""",
    "workflow/state/project-snapshot.md": """# Project Snapshot

## Current State
- ...

## What Works
- ...

## What Is Partial
- ...

## What Is Broken
- ...

## Do Not Touch Yet
- ...

## Recommended Next Phase
- ...
""",
    "workflow/state/plan.md": """# Plan

## Phase P1
- status: active
- title: ...
- goal: ...

## Task T01
- status: pending
- phase: P1
- title: ...
- goal: ...
- inputs:
  - ...
- outputs:
  - ...
- acceptance:
  - ...
- depends_on: none
""",
    "workflow/state/progress.md": """# Progress

## Log

- Workflow initialized.
""",
    "workflow/state/test-report.md": """# Test Report

No test results yet.
""",
    "workflow/state/ambiguities.md": """# Ambiguities

## Open

No open ambiguities yet.
""",
}


def write_file(path: Path, content: str, force: bool) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and not force:
        return f"skip {path}"
    path.write_text(content, encoding="utf-8")
    return f"write {path}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize a workflow/ skeleton.")
    parser.add_argument("--root", required=True, help="Repository root")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    actions = []
    for rel, content in FILES.items():
        actions.append(write_file(root / rel, content, args.force))
    print("\n".join(actions))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
