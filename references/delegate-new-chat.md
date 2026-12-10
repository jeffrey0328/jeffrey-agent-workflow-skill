# Hand pure execution or a Stride task to a new chat

Use this for **pure execution**: the plan is decided and what is left is carrying it out (copy, move, edit, run, report). The executor is a new chat, never a subagent: task-sized work changes model only through a new chat (`references/tier-models.md` § Switching models); only small pieces cut out of work — by the main chat, or by the task chat for its own task — may run as a subagent batch, per that section's way 2. Where the app can only pre-fill, the user starts that chat on the model the user picks. Stride task dispatch: how to mark the task chat, open it, pick its model, watch it and hand it back is agent-specific — read the current agent app's spec (`SKILL.md` § Agent-specific spec index). The board flow (claim, callbacks, wrap-up) is `stride-workbench` `references/dispatch.md`. How a new chat is opened and watched is specific to each agent app: see **Agent-specific procedure**.

## When to delegate

Delegate only pure execution. Three cases qualify. Case 3 is the normal one for project work on the 「任务台」; cases 1 and 2 cover ad-hoc work outside it.

1. **No thinking needed.** Delegate right away, without comparing Handoff cost, when the task needs no judgment and no plan drawn up beforehand. All of these hold:
   - The edit is already explicit (what to change, where, to what).
   - Nothing has to be decided or designed before starting.
   - One test or check run after the work tells whether the result is right.
2. **Plan decided, Handoff cheaper.** Any other pure execution (plan decided, only carrying it out is left) goes only when writing the Handoff costs clearly less than doing the work yourself. Estimate both first.
   - If you already know the exact edits, or the Handoff would have to spell out every step, path, and check, the Handoff is about as much work as the task (or more). Do it yourself.
   - Mechanical work with a short Handoff (copy, move, rename, bulk edit, run and report) goes.
3. **A 「任务台」 task tagged `纯执行`.** Delegate right away, without comparing Handoff cost: the advanced model already made the decisions, wrote the Handoff (`.stride/<task id>/plan.md`) and the script checks (`checks.json`) when it split the work, so the cost was paid there. The tag and its rules are `stride-workbench` § Handoff and checks. A tagged task without a Handoff is not delegated until the Handoff is written.

Judgment calls, design, and skill edits are not pure execution. The parent does them, whatever the Handoff size.

## What each piece does

| Piece | Where | Role |
| --- | --- | --- |
| Handoff plan | `<plans dir>/<task>.md` (the current agent app's plans directory) | The task: Goal, Paths, Steps, Limits, Verify. One file per task. It also carries the worker rules (below), so no separate agent file is needed. |
| Open the chat | The current agent app's new-chat procedure | Pre-fills a prompt into a new chat. |
| Watch the chat | The current agent app's new-chat procedure | Waits for the new chat to appear, then for its turn-end event (see the current agent app's spec). |

## Worker rules (put these at the top of every Handoff)

- Follow the Handoff step by step. Touch only the listed paths.
- Delete or overwrite a file only after the step before it is verified.
- If a step lacks a path or a choice, stop there and report it. Do not guess.
- No commit, push, version bump, or `DEVLOG` edit unless the Handoff names it.
- Finish with a short Chinese report: what was done, the Verify output, and anything not done.

## Steps

1. **Write the Handoff** to `<plans dir>/<task>.md` (the current agent app's plans directory). Put everything the other chat needs there; it does not see this conversation. Limits name what it must not do (version bumps, DEVLOG, commit, push) when the parent keeps those.
2. **Open the prompt once.** Use the current agent app's new-chat procedure with a prompt like: read the plan file and execute its Handoff. Use full paths. Keep the prompt short; long text goes in the plan file.
3. **Tell the user** to create the new chat, pick the model, and send. Opening only pre-fills: it cannot create the chat, send, or set a model. Then stop. Do not hand anything over and do not start watching until the user says the chat is created.
4. **Start the watcher in the background** after the user confirms. It must find a chat created after the opening time, so it works although the chat already exists. Notify on the turn-end event only.
5. **Wait for the turn-end event, and only that.** The transcript is written in batches and can stay quiet for many minutes while the chat works (it also stays quiet while the chat waits for the user to approve a tool call). A quiet transcript is not a finished chat. Do not stop the watch on a timeout, and do not start work that touches the same files until the turn-end event arrives. To see progress without the transcript, look at the files the Handoff names.
6. **Verify yourself.** Read the new chat's final report, then run the Handoff's Verify checks. The turn-end event proves the chat stopped, not that the task worked. Fix or redo what failed.
7. **Finish.** Do the parts the Handoff left to the parent. For skill-repo changes, commit, merge and push still follow **Updating skills**: the agent does them itself once the check passes. Project-task commits and post-acceptance merges follow `SKILL.md` § Pull requests: the agent merges itself.

## Stride tasks: one chat per task

Every 「任务台」 task runs in a new chat of its own. One **main chat** drives the progress: it claims tasks on the board, opens the task chats, and does the 「任务台」 ticking and submission; it does not execute tasks itself. The task chat owns execution, checks and submission. **Judge the tier of every follow-up piece before sending it:** a same-tier follow-up returns to the original task chat; a follow-up whose tier differs from the task's original dispatch (e.g. a mechanical fix on an `advanced` design task) opens a **new chat** on that tier's model with a handoff file — never stuff it into the original chat. The host verifies each result itself and does the board writes. The execution details — tier mark, handoff prerequisite, opening the chat, model selection, watching to the turn end and verifying — are agent-specific and live in the current agent app's spec (`SKILL.md` § Agent-specific spec index). This dispatch division is this skill's; how to operate the stride tool itself (claim, callbacks, wrap-up, merge on acceptance) is `stride-workbench` `references/dispatch.md`.

## Multi-variant requests

When the user says a piece of work should happen in 「两个对话分别用 X 和 Y」 (one chat per approach/principle-set), the current chat is the **dispatcher**: open one new chat per approach, give each a self-contained handoff with settled decisions and per-variant file isolation (no overwriting a shared file), keep board writes/outputs/conclusions in the main chat, and independently verify each deliverable before registering it. Do not ask which variant this chat runs, and do not mix principle sets in one chat. Send defects back to the same variant chat.

## Agent-specific procedure

The exact way to open and watch a new chat belongs to each agent app, not to the default branch of this skill. Each app keeps it in its own `<agent>-spec.md` in this folder (on that app's branch; see `SKILL.md` § Agent-specific spec index), with any scripts it needs under `scripts/` on the same branch; placement rules are in `jeffrey-agent-check-skill/references/content-boundaries.md` § Where agent-specific content lives. Read that section first. The rule meets this contract:

- Open the prompt once per chat. Never launch it twice for one chat.
- Where opening only pre-fills, the user creates the chat, picks the model and sends; handoff and watching start only after the user confirms. An app that creates and sends the chat itself (its spec says so) skips this wait.
- The watcher finds the chat by the opening time, not by a baseline taken before the chat exists.
- The transcript may be written in batches, so a quiet watcher is normal.
- If the app cannot pre-fill, write the prompt to a file, give the user the path, and tell the user to paste it into a new chat.
- **Watchdog at 30 minutes (2026-11-24).** A dispatched run (new chat or external CLI job) that has not reported done within 30 minutes of launch must be inspected proactively, never waited on silently: check the log or transcript for recent writes, whether the process is alive, and what the last line was doing. A long wait with no result reads as ignored work. Install a monitor when the job outlives the turn so the check is not left to memory.

## Limits

- The new chat is a separate conversation. It shares nothing with this one except the files you wrote.
- If the chat stops waiting for an approval click, the turn-end event does not arrive. Ask the user whether an approval card is waiting.
- If the current agent app has no new-chat procedure, use the paste-from-file fallback above.
