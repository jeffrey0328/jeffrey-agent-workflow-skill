# End-to-end workflow

| Situation | Read |
| --- | --- |
| Project work needing requirements alignment and a task split, or feedback on that work | § Workflow |
| An executor encounters an open decision, or the main chat faces a judgment-dense question | § When a judgment comes up |
| Starting work or adding scope, including deciding whether it is a short task | § Standalone flow |
| Changes are verified and ready for a delivery decision | § Finish verified work |
| Creating or submitting a 任务台 task: whether the user or the agent accepts it | § Who accepts |

Both flows share the four tiers in `references/tier-models.md` (2026-11-26, four tiers since 2026-12-11): the main chat is `advanced` and plans, judges and accepts but does not execute; every task's execution is `pure`'s, apart from `design` work; a problem that fails twice moves up the chain in § Fallback there. They run in chats on a conversational app and in roles on a role-based app; only the carrier differs (`references/agent-shapes.md`).

## Workflow

Follow these stages in order, from the first requirements discussion through merge:

1. **Align requirements, then settle decisions.** Start the questions yourself, lead with domain knowledge and work through the requirements with the user until agreed. `references/requirements-interview.md` supplies the interview flow; the relevant domain skill supplies what to ask. Before splitting, list every decision execution would otherwise make: scope, architecture, interfaces, libraries or tools, edge-case behavior and anything dependent on the user's environment. Ask the user for the user's decisions until none blocks the split: use question cards for questions with options and numbered conversation for open-ended questions (`references/conversation-norms.md` § Asking the user). Settle and record technical details yourself. Execution should have no decisions left to make.
2. **Split into tasks.** From the agreed requirements, this skill and `stride-workbench` § Split into tasks and § Handoff and checks, make small tasks, each one a piece of work that one executor can finish and one check can accept. Project tasks go on the 任务台, or in the repository when the board is unavailable (`references/project-without-board.md`). Tasks carry no tier mark (2026-12-11). The main chat, which is the `advanced` tier, makes this plan itself: it writes every task's Handoff plan and script checks, and decides project-only check scripts immediately after the split. No further user confirmation is needed after the split: agreement on direction and answers to the decision questions suffice. Iterate an incorrect split, improving this skill and `stride-workbench` toward more automatic splitting.
3. **Schedule independent work together and order the dependencies.** Apply the parallelism test and choose the dispatch route in `references/tier-models.md` § Switching models. For 任务台 project work, the main chat drives progress and associates each run with its task. The current app's spec covers dispatch and monitoring capabilities (`SKILL.md` § Agent-specific spec index). Board operations follow `stride-workbench` `references/dispatch.md`.
4. **Execute.** Send the task to `pure` (`design` work to `design`) with the Handoff written during splitting; where the Handoff is missing, write it first. See `references/delegate-new-chat.md`. An executor encountering a decision not settled in the Handoff stops and reports; see § When a judgment comes up. Before an action whose undo is not obvious, make it reversible first: work on a branch (a worktree only as `references/git-workflow.md` § Git workflow allows), trial-run it and observe what it actually touches, back up what it would destroy, and leave a one-command rollback. Making an action reversible never turns a judgment call into an executor's decision — that still stops and reports.
5. **Check, and move a stuck problem up.** Run a check pass after execution. The executor runs prepared scripts for script-settleable checks (`stride-toolbox` `run_checks.py`); the main chat then checks the work itself (for a human-acceptance task this is only the gate before submitting, § Who accepts): it re-runs the scripts and never takes an executor's "passed" as evidence, and it judges what scripts cannot cover. Where the project has a runnable surface, the check proves the change on the real artifact and the review reads the verification artifacts rather than the diff alone (`references/verification.md`). A problem the executor changed twice without a pass moves up: the main chat takes it over, and if it also fails two rounds it goes to `fallback` (`references/tier-models.md` § Fallback).
6. **Submit for review.** Submit only after checks pass. Project work is accepted on the 任务台; for other work the user agrees in conversation.
7. **Close out verified work.** Follow § Finish verified work and the merge authority in `references/git-workflow.md` § Pull requests. After the merge, archive a separate task chat using the current app's spec.

When the user raises a problem, treat it as feedback: record it, execute against it, check again and resubmit. For project feedback recording, use `stride-workbench` § Feedback.

## Who accepts

Set the 任务台 mode when the task is created and check it again before submitting (2026-11-14, restated 2026-12-22):

| The task | Mode | Who accepts |
|---|---|---|
| Changes what the user sees or operates (interface, interaction, look), asks the user to watch or look at something, chooses a direction, or needs a device or environment only the user has | `agent_human` | The user. The agent submits and stops; it never calls `approve_task` |
| Everything is settled by running a check and leaves the user nothing to look at (tests, build, sync, configuration, document completeness) | `agent_auto` | The main chat |

A task with both kinds of work, such as a code change that also removes a tab, is `agent_human`.

## When a judgment comes up

Nobody guesses a judgment call (2026-11-25). A judgment climbs one level at a time and reaches the user last (2026-12-11):

- **Executor (`pure`):** stop the affected work and report the open decision and the relevant evidence to the main chat. If no main chat is reachable, report the blocker and leave the decision pending; do not assume the judgment role or delegate it yourself.
- **Main chat (`advanced`):** decide first from the requirements and evidence. Seek a second opinion under `references/tier-models.md` § Switching models when needed. If still unsettled or the decision belongs to the user, ask on a card (`references/conversation-norms.md` § Asking the user). Resume execution with the settled decision in the handoff.

## Standalone flow

Project work runs the seven stages of § Workflow. A short task uses the standalone flow below. Both use the work duties and per-run model choice in `references/tier-models.md`.

### Which flow

Before editing or dispatching, decide whether the outcome can be checked as one unit. A bounded update with one acceptance verdict is a short task even if it changes several files or uses several workers. Preserve unfinished checklist items when new work comes in; add the new items and update the existing statuses.

- **Project work** — the requirements genuinely need aligning and splitting into tasks first. Follow § Workflow above; the tasks live on the 任务台, or in the repo's `.tasks/` with no board.
- **Standalone-chat work** — a request that can be executed directly in a conversation, inside or outside a project folder. Working in a project folder alone does not make it project work; the need to split does. Roadmap stages agreed in an interview are project work even when the next request is a short 「把页面改出来」: detect the board, split, and cut a task branch before the first edit.
- **Unsure which:** decide from the intended outcome first. Ask the user only if the answer changes what they receive and cannot be inferred.

### Steps

**Capabilities others have already built.** When the request is such a capability, find existing solutions first, judge from the findings, then execute. Split the duties by what a wrong execution would cost: for a small, contained change a mid-size model finds and judges and a small model executes; for work that touches charges, privacy or several modules a small model finds, the main chat judges and a mid-size model executes. Have a top model write a plan only when design judgment remains after the findings, and confirm that with the user first.

Before executing either flow, inspect the work for independent units and apply `references/tier-models.md` § Switching models. If permitted and useful, dispatch bounded independent units concurrently without waiting for a reminder. A short task still has one acceptance verdict; parallel work inside it stays on the same checklist. Keep dependent or tightly coupled work serial.

1. **The main chat works out the how-to (first).** The user states what is wanted and its requirements even for ad-hoc work; the main chat, as the `advanced` tier, settles every decision the execution would otherwise make, from that plus its own questions (`references/tier-models.md` § Tier set, Which tier applies). There is no tier to judge any more (2026-12-11): everything that changes something is carried out by `pure`, except clickable prototypes and image generation, which are `design`. Where right or wrong is objectively checkable, the main chat writes a locked acceptance script now.
2. **Confirm open decisions, then start.** Follow directions the user has already settled; ask on a card only about decisions still needed to execute. After an interview, the restatement in `references/requirements-interview.md` § Stop and confirm is confirmed before starting.
3. **Record, then execute.** Keep the plan and checks in the conversation unless the owning project defines a short-task store. Dispatch bounded execution per `references/tier-models.md` § Switching models. The main chat writes skills, rules and memory under `references/configuration-updates.md`; independent research, tests and other mechanical work may be delegated. The worker reports open judgments back to the main chat.
4. **Acceptance and closeout.** The main chat re-runs the checks and reads the evidence; where no script exists the user accepts in conversation. Count failures per `references/tier-models.md` § Fallback, then apply § Finish verified work and the applicable merge authority in `references/git-workflow.md` § Pull requests.

### Shared mechanics (pointers only)

| Mechanic | Where |
| --- | --- |
| Per-run model selection, pre-dispatch checks, fallback | `references/tier-models.md` |
| Ways to run work on another model | `references/tier-models.md` § Switching models |
| Merge rules | `references/git-workflow.md` § Pull requests |
| Questions to the user | `references/conversation-norms.md` § Asking the user |

## Finish verified work

When checks pass, state what changed and what was verified. Proactively ask on one card about applicable merge or package actions that remain undecided. Offer only actions the current state permits: merge only, merge and package, package only when an eligible local build can be delivered, or defer. Approval of the implementation plan is not merge or package approval. Automatic merges authorized in `references/git-workflow.md` § Pull requests do not need a second approval; still ask about packaging if it applies. Follow the project's packaging rules. A verification build is not a delivery package; packaging does not authorize publishing or installing. A skill update alone does not require a product package.
