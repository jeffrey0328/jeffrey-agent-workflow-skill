# Hand pure execution to a new chat

Use this for **pure execution**: the plan is decided and what is left is carrying it out (copy, move, edit, run, report). A subagent cannot switch model here, so the executor is a new chat that Jeffrey starts on the model he picks, on the desktop agent app.

## When to delegate

Delegate only pure execution. Two cases qualify.

1. **No thinking needed.** Delegate right away, without comparing Handoff cost, when the task needs no judgment and no plan drawn up beforehand. All of these hold:
   - The edit is already explicit (what to change, where, to what).
   - Nothing has to be decided or designed before starting.
   - One test or check run after the work tells whether the result is right.
2. **Plan decided, Handoff cheaper.** Any other pure execution (plan decided, only carrying it out is left) goes only when writing the Handoff costs clearly less than doing the work yourself. Estimate both first.
   - If you already know the exact edits, or the Handoff would have to spell out every step, path, and check, the Handoff is about as much work as the task (or more). Do it yourself.
   - Mechanical work with a short Handoff (copy, move, rename, bulk edit, run and report) goes.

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

## Limits

- The new chat is a separate conversation. It shares nothing with this one except the files you wrote.
- If the chat stops waiting for an approval click, `TURN_ENDED` does not arrive. Ask Jeffrey whether an approval card is waiting.
- Windows only as written (`Start-Process` for the deeplink). On other systems open the link by hand.
