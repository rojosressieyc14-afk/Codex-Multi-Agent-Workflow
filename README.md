# Codex Multi-Agent Workflow

一个可复用的 Codex skill，用来把长任务按以下流程运行：

- `planner`：必须使用 Codex `Plan mode`
- `implementer`：实现当前任务
- `tester`：验证结果
- `ambiguities`：把非阻塞疑问先记录，当前切片完成后再集中补问

这个仓库适合直接发布到 GitHub，别人可以从这里安装 skill。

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

## 这个 skill 会做什么

在当前项目里复用或创建一个 `workflow/` 目录，并维护这些状态文件：

- `workflow/state/requirements.md`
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
