# Invocation Examples

Use short prompts that explicitly call the skill.

Call only the single installed skill:

- `$codex-multi-agent-workflow`

Do not call internal layer names as separate skills.

## Generic

- `Use $codex-multi-agent-workflow and run planning in Codex Plan mode first.`
- `Use $codex-multi-agent-workflow to bootstrap a workflow/ folder, produce the plan in Codex Plan mode, and start the first task.`
- `Use $codex-multi-agent-workflow to decompose this request with a Plan-mode planner, then continue with implementer and tester steps.`
- `Use $codex-multi-agent-workflow to create workflow/ in this repo, plan in Codex Plan mode, and start the first round.`
- `Use $codex-multi-agent-workflow to manage this long task, plan in Codex Plan mode, and send failed tests back to the original implementer.`
- `Use $codex-multi-agent-workflow with the full seven-layer stack for this half-finished repo.`

## Good Use Cases

- A feature request is too large for one uninterrupted coding pass.
- A bugfix needs explicit validation and rework loops.
- The user wants a reusable workflow that can be invoked again on future tasks.
- The repo needs a local `workflow/` state folder so the task can continue across rounds.
- The user wants planning to happen explicitly in Codex Plan mode before implementation starts.
