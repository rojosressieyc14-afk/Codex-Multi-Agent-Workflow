# Release Notes

## v0.2.0

Adds continuation-planning support for half-finished projects.

### Added

- `project-snapshot.md` state model
- `continuation-planner` role
- phase/task planning structure
- auto-continue execution rules
- seven-layer agent stack with dedicated prompt skeletons
- README updates for half-finished project usage

### Updated

- workflow state model expanded beyond greenfield-only usage
- init workflow script now scaffolds continuation-planning files

### Validation

- skill structure passes validation
- bundled smoke test passes

## v0.1.0

Initial public release of `codex-multi-agent-workflow`.

### Included

- reusable Codex skill entrypoint in `skill/SKILL.md`
- `Plan mode`-based planner workflow
- `requirements.md`, `plan.md`, `progress.md`, `test-report.md`, and `ambiguities.md` state model
- bundled helper scripts:
  - `init_workflow.py`
  - `update_task_status.py`
  - `append_progress_entry.py`
  - `append_ambiguity.py`
  - `summarize_open_ambiguities.py`
  - `resolve_ambiguity.py`
  - `smoke_test.py`
- references for file layout, invocation examples, lifecycle, and templates

### Workflow Behavior

- planner must use Codex `Plan mode`
- implementer and tester work one task slice at a time
- failed tests are routed back to the original implementer context
- non-blocking unknowns are written to `ambiguities.md`
- user clarification is batched after the current runnable slice

### Validation

- skill structure passes validation
- bundled smoke test passes
