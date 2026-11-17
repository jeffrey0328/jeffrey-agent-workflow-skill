# Hand pure execution or a Stride task to a new chat

Use this for **pure execution**: the plan is decided and what is left is carrying it out (copy, move, edit, run, report). A subagent cannot switch model here, so the executor is a new chat that Jeffrey starts on the model he picks, on the desktop agent app. The same deeplink also starts every Stride task in its own chat: see **Stride tasks**.

## When to delegate

Delegate only pure execution. Three cases qualify. Case 3 is the normal one for project work on the 任务台; cases 1 and 2 cover ad-hoc work outside it.

1. **No thinking needed.** Delegate right away, without comparing Handoff cost, when the task needs no judgment and no plan drawn up beforehand. All of these hold:
   - The edit is already explicit (what to change, where, to what).
   - Nothing has to be decided or designed before starting.
   - One test or check run after the work tells whether the result is right.
2. **Plan decided, Handoff cheaper.** Any other pure execution (plan decided, only carrying it out is left) goes only when writing the Handoff costs clearly less than doing the work yourself. Estimate both first.
   - If you already know the exact edits, or the Handoff would have to spell out every step, path, and check, the Handoff is about as much work as the task (or more). Do it yourself.
   - Mechanical work with a short Handoff (copy, move, rename, bulk edit, run and report) goes.
3. **A 任务台 task tagged 纯执行.** Delegate right away, without comparing Handoff cost: the advanced model already made the decisions, wrote the Handoff (`.stride/<task id>/plan.md`) and the script checks (`checks.json`) when it split the work, so the cost was paid there. The tag and its rules are `stride-workbench` § Handoff and checks. A tagged task without a Handoff is not delegated until the Handoff is written.

Judgment calls, design, and skill edits are not pure execution. The parent does them, whatever the Handoff size.

## What each piece does

| Piece | Where | Role |
| --- | --- | --- |
| Handoff plan | `<plans dir>/<task>.md` (the current agent app's plans directory) | The task: Goal, Paths, Steps, Limits, Verify. One file per task. It also carries the worker rules (below), so no separate agent file is needed. |
| Open the chat | `scripts/open-new-chat.ps1` | Pre-fills a prompt into the agent app chat with the prompt deeplink. |
| Watch the chat | `scripts/watch-new-chat.ps1` | Waits for the new chat to appear, then for its turn to end (`TURN_ENDED`). |

## Worker rules (put these at the top of every Handoff)

- Follow the Handoff step by step. Touch only the listed paths.
- Delete or overwrite a file only after the step before it is verified.
- If a step lacks a path or a choice, stop there and report it. Do not guess.
- No commit, push, version bump, or `DEVLOG` edit unless the Handoff names it.
- Finish with a short Chinese report: what was done, the Verify output, and anything not done.

## Steps

1. **Write the Handoff** to `<plans dir>/<task>.md` (the current agent app's plans directory). Put everything the other chat needs there; it does not see this conversation. Limits name what it must not do (version bumps, DEVLOG, commit, push) when the parent keeps those.
2. **Start the watcher in the background** before Jeffrey sends, so the baseline is taken first. Pass the project's `agent-transcripts` folder and this chat's id as `-SelfId`. Notify on `TURN_ENDED` only.
3. **Open the prompt.** Run `open-new-chat.ps1` with a prompt like: read the plan file and execute its Handoff. Use full paths. Keep the prompt short; long text goes in the plan file.
4. **Wait 10 to 20 seconds, then check the watcher** before you conclude the link did nothing; the new chat can appear after you stop looking. **Tell Jeffrey** to open a new chat, pick the model, and send. The deeplink cannot do those three things: it only pre-fills the chat box of the focused window, it never sends, and it never sets a model. If it filled the wrong chat, ask him to open a new chat and send the link again.
5. **Wait for `TURN_ENDED`, and only that.** The transcript is written in batches and can stay quiet for many minutes while the chat works (it also stays quiet while the chat waits for Jeffrey to approve a tool call). A quiet transcript is not a finished chat. Do not stop the watch on a timeout, and do not start work that touches the same files until `TURN_ENDED` arrives. To see progress without the transcript, look at the files the Handoff names.
6. **Verify yourself.** Read the new chat's final report, then run the Handoff's Verify checks. `TURN_ENDED` proves the chat stopped, not that the task worked. Fix or redo what failed.
7. **Finish.** Do the parts the Handoff left to the parent. Commit and push still follow **Updating skills**: ask Jeffrey first.

## Stride tasks: one chat per task

For project work on the 任务台, every task runs in a new chat of its own. One **main chat** drives the progress and is the only chat that starts task chats; it does not do a task itself.

1. **Pick the next task** (its dependencies are met) and read the mark from the task: the first description line `执行档位：纯执行` gives `【纯执行】`, `执行档位：高级` gives `【高级】`. Do not re-decide it at dispatch; to change a tier, edit that line and tell Jeffrey why. Jeffrey reads the mark to choose the model: a pure-execution model for `【纯执行】`, an advanced model for `【高级】`. A `【纯执行】` task needs its `plan.md` and `checks.json` first (**When to delegate** case 3).
2. **Open the task chat** with `open-new-chat.ps1`. The prompt starts with the mark, then the task: `【纯执行】Stride 任务 <task_id>（项目 <project_id>）：用 show_task 读任务，按 jeffrey-agent-workflow-skill 的 Workflow 第 4 到 6 步做完并提交验收。` Tell Jeffrey to open a new chat, pick the model the mark names, and send (same limits as step 4 above).
3. **The task chat owns the task** from execute through check and submit, and takes feedback on the same task in that same chat until the task is accepted. A new message on the same task is never a reason for another chat. A `【纯执行】` chat follows the executor protocol in `stride-workbench` § Handoff and checks: it follows the Handoff, runs the checks, ticks only what the script reports as passed, and submits only when every check passed and no criterion is left uncovered. When it meets an open decision, a failing check after two rounds, or an uncovered criterion, it stops and reports; the main chat (advanced) takes the task over from there.
4. **The main chat waits** for the `task.accepted` webhook. Merging the PR and moving on follow **Pull requests** in `SKILL.md`. Only after that, repeat from step 1 for the next task.

## Limits

- The new chat is a separate conversation. It shares nothing with this one except the files you wrote.
- If the chat stops waiting for an approval click, `TURN_ENDED` does not arrive. Ask Jeffrey whether an approval card is waiting.
- Windows only as written (`Start-Process` for the deeplink). On other systems open the link by hand.
