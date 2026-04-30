# Templates

## requirements.md

```md
# Requirements

## Current Goal
- ...

## Background
- ...

## Desired Capabilities
- ...

## Constraints
- ...

## Out Of Scope
- ...
```

## project-snapshot.md

```md
# Project Snapshot

## Current State
- ...

## What Works
- ...

## What Is Partial
- ...

## What Is Broken
- ...

## Do Not Touch Yet
- ...

## Recommended Next Phase
- ...
```

## plan.md

```md
# Plan

## Phase P1
- status: active
- title: ...
- goal: ...

## Task T01
- status: pending
- phase: P1
- title: ...
- goal: ...
- inputs:
  - ...
- outputs:
  - ...
- acceptance:
  - ...
- depends_on: none
```

## progress.md

```md
# Progress

## Round N
- task_id: T01
- action: ...
- result: ...
- next: ...
- notes: ...
```

Another valid entry:

```md
## Round 3
- task_id: T02
- action: tester re-validated the patched implementation
- result: pass
- next: move T02 to done and start T03
- notes: retest covered the original repro path
```

## test-report.md

```md
# Test Report

## Task T01
- scope: ...
- method: ...
- verdict: pass
- result: ...
```

Failing case:

```md
## Task T01
- scope: ...
- method: ...
- verdict: fail
- expected: ...
- actual: ...
- repro:
  1. ...
  2. ...
- result: ...
- send_back_to: implementer
```

## ambiguities.md

```md
# Ambiguities

## Open

### A01
- source: planner
- task_id: T01
- question: ...
- current_assumption: ...
- why_not_blocking: ...
- revisit_after: current runnable slice
- status: open
```

Resolved case:

```md
### A02
- source: implementer
- task_id: T02
- question: ...
- current_assumption: ...
- why_not_blocking: ...
- revisit_after: after task T02 test result
- status: resolved
- resolution: ...
```

## implementer handoff

```md
## Handoff
- task_id: T01
- changed_files:
  - ...
- completed:
  - ...
- verification:
  - ...
- residual_risks:
  - ...
- retest_focus:
  - ...
```
