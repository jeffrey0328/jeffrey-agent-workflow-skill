# Project work without the task board

Degraded path for project work when no 任务台 (Stride board) is available (writer design, 2026-11-26, open to the user's overrule). The seven stages of `references/workflow.md` § Workflow still run; only the task store and the board-driven steps change. The same store also records in-project standalone-chat work, board or no board (§ Task store).

## Detecting the board

Check once per project, at stage 2 before the split lands, and again whenever project work resumes in a new chat or role:

| Board tools usable in this run (`stride-workbench` loads, its board calls answer) | Project tracked on the board (`.stride/` records or a board project id) | Path |
| --- | --- | --- |
| yes | yes | Board flow, as written in `references/workflow.md` § Workflow |
| yes | no | Ask the user once on a card (**Asking the user**): track this project on the board, or keep its tasks in the repo. The split tasks that then exist (on the board, or as `T` rows in `.tasks/`) record the answer |
| no | yes | Stop and report: the board is expected but unreachable. Keep one task store; resume when the board answers |
| no | no | This file |

A repo whose `.tasks/` holds `T` rows while the project is on the board is a conflict: stop and report it. `S` rows sit beside the board (§ Task store).

## Task store

The task list lives in the project repo, in `.tasks/`, tracked on the trunk like `.stride/` (`references/git-workflow.md` § Git workflow, project trunk content). Project-repo file rules apply: English text.

- `.tasks/index.md` — one table, one row per task: id (`T1`, `T2`, … for split tasks — the task id in branch names and commit titles; `S` ids below), title, status (`todo` / `in progress` / `in review` / `accepted`), branch, check script path. There is no tier column (2026-12-11): every task's execution is `pure`'s. A column or mark left in an existing store is ignored.
- `.tasks/<id>.md` — the task's Handoff plan, its task notes (decisions, feedback, the dispatch record of `references/acceptance.md` § Acceptance and maintenance practices: model, rounds on each step of the escalation chain) and its acceptance summary.

The split lands as one pull request that creates the store. Every later change to a task's row or file rides in that task's own branch and pull request, so the store on the trunk changes only through merges.

**Standalone-chat entries (2026-11-26).** Standalone-chat work done in a project folder (`references/workflow.md` § Standalone flow) is recorded here too, board or no board, with ids `S1`, `S2`, … — `T` stays for split tasks, so the prefix tells the two apart wherever an id appears. An `S` row and its `.tasks/<id>.md` carry the how-to, the task notes and the acceptance summary; the main-chat-written acceptance script, when there is one, sits beside it as `.tasks/<id>-check.<ext>` and is locked like any check script. The entry rides in the work's own branch and pull request; the branch name follows `references/git-workflow.md` § Git workflow unchanged.

## What replaces the board

| Board step | Without the board |
| --- | --- |
| Tasks on the board, with Handoffs | `.tasks/index.md` + `.tasks/<id>.md` |
| Claim | The main chat takes ready `todo` rows in order up to the available execution capacity and sets each `in progress` on its task branch |
| Acceptance on the board | The main chat re-runs the script checks and they pass, then the user agrees in conversation; the main chat sets `accepted` |
| `task.accepted` callback, then merge | No callback: the main chat merges right after the user's agreement, along the unchanged branch path of `references/git-workflow.md` § Git workflow |
| Evidence uploads | No upload step; the main chat shows the evidence acceptance needs in conversation and summarizes it in `.tasks/<id>.md` |
| Feedback on the board | Recorded in `.tasks/<id>.md`, then execute, check and submit again |

## Unchanged

The tiers (`references/tier-models.md` § Tier set); pre-dispatch checks C1–C5 (§ Pre-dispatch checks there); the escalation chain `pure` → `advanced` → `fallback` (a round is a change plus a failed check, whatever the cause), and `design` never falling back (§ Fallback there); dispatch and parallelism (§ Switching models there); the Git workflow, task ids in every commit title and the epic/batch exception; locked check scripts, cumulative regression and the batch cap (`references/acceptance.md` § Acceptance and maintenance practices).
