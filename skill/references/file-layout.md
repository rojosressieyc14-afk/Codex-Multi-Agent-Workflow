# File Layout

Use this layout in the current workspace unless the repo already has an equivalent structure:

```text
workflow/
├── MASTER_PROMPT.md
├── agents/
│   ├── planner.md
│   ├── continuation-planner.md
│   ├── implementer.md
│   └── tester.md
└── state/
    ├── requirements.md
    ├── project-snapshot.md
    ├── plan.md
    ├── progress.md
    ├── test-report.md
    └── ambiguities.md
```

## Rules

- Reuse the existing `workflow/` directory when present.
- Avoid duplicating the same workflow under multiple paths.
- Keep the state files human-readable Markdown.
- Treat `requirements.md` as the only requirements source unless the user says otherwise.
- Treat `project-snapshot.md` as the current-reality source when the repo is already partially built.
- Use `ambiguities.md` to accumulate deferred clarification items without stopping the whole workflow.
