# Task Lifecycle

## Allowed States

- `pending`
- `in_progress`
- `done`
- `blocked`

## Normal Path

`requirements -> plan in Codex Plan mode -> pending -> in_progress -> done`

## Rework Path

`requirements -> plan in Codex Plan mode -> pending -> in_progress -> fail test -> rework in original implementer context -> retest in original tester context -> done`

## Blocked Path

`requirements -> plan in Codex Plan mode -> pending -> in_progress -> blocked`

## Rules

- Advance only one main task at a time.
- Produce or refresh the task plan through Codex Plan mode before implementation starts.
- Do not mark `done` before a written passing test result exists.
- Reuse the same implementer/tester context for rework when possible.
- If multiple rework rounds fail and no concrete next fix is visible, block the task and explain why.
- Log non-blocking unknowns in `ambiguities.md` and continue the current runnable slice.
- Batch clarification with the user after the current slice completes instead of interrupting every time.
