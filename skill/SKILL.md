---
name: codex-multi-agent-workflow
description: Run user tasks through a reusable seven-layer Codex multi-agent workflow with an executive orchestrator, continuation planner, phase planner, task planner, implementer, validator, and clarification manager. Use when the user explicitly wants multi-agent work, deep task decomposition, continuation planning for half-finished projects, rework loops after failed testing, or a repeatable skill they can invoke on future tasks. Also use when Codex should bootstrap or maintain a local workflow/ folder with requirements, project snapshot, phase/task plan, progress, test-report, and ambiguities state files.
---

# Codex Multi-Agent Workflow

Use this skill to execute a task through a repeatable seven-layer workflow with state persisted in the current workspace.

There is only one callable skill name: `$codex-multi-agent-workflow`.

The seven layers are internal operating roles inside this single skill. They are not separate `$skill-name` entries.

The planner is not a generic planning helper. It must directly use Codex Plan mode whenever planning or re-planning is required.

When the repo is already half-built, do not jump straight into ordinary task planning. First build a continuation view of the project through `project-snapshot.md`, then plan by phase, then by task.

Keep the workflow lightweight. Reuse an existing `workflow/` directory if present. Create or refresh only the minimal files needed to run the loop when missing.

## Quick Start

1. Inspect the current workspace for `workflow/` and existing state files.
2. If they do not exist, create them with `scripts/init_workflow.py`, or create the same minimal set manually:
   - `workflow/MASTER_PROMPT.md`
   - `workflow/agents/planner.md`
   - `workflow/agents/continuation-planner.md`
   - `workflow/agents/implementer.md`
   - `workflow/agents/tester.md`
   - `workflow/state/requirements.md`
   - `workflow/state/project-snapshot.md`
   - `workflow/state/plan.md`
   - `workflow/state/progress.md`
   - `workflow/state/test-report.md`
   - `workflow/state/ambiguities.md`
3. Normalize the user's request into `workflow/state/requirements.md`.
4. If the project is already partially built, create or refresh `workflow/state/project-snapshot.md` first.
5. Build or refresh `workflow/state/plan.md` into phases and then small executable tasks.
6. Run one task at a time through implement -> test -> rework until pass or blocked.
6. Keep `plan.md`, `progress.md`, `test-report.md`, and `ambiguities.md` in sync after every round.

For the standard file shapes and lifecycle rules, read:

- `references/agent-stack.md`
- `references/file-layout.md`
- `references/task-lifecycle.md`
- `references/templates.md`
- `references/invocation-examples.md`

Use scripts for deterministic edits:

- `scripts/init_workflow.py` to create the workflow skeleton
- `scripts/append_ambiguity.py` to append an ambiguity entry in a stable format
- `scripts/update_task_status.py` to change one task state in `plan.md`
- `scripts/append_progress_entry.py` to append a structured progress round
- `scripts/summarize_open_ambiguities.py` to batch unresolved questions before asking the user
- `scripts/resolve_ambiguity.py` to mark one ambiguity resolved after the user answers

## Invocation Examples

Use prompts like these:

- `Use $codex-multi-agent-workflow to handle this feature request.`
- `Use $codex-multi-agent-workflow to turn this bugfix into planner, implementer, and tester steps.`
- `Use $codex-multi-agent-workflow to manage this long task and persist state in workflow/.`
- `Use $codex-multi-agent-workflow to create requirements, plan, progress, and test-report files for this repo.`

Do not try to call layer names like `$continuation-planner` or `$validator` directly. Invoke the single skill and specify which internal layers you want emphasized.

## Operating Rules

This skill uses seven logical layers:

1. Executive Orchestrator
2. Continuation Planner
3. Phase Planner
4. Task Planner
5. Implementer
6. Validator
7. Clarification Manager

For full per-layer responsibilities and prompt skeletons, read `references/agent-stack.md`.

### Layer 1: Executive Orchestrator

- Read requirements and current state first.
- If the project is already in progress, require a continuation snapshot before ordinary task planning.
- Keep only one active phase at a time.
- Choose exactly one `pending` task whose dependencies are satisfied.
- Mark it `in_progress` before implementation starts.
- Send failed tests back to the original implementer context.
- Return to the original tester for re-validation.
- Mark a task `done` only after a passing test result is written down.
- Mark a task `blocked` only when the task cannot proceed or repeated rework still fails.
- If something is unclear but work can still continue safely, record it in `ambiguities.md` instead of pausing the run.
- Ask the user only after the current runnable slice is finished, unless the ambiguity blocks safe execution now.
- Auto-continue into the next task when:
  - the current task passed,
  - state files are updated,
  - there is no blocking ambiguity,
  - the current phase still has runnable tasks.
- Stop and report when:
  - a blocker appears,
  - the current phase is complete,
  - a high-impact clarification is required,
  - repeated rounds produce no meaningful progress.

### Layer 2: Continuation Planner

- Use Codex Plan mode directly.
- Create or refresh `project-snapshot.md` before ordinary task planning when the repo is already half-built.

### Layer 3: Phase Planner

- Use Codex Plan mode directly.
- Split work into coherent phases first.
- Keep exactly one active phase.

### Layer 4: Task Planner

- Use Codex Plan mode directly.
- Decompose only the active phase into small, testable tasks.
- Include `id`, `title`, `goal`, `inputs`, `outputs`, `acceptance`, `depends_on`, and `status`.
- Prefer early-risk tasks and avoid bundling unrelated modules into one task.
- Produce a decision-complete plan so implementers do not need to invent task boundaries on the fly.
- Record unresolved planning assumptions in `ambiguities.md` rather than stalling the whole workflow.
- Each task should fit within a narrow implementation slice, ideally 1-3 core file edits or one clearly testable capability.

### Layer 5: Implementer

- Work only on the current task.
- Keep edits narrow.
- Respect the current phase boundary.
- Produce a short handoff summary listing changed files, what changed, how to verify, and remaining risks.
- If a detail is unclear but not blocking, continue with the safest assumption and log it in `ambiguities.md`.
- Do not expand one task into a large refactor. If the slice grows too wide, send it back for re-planning.

### Layer 6: Validator

- Validate the current task only.
- Write a clear `pass` or `fail`.
- On failure, include repro steps, expected result, actual result, and send-back target.
- If a test expectation is unclear, log the uncertainty in `ambiguities.md` and continue with the best bounded validation available.

### Layer 7: Clarification Manager

- Summarize `open` ambiguities after the current runnable slice.
- Capture user answers and resolve ambiguity records.
- Interrupt immediately only for truly blocking unknowns.

## Delegation

Use subagents only when the user explicitly wants multi-agent or delegated work. When that condition is met, this skill is the operating model:

- Keep the immediate orchestration and state updates in the main thread.
- Delegate bounded sidecar tasks such as planning, implementation of one task, or focused testing.
- Reuse the same implementer/tester subagent for rework when possible so context stays continuous.
- Do not delegate the master bookkeeping itself.

## State Discipline

- `requirements.md` is the single source of task intent.
- `project-snapshot.md` is the single source of current-project reality for half-finished repos.
- `plan.md` is the source of task status.
- `progress.md` is the chronological execution log.
- `test-report.md` is the source of validation truth.
- `ambiguities.md` is the backlog of unanswered questions, assumptions, and deferred clarifications.

If these files disagree, reconcile immediately before continuing.

## Scripts

Prefer the bundled scripts when the task is repetitive or the edit is structural:

- Run `scripts/init_workflow.py --root <repo>` to bootstrap the `workflow/` tree.
- Run `scripts/append_ambiguity.py ...` instead of hand-editing repeated ambiguity entries.
- Run `scripts/update_task_status.py --root <repo> --task-id T01 --status in_progress` for task state changes.
- Run `scripts/append_progress_entry.py ...` for stable progress logging after each round.
- Run `scripts/summarize_open_ambiguities.py --root <repo>` before batching clarification questions to the user.
- Run `scripts/resolve_ambiguity.py --root <repo> --id A01 --resolution "..."` after the user answers an open item.
- Run `scripts/smoke_test.py` after script changes to verify the bundled workflow utilities still work together.

Use manual editing only when the repository already has a stronger local convention that the scripts would fight.

## Clarification Policy

- Do not pause the whole run for every unclear detail.
- If a question does not block the current safe slice of work, record it in `ambiguities.md` and proceed.
- Use the safest local assumption that preserves reversibility and narrow scope.
- After finishing the current runnable slice, summarize open items from `ambiguities.md` and ask the user in one batch.
- Pause immediately only when the missing answer would make the next step unsafe, destructive, or likely wrong at the product-contract level.

## Failure Handling

- If implementation is blocked, record the blocker and recommended next step in `progress.md`.
- If testing is vague, require a better test report before rework starts.
- If task boundaries are wrong, re-plan only the affected section instead of rebuilding everything.
- Re-planning must also go back through Codex Plan mode.
- If the repo is already partially built but the current state is unclear, go through continuation planning before new execution starts.

## Output Shape

When using this skill, give the user:

- a short status update while working,
- the current task being executed,
- the outcome of implementation and testing,
- and the next planned task or blocker.
