# End-to-end workflow

| Situation | Read |
| --- | --- |
| Project work needing requirements alignment and a task split, or feedback on that work | § Workflow |
| An executor encounters an open decision, or the main chat faces a judgment-dense question | § When a judgment comes up |
| A request needs no split | § Standalone flow |

Both flows share the four tiers in `references/tier-models.md` (2026-11-26, four tiers since 2026-12-11): the main chat is `advanced` and plans, judges and accepts but does not execute; every task's execution is `pure`'s; a problem that fails twice moves up the chain in § Fallback there. They run in chats on a conversational app and in roles on a role-based app; only the carrier differs (`references/agent-shapes.md`).

## Workflow

Follow these stages in order, from the first requirements discussion through merge:

1. **Align requirements, then settle decisions.** Start the questions yourself, lead with domain knowledge and work through the requirements with the user until agreed. `references/requirements-interview.md` supplies the interview flow; the relevant domain skill supplies what to ask. Before splitting, list every decision execution would otherwise make: scope, architecture, interfaces, libraries or tools, edge-case behavior and anything dependent on the user's environment. Ask the user for the user's decisions until none blocks the split: use question cards for questions with options and numbered conversation for open-ended questions (`references/conversation-norms.md` § Asking the user). Settle and record technical details yourself. Execution should have no decisions left to make.
2. **Split into tasks.** From the agreed requirements, this skill and `stride-workbench` § Split into tasks and § Handoff and checks, make small tasks, each one a piece of work that one executor can finish and one check can accept. Project tasks go on the 任务台, or in the repository when the board is unavailable (`references/project-without-board.md`). Tasks carry no tier mark (2026-12-11). The main chat, which is the `advanced` tier, makes this plan itself: it writes every task's Handoff plan and script checks, and decides project-only check scripts immediately after the split. No further user confirmation is needed after the split: agreement on direction and answers to the decision questions suffice. Iterate an incorrect split, improving this skill and `stride-workbench` toward more automatic splitting.
3. **Schedule independent work together and order the dependencies.** Apply the parallelism test and choose the dispatch route in `references/tier-models.md` § Switching models. For 任务台 project work, the main chat drives progress and associates each run with its task. The current app's spec covers dispatch and monitoring capabilities (`SKILL.md` § Agent-specific spec index). Board operations follow `stride-workbench` `references/dispatch.md`.
4. **Execute.** Send the task to `pure` with the Handoff written during splitting; where the Handoff is missing, write it first. See `references/delegate-new-chat.md`. An executor encountering a decision not settled in the Handoff stops and reports; see § When a judgment comes up. Before an action whose undo is not obvious, make it reversible first: work on a branch (a worktree only as `references/git-workflow.md` § Git workflow allows), trial-run it and observe what it actually touches, back up what it would destroy, and leave a one-command rollback. Making an action reversible never turns a judgment call into an executor's decision — that still stops and reports.
5. **Check, and move a stuck problem up.** Run a check pass after execution. The executor runs prepared scripts for script-settleable checks (`stride-toolbox` `run_checks.py`); the main chat then accepts the work itself: it re-runs the scripts and never takes an executor's "passed" as evidence, and it judges what scripts cannot cover. Where the project has a runnable surface, the check proves the change on the real artifact and the review reads the verification artifacts rather than the diff alone (`references/verification.md`). A problem the executor changed twice without a pass moves up: the main chat takes it over, and if it also fails two rounds it goes to `fallback` (`references/tier-models.md` § Fallback).
6. **Submit for review.** Submit only after checks pass. Project work is accepted on the 任务台; for other work the user agrees in conversation.
7. **Merge.** Once review passes, the agent merges the PR (`references/git-workflow.md` § Pull requests). If execution ran in a separate task chat, the main chat archives it using the current app's spec (`SKILL.md` § Agent-specific spec index).

When the user raises a problem, treat it as feedback: record it, execute against it, check again and resubmit. For project feedback recording, use `stride-workbench` § Feedback.

## When a judgment comes up

Nobody guesses a judgment call (2026-11-25). A judgment climbs one level at a time and reaches the user last (2026-12-11):

- **Any run that is not pure execution** (the main chat, a standalone chat): judge it yourself first; ask the user only when you cannot settle it.
- **Executor chat (`pure`) with a parent chat:** stop and report the subjective judgment or open handover point to the parent chat, which judges it. The executor never asks the user directly.
- **Pure-execution run with no parent (a standalone chat):** open a child chat or a subagent to make the judgment and continue with its answer. When the child cannot settle it either, ask the user on a card (`references/conversation-norms.md` § Asking the user).
- **Main chat (`advanced`):** for a judgment it cannot settle, or a judgment-dense question, take a second opinion (`references/tier-models.md` § Switching models, Second opinion). If still unsettled, or if the question concerns the user's own preference rulings, ask the user on a card (`references/conversation-norms.md` § Asking the user).

## Standalone flow

Two flows share one tier set (2026-11-26): **project work** runs the seven stages of § Workflow with the 任务台; **standalone-chat work** runs the four steps below (the main chat works out the how-to, the user confirms it, then record and execute, then acceptance). Both take their models from the same four-tier configuration (`references/tier-models.md`): the main chat is `advanced` and does not execute; the execution is `pure`'s.

### Which flow

- **Project work** — the requirements genuinely need aligning and splitting into tasks first. Follow § Workflow above; the tasks live on the 任务台, or in the repo's `.tasks/` with no board.
- **Standalone-chat work** — a request that can be executed directly in a conversation, inside or outside a project folder. Working in a project folder alone does not make it project work; the need to split does. Roadmap stages agreed in an interview are project work even when the next request is a short 「把页面改出来」: detect the board, split, and cut a task branch before the first edit.
- **Unsure which:** ask one question — could it finish as one task with one acceptance verdict? Yes → standalone chat. No → project work.

### Steps

1. **The main chat works out the how-to (first).** The user states what is wanted and its requirements even for ad-hoc work; the main chat, as the `advanced` tier, settles every decision the execution would otherwise make, from that plus its own questions (`references/tier-models.md` § Tier set, Which tier applies). There is no tier to judge any more (2026-12-11): everything that changes something is carried out by `pure`, except image generation, which is `design`. Where right or wrong is objectively checkable, the main chat writes a locked acceptance script now.
2. **Confirm with the user, then start.** The main chat tells the user the how-to on a card and begins only after the user confirms. A `pure` run that meets a judgment call returns it to the main chat, never settles it itself.
3. **Record, then execute.** The main chat records the how-to and the script (when there is one). Inside a project folder they go into the project's `.tasks/` as an `S` entry (2026-11-26; `references/project-without-board.md` § Task store). Outside any project the record stays in the conversation, and the main-chat-written script goes with the session outputs. Dispatch to `pure` using `references/tier-models.md` § Switching models and hand off that record per `references/delegate-new-chat.md`. A judgment the record and the script do not settle stops and reports (§ When a judgment comes up).
4. **Acceptance and merge.** The main chat re-runs the script checks itself and reads the result; where no script exists the user accepts in conversation. Failed rounds count per `references/tier-models.md` § Fallback: script-settled where the main chat wrote a script, the user's declared failures where none exists. The merge follows `references/git-workflow.md` § Pull requests, non-project row. Acceptance practices: `references/acceptance.md`.

### Shared mechanics (pointers only)

| Mechanic | Where |
| --- | --- |
| Tier values, layering, pre-dispatch checks, fallback | `references/tier-models.md` |
| Ways to run work on another model | `references/tier-models.md` § Switching models |
| Merge rules | `references/git-workflow.md` § Pull requests |
| Questions to the user | `references/conversation-norms.md` § Asking the user |
