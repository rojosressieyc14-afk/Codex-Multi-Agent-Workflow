#!/usr/bin/env python
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent


def run(*args: str) -> str:
    proc = subprocess.run(
        [sys.executable, *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return proc.stdout.strip()


def assert_contains(path: Path, needle: str) -> None:
    text = path.read_text(encoding="utf-8")
    if needle not in text:
        raise AssertionError(f"expected {needle!r} in {path}")


def main() -> int:
    root = Path(tempfile.mkdtemp(prefix="codex-maw-smoke-"))
    try:
        run(str(SCRIPT_DIR / "init_workflow.py"), "--root", str(root))
        run(str(SCRIPT_DIR / "update_task_status.py"), "--root", str(root), "--task-id", "T01", "--status", "in_progress")
        run(
            str(SCRIPT_DIR / "append_ambiguity.py"),
            "--root",
            str(root),
            "--source",
            "planner",
            "--task-id",
            "T01",
            "--question",
            "Output contract is unclear.",
            "--assumption",
            "Use the existing markdown structure.",
            "--why-not-blocking",
            "Task slicing can continue without this wording detail.",
        )
        summary = run(str(SCRIPT_DIR / "summarize_open_ambiguities.py"), "--root", str(root))
        run(
            str(SCRIPT_DIR / "resolve_ambiguity.py"),
            "--root",
            str(root),
            "--id",
            "A01",
            "--resolution",
            "Final report should use short markdown sections.",
        )
        run(
            str(SCRIPT_DIR / "append_progress_entry.py"),
            "--root",
            str(root),
            "--task-id",
            "T01",
            "--action",
            "planner created the first runnable slice",
            "--result",
            "initial plan ready",
            "--next",
            "start implementer",
            "--notes",
            "one open ambiguity logged",
        )

        assert_contains(root / "workflow" / "state" / "plan.md", "- status: in_progress")
        assert_contains(root / "workflow" / "state" / "ambiguities.md", "### A01")
        assert_contains(root / "workflow" / "state" / "ambiguities.md", "- status: resolved")
        assert_contains(root / "workflow" / "state" / "ambiguities.md", "- resolution: Final report should use short markdown sections.")
        assert_contains(root / "workflow" / "state" / "progress.md", "## Round 1")
        if "# Open Ambiguities" not in summary:
            raise AssertionError("open ambiguity summary missing expected header")

        print("smoke test passed")
        print(root)
        return 0
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
