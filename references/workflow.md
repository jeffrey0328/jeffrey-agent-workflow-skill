# End-to-end workflow

| Situation | Read |
| --- | --- |
| Project work needing requirements alignment and a task split, or feedback on that work | § Workflow |
| An executor encounters an open decision, or the main chat faces a judgment-dense question | § When a judgment comes up |
| A request needs no split | `references/chat-workflow.md` |

Both flows share the four tiers in `references/tier-models.md` (2026-11-26, four tiers since 2026-12-11): the main chat is `advanced` and plans, judges and accepts but does not execute; every task's execution is `pure`'s; a problem that fails twice moves up the chain in § Fallback there. They run in chats on a conversational app and in roles on a role-based app; only the carrier differs (`references/agent-shapes.md`).

## Workflow

Follow these stages in order, from the first requirements discussion through merge:

1. **Align requirements, then settle decisions.** Start the questions yourself, lead with domain knowledge and work through the requirements with the user until agreed. `references/requirements-interview.md` supplies the interview flow; the relevant domain skill supplies what to ask. Before splitting, list every decision execution would otherwise make: scope, architecture, interfaces, libraries or tools, edge-case behavior and anything dependent on the user's environment. Ask the user for the user's decisions until none blocks the split: use question cards for questions with options and numbered conversation for open-ended questions (`references/conversation-norms.md` § Asking the user). Settle and record technical details yourself. Execution should have no decisions left to make.
2. **Split into tasks.** From the agreed requirements, this skill and `stride-workbench` § Split into tasks and § Handoff and checks, make small tasks, each one a piece of work that one executor can finish and one check can accept. Project tasks go on the 任务台, or in the repository when the board is unavailable (`references/project-without-board.md`). Tasks carry no tier mark (2026-12-11). The main chat, which is the `advanced` tier, makes this plan itself: it writes every task's Handoff plan and script checks, and decides project-only check scripts immediately after the split. No further user confirmation is needed after the split: agreement on direction and answers to the decision questions suffice. Iterate an incorrect split, improving this skill and `stride-workbench` toward more automatic splitting.
3. **Run tasks one after another, or side by side when they share no file.** Tasks that never touch the same file may be split and run at the same time; tasks that touch a file in common run one after another. Complete each task through the remaining stages. For 任务台 project work, one main chat drives progress and starts a fresh chat for every task with a marked prompt. Opening the task chat, model selection, monitoring, claim timing and the dispatch chain are agent-specific: consult the current app's spec via the hub's § Agent-specific spec index. `references/tier-models.md` defines the four tiers (`advanced` 高级, `pure` 执行, `design` 设计出图, `fallback` 兜底), their model configuration layers and pre-dispatch checks; its § Switching models gives the two legal switches, a new chat or a model-pinned subagent. Board dispatch is `stride-workbench` `references/dispatch.md`.
4. **Execute.** The main chat does not execute (2026-12-11). Every task goes to a new run on the `pure` tier with the Handoff written during splitting; a task whose Handoff is not written yet waits until it is. See `references/delegate-new-chat.md`. An executor encountering a decision not settled in the Handoff stops and reports; see § When a judgment comes up. Before an action whose undo is not obvious, make it reversible first: work on a branch (a worktree only as `references/git-workflow.md` § Git workflow allows), trial-run it and observe what it actually touches, back up what it would destroy, and leave a one-command rollback. Making an action reversible never turns a judgment call into an executor's decision — that still stops and reports.
5. **Check, and move a stuck problem up.** Run a check pass after execution. The executor runs prepared scripts for script-settleable checks (`stride-toolbox` `run_checks.py`); the main chat then accepts the work itself: it re-runs the scripts and never takes an executor's "passed" as evidence, and it judges what scripts cannot cover. Where the project has a runnable surface, the check proves the change on the real artifact and the review reads the verification artifacts rather than the diff alone (`references/verification.md`). A problem the executor changed twice without a pass moves up: the main chat takes it over, and if it also fails two rounds it goes to `fallback` (`references/tier-models.md` § Fallback).
6. **Submit for review.** Submit only after checks pass. Project work is accepted on the 任务台; for other work the user agrees in conversation.
7. **Merge.** Once review passes, the agent merges the PR (hub § Pull requests). Afterwards the main chat archives the task chat using the mechanism in the current app's spec (hub § Agent-specific spec index).

When the user raises a problem, treat it as feedback: record it, execute against it, check again and resubmit. For project feedback recording, use `stride-workbench` § Feedback.

## When a judgment comes up

Nobody guesses a judgment call (2026-11-25). A judgment climbs one level at a time and reaches the user last (2026-12-11):

- **Any run that is not pure execution** (the main chat, a standalone chat): judge it yourself first; ask the user only when you cannot settle it.
- **Executor chat (`pure`) with a parent chat:** stop and report the subjective judgment or open handover point to the parent chat, which judges it. The executor never asks the user directly.
- **Pure-execution run with no parent (a standalone chat):** open a child chat or a subagent to make the judgment and continue with its answer. When the child cannot settle it either, ask the user on a card (hub § Asking the user).
- **Main chat (`advanced`):** for a judgment it cannot settle, or a judgment-dense question, take a second opinion (`references/tier-models.md` § Switching models, Second opinion). If still unsettled, or if the question concerns the user's own preference rulings, ask the user on a card (hub § Asking the user).
