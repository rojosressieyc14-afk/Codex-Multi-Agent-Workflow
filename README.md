# Codex Multi-Agent Workflow

A reusable Codex skill for long-running software tasks that need structured planning, controlled execution, explicit validation, and deferred clarification.

This skill packages a single callable entrypoint:

```text
$codex-multi-agent-workflow
```

Inside that single skill, Codex follows a seven-layer operating model:

- `executive orchestrator`
- `continuation planner`
- `phase planner`
- `task planner`
- `implementer`
- `validator`
- `clarification manager`

These are internal roles inside the skill, not separate installable skill names.

## What This Skill Does

This skill is designed for tasks that are too large, too fragile, or too long-running for a single uninterrupted coding pass.

It gives Codex a repeatable workflow:

- plan with Codex `Plan mode`
- continue safely from half-finished repositories
- break work into phases and narrow task slices
- implement one slice at a time
- validate each slice explicitly
- route failed tests back to the original implementer context
- record non-blocking unknowns in `ambiguities.md`
- batch clarification after the current runnable slice

## Best Fit

Use this skill when:

- a feature or fix is too large for one-shot coding
- a repository is already partially built and needs structured continuation
- work needs explicit task decomposition and validation
- progress should be persisted in project files instead of chat history alone
- unresolved questions should be recorded and revisited without stalling execution

This skill is not a good fit for:

- tiny one-file edits
- straightforward requests that do not need planning or rework loops
- cases where the repository should not contain workflow state files

## Skill Layout

The published repository separates human-facing repo docs from the actual skill package:

```text
.
├── README.md
├── RELEASE_NOTES.md
├── .gitignore
└── skill/
    ├── SKILL.md
    ├── agents/
    ├── references/
    └── scripts/
```

Only the `skill/` directory is installed into Codex.

## State Model

When invoked, the skill reuses or creates a local `workflow/` directory and maintains:

- `workflow/state/requirements.md`
- `workflow/state/project-snapshot.md`
- `workflow/state/plan.md`
- `workflow/state/progress.md`
- `workflow/state/test-report.md`
- `workflow/state/ambiguities.md`

## Included Scripts

The skill bundles helper scripts for deterministic state updates:

- `init_workflow.py`
- `update_task_status.py`
- `append_progress_entry.py`
- `append_ambiguity.py`
- `summarize_open_ambiguities.py`
- `resolve_ambiguity.py`
- `smoke_test.py`

## Installation

Install from GitHub with Codex's GitHub skill installer:

```powershell
python "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo rojosressieyc14-afk/Codex-Multi-Agent-Workflow --path skill
```

Or install from the full GitHub URL:

```powershell
python "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --url https://github.com/rojosressieyc14-afk/Codex-Multi-Agent-Workflow/tree/main/skill
```

Restart Codex after installation so the new skill is loaded.

## Invocation

Recommended generic invocation:

```text
Use $codex-multi-agent-workflow and run planning in Codex Plan mode first.
```

For a partially built repository:

```text
Use $codex-multi-agent-workflow to inspect this half-finished repo, create project-snapshot.md, plan by phase in Codex Plan mode, and continue one task slice at a time.
```

To emphasize the full internal stack:

```text
Use $codex-multi-agent-workflow with the full seven-layer stack: executive orchestrator, continuation planner, phase planner, task planner, implementer, validator, and clarification manager.
```

Do not invoke internal layer names directly as separate skills. Use only:

```text
$codex-multi-agent-workflow
```

## Highlights

- planner-related layers use Codex `Plan mode`
- supports continuation planning for half-finished repositories
- uses phase/task two-level planning
- supports auto-continue across runnable task slices
- tracks non-blocking unknowns separately from blockers
- includes a smoke test for packaged scripts

## Validation

Before publishing changes, run:

```powershell
python "skill/scripts/smoke_test.py"
```

```powershell
python "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" "skill"
```

If both pass, the skill is in a publishable state.

## Repository Metadata

Suggested repository description:

```text
A reusable Codex skill for plan-mode planning, task execution, testing, and deferred clarification loops.
```

Suggested topics:

- `codex`
- `skill`
- `agent`
- `multi-agent`
- `workflow`
- `prompt-engineering`
- `developer-tools`

## Release Notes

See [RELEASE_NOTES.md](./RELEASE_NOTES.md) for versioned release summaries.
