# Codex Multi-Agent Workflow

A reusable Codex skill for long-running tasks that need seven-layer planning, execution, testing, and deferred clarification.

一个可复用的 Codex skill，用来把长任务按以下流程运行：

- `executive orchestrator`：控制全流程
- `continuation planner`：先接管半成品项目现状
- `phase planner`：按阶段规划
- `task planner`：按任务切片规划
- `implementer`：实现当前任务
- `validator`：验证结果
- `clarification manager`：把非阻塞疑问先记录，当前切片完成后再集中补问

这个仓库适合直接发布到 GitHub，别人可以从这里安装 skill。

## Important

After installation, the only skill name users should invoke is:

```text
$codex-multi-agent-workflow
```

The seven layers are internal roles inside this one skill. They do not appear as separate `$...` entries.

## What It Solves

This skill is designed for tasks that are too large or too fragile for a single uninterrupted coding pass.

It gives Codex a repeatable operating model:

- plan in Codex `Plan mode`
- execute one task slice at a time
- test each slice explicitly
- send failures back to the original implementer context
- record non-blocking unknowns in `ambiguities.md`
- batch clarification after the current runnable slice

## Highlights

- `Plan mode` is mandatory for the planner
- seven logical agent layers with dedicated responsibilities
- built-in state files for `requirements`, `project-snapshot`, `plan`, `progress`, `test-report`, and `ambiguities`
- continuation planning for half-finished repos
- phase/task two-level planning
- auto-continue rules for runnable slices
- bundled scripts for deterministic state updates
- smoke test included
- works as a reusable skill, not just a one-off prompt

## 建议的 GitHub 仓库信息

建议仓库名：

- `codex-multi-agent-workflow`

建议仓库描述：

- `A reusable Codex skill for plan-mode planning, task execution, testing, and deferred clarification loops.`

建议 Topics：

- `codex`
- `skill`
- `agent`
- `multi-agent`
- `workflow`
- `prompt-engineering`
- `developer-tools`

## 仓库结构

```text
.
├── README.md
├── .gitignore
└── skill/
    ├── SKILL.md
    ├── agents/
    ├── references/
    └── scripts/
```

- 仓库根目录的 `README.md` 是给人看的
- `skill/` 目录才是实际安装到 Codex 里的 skill

## 安装方式

安装脚本位于本机系统 skill：

- `C:\Users\<your-user>\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py`

别人从 GitHub 安装时，推荐这样执行：

```powershell
python "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --repo <github-owner>/<github-repo> --path skill
```

如果已经有完整 GitHub URL，也可以：

```powershell
python "$HOME/.codex/skills/.system/skill-installer/scripts/install-skill-from-github.py" --url https://github.com/<github-owner>/<github-repo>/tree/main/skill
```

安装完成后，重启 Codex 以加载新 skill。

## 如何使用

最推荐的调用方式：

```text
Use $codex-multi-agent-workflow and run planning in Codex Plan mode first.
```

也可以这样用：

```text
Use $codex-multi-agent-workflow to bootstrap a workflow/ folder, produce the plan in Codex Plan mode, and start the first task.
```

```text
Use $codex-multi-agent-workflow to manage this long task, plan in Codex Plan mode, and send failed tests back to the original implementer.
```

对于做了一半的项目，推荐这样调用：

```text
Use $codex-multi-agent-workflow to inspect this half-finished repo, create project-snapshot.md, plan by phase in Codex Plan mode, and continue one task slice at a time.
```

如果你要强制按 7 层智能体来跑，可以直接这样说：

```text
Use $codex-multi-agent-workflow with the full seven-layer stack: executive orchestrator, continuation planner, phase planner, task planner, implementer, validator, and clarification manager.
```

不要这样调用：

```text
$continuation-planner
$phase-planner
$validator
```

这些不是独立 skill 名，而是 `$codex-multi-agent-workflow` 内部的层。

如果你偏中文使用习惯，直接这样说也可以：

```text
Use $codex-multi-agent-workflow and run planning in Codex Plan mode first. Then keep non-blocking unknowns in ambiguities.md and continue task slices until testing passes.
```

## 这个 skill 会做什么

在当前项目里复用或创建一个 `workflow/` 目录，并维护这些状态文件：

- `workflow/state/requirements.md`
- `workflow/state/project-snapshot.md`
- `workflow/state/plan.md`
- `workflow/state/progress.md`
- `workflow/state/test-report.md`
- `workflow/state/ambiguities.md`

推荐通过内置脚本维护这些状态：

- `init_workflow.py`
- `update_task_status.py`
- `append_progress_entry.py`
- `append_ambiguity.py`
- `summarize_open_ambiguities.py`
- `resolve_ambiguity.py`
- `smoke_test.py`

## 推荐使用场景

- 一个需求太长，单轮上下文容易失控
- 一个项目已经做了一半，需要先接管现状再继续
- 你希望先规划再实现，而不是边写边漂
- 你希望测试失败后回到原实现上下文修复
- 你不想因为每个小问题都暂停对话
- 你希望把过程状态留在项目里，而不是散在聊天记录中

## 第三版增强

当前版本已经支持更适合半成品项目的工作方式：

- `continuation-planner`：先接管现状，再决定下一阶段
- `project-snapshot.md`：记录当前项目现实状态，而不是每轮重新读全仓库
- phase/task 双层规划：先定阶段，再定执行任务
- auto-continue 规则：在没有 blocker 和高影响澄清项时自动推进下一任务
- 7 层智能体分工：每一层都有自己的职责和专属提示词骨架

## 不适合的场景

- 非常小的一次性改动
- 不需要计划拆分和回流修复的简单任务
- 不希望在项目中维护 `workflow/` 状态文件的场景

## 发布前检查

在上传 GitHub 前，至少做这两个检查：

```powershell
python "skill/scripts/smoke_test.py"
```

```powershell
python "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" "skill"
```

如果两者都通过，这个 skill 基本就处于可发布状态。

## 发布步骤

1. 在 GitHub 创建一个新仓库
2. 把当前目录内容推上去
3. 确认 `skill/SKILL.md`、`skill/agents/openai.yaml`、`skill/references/`、`skill/scripts/` 都已提交
4. 在 README 中把 `<github-owner>/<github-repo>` 改成真实地址
5. 自己用安装命令再装一遍，确认远程安装没问题

## 初始化 git 并推送

如果你要本地直接推到 GitHub，可以在当前目录执行：

```powershell
git init
git add .
git commit -m "Initial release of codex-multi-agent-workflow skill"
git branch -M main
git remote add origin https://github.com/<github-owner>/<github-repo>.git
git push -u origin main
```

如果你的 GitHub 仓库已经创建好了，只需要把最后两行里的地址换成真实仓库地址。
