# Hand off execution

Use this when a plan is settled and the work is ready for `pure` execution or `design` work. Choose the dispatch route in `references/tier-models.md` § Switching models. The Handoff and verification apply regardless of route; the opening and watching steps below apply when using a new chat. For board dispatch, also follow `stride-workbench` `references/dispatch.md` for board operations.

## When to delegate

The main chat delegates execution with a Handoff and retains the acceptance decision. For failed execution rounds, follow `references/tier-models.md` § Fallback.

- **A 「任务台」 task:** the Handoff (`.stride/<task id>/plan.md`) and the script checks (`checks.json`) were written when the work was split, so delegate right away. A task without a Handoff is not delegated until the Handoff is written. The rules for them are `stride-workbench` § Handoff and checks.
- **Ad-hoc work outside the board:** the main chat writes the Handoff to the plans directory first, then delegates (§ Steps). A short Handoff is fine for a small piece; it still goes through one.

Judgment calls, design decisions, planning and acceptance, and writing memory, rules and skills are not execution. The main chat does them itself, whatever the Handoff size.

When the user asks to continue in a new **main** chat, keep the `advanced` responsibilities and use the user's requested model for that chat. Extend the Handoff with the current project directory, decisions and limits, completed steps with evidence, unresolved items, and where to stop for the user's review. Carry forward the execution-tier choice for delegated pieces. The new main chat picks up from the verified state.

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

1. **Write the Handoff** to `<plans dir>/<task>.md` (the current agent app's plans directory). Give the executor everything it needs to work from the brief and files. Include limits on version bumps, DEVLOG, commit and push where the main chat retains those decisions.
   - **When using the app's in-session execution carrier (subagent or managed worker pool):** follow the current app's spec for that carrier, send the Handoff on the confirmed execution model with the task's assigned directory or isolated workspace, and record the run for follow-up. When it reports back, verify the checks and artifacts as in step 6 before accepting the work. Steps 2–5 apply only to a separate new chat.
2. **Open the prompt once.** Use the current agent app's new-chat procedure with a prompt like: read the plan file and execute its Handoff. Use full paths. Keep the prompt short; long text goes in the plan file.
3. **Confirm the chat has started.** Where the app only pre-fills, tell the user to select the model and send, then wait for the user to confirm the chat was created. Where the app starts the chat itself, use the resulting session record.
4. **Start the watcher in the background** after the chat starts. Watch the returned session, or use the opening time to identify a manually created chat. Notify on the turn-end event only.
5. **Wait for the turn-end event, and only that.** The transcript is written in batches and can stay quiet for many minutes while the chat works (it also stays quiet while the chat waits for the user to approve a tool call). A quiet transcript is not a finished chat. Do not stop the watch on a timeout, and do not start work that touches the same files until the turn-end event arrives. To see progress without the transcript, look at the files the Handoff names.
6. **Verify yourself.** Read the new chat's final report, then run the Handoff's Verify checks yourself and read the code or artifacts the report points to; the report is a claim, not evidence. The turn-end event proves the chat stopped, not that the task worked. Send what failed back to the executor with a new brief; a problem that has failed two rounds moves up (`references/tier-models.md` § Fallback).
7. **Finish.** Do the parts the Handoff left to the parent. For skill-repo changes, commit, merge and push still follow **Updating skills**: the agent does them itself once the check passes. Project-task commits and post-acceptance merges follow `references/git-workflow.md` § Pull requests: the agent merges itself.

## Stride task dispatch

The main chat drives progress, chooses a supported executor via `references/tier-models.md` § Switching models, verifies each result and handles the board updates. The executor implements and checks the task. Keep the execution run associated with the task so feedback goes back to the same executor when the app supports resuming it. Route work that has moved to another tier through that tier's own procedure. Use `stride-workbench` `references/dispatch.md` for claim, callbacks, submission, wrap-up and merge on acceptance; use the current app's spec for its dispatch and monitoring capabilities.

## Multi-variant requests

When the user says a piece of work should happen in 「两个对话分别用 X 和 Y」 (one chat per approach/principle-set), the current chat is the **dispatcher**: open one new chat per approach, give each a self-contained handoff with settled decisions and per-variant file isolation (no overwriting a shared file), keep board writes/outputs/conclusions in the main chat, and independently verify each deliverable before registering it. Do not ask which variant this chat runs, and do not mix principle sets in one chat. Send defects back to the same variant chat.

## Agent-specific procedure

The exact way to open and watch a new chat belongs to each agent app, not to the default branch of this skill. Each app keeps it in its own `<agent>-spec.md` in this folder (on that app's branch; see `SKILL.md` § Agent-specific spec index), with any scripts it needs under `scripts/` on the same branch; placement rules are in `jeffrey-agent-check-skill/references/content-boundaries.md` § Where agent-specific content lives. Read that section first. The rule meets this contract:

- Open the prompt once per chat. Never launch it twice for one chat.
- Where opening only pre-fills, the user creates the chat, picks the model and sends; handoff and watching start only after the user confirms. An app that creates and sends the chat itself (its spec says so) skips this wait.
- The watcher finds the chat by the opening time, not by a baseline taken before the chat exists.
- The transcript may be written in batches, so a quiet watcher is normal.
- If the app cannot pre-fill, write the prompt to a file, give the user the path, and tell the user to paste it into a new chat.

## Watchdog

**Watchdog at 30 minutes (2026-11-24).** A dispatched run (new chat or external CLI job) that has not reported done within 30 minutes of launch must be inspected proactively, never waited on silently: check the log or transcript for recent writes, whether the process is alive, and what the last line was doing. A long wait with no result reads as ignored work. Install a monitor when the job outlives the turn so the check is not left to memory.

## Limits

- The new chat is a separate conversation. It shares nothing with this one except the files you wrote.
- If the chat stops waiting for an approval click, the turn-end event does not arrive. Ask the user whether an approval card is waiting.
- If the current agent app has no new-chat procedure, use the paste-from-file fallback above.
