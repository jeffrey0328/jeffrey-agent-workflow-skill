# Hand pure execution to a new chat

Use this for **pure execution**: the plan is decided and what is left is carrying it out (copy, move, edit, run, report). A subagent cannot switch model here, so the executor is a new chat on the desktop agent app — created programmatically with the tier's model where the app supports it; otherwise the agent asks Jeffrey how to proceed and follows his answer. Stride task dispatch uses the same new-chat procedure but keeps its own rules in the Stride plugin's `/stride-dispatch` command. How a new chat is opened and watched is specific to each agent app: see **Agent-specific procedure**.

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
| Open the chat | The current agent app's new-chat procedure | Creates the chat with the tier's model and sends the prompt where supported; otherwise the agent asks Jeffrey how to proceed. |
| Watch the chat (opt-in) | The current agent app's new-chat procedure | Tool, not a default step: when asked, waits for the new chat to appear, then for its turn to end (`TURN_ENDED`). |

## Worker rules (put these at the top of every Handoff)

- Follow the Handoff step by step. Touch only the listed paths.
- Delete or overwrite a file only after the step before it is verified.
- If a step lacks a path or a choice, stop there and report it. Do not guess.
- No commit, push, version bump, or `DEVLOG` edit unless the Handoff names it.
- Finish with a short Chinese report: what was done, the Verify output, and anything not done.

## Steps

1. **Write the Handoff** to `<plans dir>/<task>.md` (the current agent app's plans directory). Put everything the other chat needs there; it does not see this conversation. Limits name what it must not do (version bumps, DEVLOG, commit, push) when the parent keeps those.
2. **Open the prompt once.** Use the current agent app's new-chat procedure with a prompt like: read the plan file and execute its Handoff. Use full paths. Keep the prompt short; long text goes in the plan file.
3. **Tell Jeffrey** what happened, per the agent-specific procedure. If the app created and sent the chat programmatically (auto path), say so in one sentence. If the app cannot create it, ask him how to proceed and follow his answer.
4. **Watch only when asked.** The watcher is a tool, not a default step: start it when the conversation or the governing skill/command requires waiting for the result (verification before continuing, e.g. Stride dispatch). It must find a chat created after the opening time, so it works although the chat already exists. Notify on `TURN_ENDED` only.
5. **When watching, wait for `TURN_ENDED`, and only that.** The transcript is written in batches and can stay quiet for many minutes while the chat works (it also stays quiet while the chat waits for Jeffrey to approve a tool call). A quiet transcript is not a finished chat. Do not stop the watch on a timeout, and do not start work that touches the same files until `TURN_ENDED` arrives. To see progress without the transcript, look at the files the Handoff names.
6. **Verify yourself.** Read the new chat's final report, then run the Handoff's Verify checks. `TURN_ENDED` proves the chat stopped, not that the task worked. Fix or redo what failed.
7. **Finish.** Do the parts the Handoff left to the parent. Commit and push still follow **Updating skills**: ask Jeffrey first.

## Agent-specific procedure

The exact way to open and watch a new chat belongs to each agent app, not to the default branch of this skill. Each app keeps it in its own `<agent>-spec.md` in this folder (on that app's branch; see `SKILL.md` § Agent-specific spec index), with any scripts it needs under `scripts/` on the same branch; placement rules are in `references/rule-vs-skill.md` § Where agent-specific content lives. Read that file first. The rule meets this contract:

- Open the prompt once per chat. Never launch it twice for one chat.
- Where the app creates and sends the chat programmatically, handoff starts right away. Otherwise ask the user how to proceed and follow his answer. Watching is opt-in either way (conversation or governing skill asks for it).
- The watcher finds the chat by the opening time, not by a baseline taken before the chat exists.
- The transcript may be written in batches, so a quiet watcher is normal.
- If the app cannot open a chat, ask the user; when he chooses manual transfer, write the prompt to a file, give him the path, and tell him to paste it into a new chat.

## Limits

- The new chat is a separate conversation. It shares nothing with this one except the files you wrote.
- If the chat stops waiting for an approval click, `TURN_ENDED` does not arrive. Ask Jeffrey whether an approval card is waiting.
- If the current agent app has no new-chat procedure, ask Jeffrey how to proceed.
