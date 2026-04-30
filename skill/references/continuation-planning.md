# Continuation Planning

Use continuation planning when the repo is already partially built.

## Purpose

Do not treat a half-finished repo like a new project. First establish current reality.

## Output

Create or refresh `workflow/state/project-snapshot.md` with:

- current state
- what works
- what is partial
- what is broken
- what should not be touched yet
- recommended next phase

Then create `plan.md` with phases and tasks.

## Rules

- Plan by phase first.
- Keep one active phase at a time.
- Use tasks only as the execution units inside the current phase.
- If the codebase is confusing, record the uncertainty in `ambiguities.md` and keep the snapshot conservative.
