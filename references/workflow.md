# End-to-end workflow

| Situation | Read |
| --- | --- |
| Project work needing requirements alignment and a task split, or feedback on that work | § Workflow |
| An executor encounters an open decision, or the host faces a judgment-dense question | § When a judgment comes up |
| A request needs no split | `references/chat-workflow.md` |

Both flows share the six tiers in `references/tier-models.md` (2026-11-26). They run in chats on a conversational app and in roles on a role-based app; only the carrier differs (`references/agent-shapes.md`).

## Workflow

Follow these stages in order, from the first requirements discussion through merge:

1. **Align requirements, then settle decisions.** Start the questions yourself, lead with domain knowledge and work through the requirements with the user until agreed. `references/requirements-interview.md` supplies the interview flow; the relevant domain skill supplies what to ask. Before splitting, list every decision execution would otherwise make: scope, architecture, interfaces, libraries or tools, edge-case behavior and anything dependent on the user's environment. Ask the user for the user's decisions until none blocks the split: use question cards for questions with options and numbered conversation for open-ended questions (`references/conversation-norms.md` § Asking the user). Settle and record technical details yourself. Execution should have no decisions left to make.
2. **Split into tasks.** From the agreed requirements, this skill and `stride-workbench` § Split into tasks and § Handoff and checks, make as many small pure-execution tasks and as few advanced tasks as possible. Project tasks go on the 任务台, or in the repository when the board is unavailable (`references/project-without-board.md`). Label each task `执行档位：纯执行` or `执行档位：高级`. The advanced model writes each pure-execution task's Handoff plan and script checks; decide project-only check scripts immediately after the split. No further user confirmation is needed after the split: agreement on direction and answers to the decision questions suffice. Iterate an incorrect split, improving this skill and `stride-workbench` toward more automatic splitting.
3. **Do tasks one at a time.** Complete each task through the remaining stages before taking the next. For 任务台 project work, one main chat drives progress and starts a fresh chat for every task with a marked prompt. Opening the task chat, tier marks, model selection, monitoring, claim timing and the dispatch chain are agent-specific: consult the current app's spec via the hub's § Agent-specific spec index. `references/tier-models.md` defines the six tiers (`host` 调度, `decompose` 拆解, `advanced` 高级, `pure` 纯执行, `design` 设计出图, `fallback` 升级兜底), their model configuration layers and pre-dispatch checks; its § Switching models gives the two legal switches, a new chat or a model-pinned subagent. Board dispatch is `stride-workbench` `references/dispatch.md`.
4. **Execute.** Pure execution can go to a new chat the user starts with the model the user selects. Send a task requiring no thought immediately: an explicit edit with nothing to decide or plan and one test showing right or wrong. Send other pure execution, where the plan is settled and only implementation remains, only when writing the Handoff clearly costs less than doing it yourself. Always send a 任务台 task tagged 纯执行, since its Handoff was prepared during splitting. See `references/delegate-new-chat.md`. An executor encountering a decision not settled in the Handoff stops and reports; see § When a judgment comes up. Before an action whose undo is not obvious, make it reversible first: work on a branch (a worktree only as `references/git-workflow.md` § Git workflow allows), trial-run it and observe what it actually touches, back up what it would destroy, and leave a one-command rollback. Making an action reversible never turns a judgment call into an executor's decision — that still stops and reports.
5. **Check.** Run a check pass after execution. The pure-execution model runs prepared scripts for script-settleable checks (`stride-toolbox` `run_checks.py`); the advanced model judges only what scripts cannot cover. Where the project has a runnable surface, the check proves the change on the real artifact and the review reads the verification artifacts rather than the diff alone (`references/verification.md`).
6. **Submit for review.** Submit only after checks pass. Project work is accepted on the 任务台; for other work the user agrees in conversation.
7. **Merge.** Once review passes, the agent merges the PR (hub § Pull requests). Afterwards the main chat archives the task chat using the mechanism in the current app's spec (hub § Agent-specific spec index).

When the user raises a problem, treat it as feedback: record it, execute against it, check again and resubmit. For project feedback recording, use `stride-workbench` § Feedback.

## When a judgment comes up

Nobody guesses a judgment call (2026-11-25).

- **Pure-execution chat:** stop and report a subjective judgment or an open handover point. The main chat takes the judgment on the `advanced` tier.
- **Main chat (调度):** `host` may use a flash model. For a judgment-dense question, first consult `advanced` through a subagent or a new chat (`references/tier-models.md` § Switching models). If still unsettled, or if the question concerns the user's own preference rulings, ask the user on a card (hub § Asking the user).
