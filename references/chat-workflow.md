# Chat workflow: standalone-chat work

Two flows share one tier set (2026-11-26): **project work** runs the seven stages of `SKILL.md` § Workflow with the 任务台; **standalone-chat work** runs the four steps below (the main chat works out the how-to, the user confirms it, then record and execute, then acceptance). Both take their models from the same four-tier configuration (`references/tier-models.md`): the main chat is `advanced` and does not execute; the execution is `pure`'s.

## Which flow

- **Project work** — the requirements genuinely need aligning and splitting into tasks first. Follow `SKILL.md` § Workflow; the tasks live on the 任务台, or in the repo's `.tasks/` with no board.
- **Standalone-chat work** — a request that can be executed directly in a conversation, inside or outside a project folder. Working in a project folder alone does not make it project work; the need to split does. Roadmap stages agreed in an interview are project work even when the next request is a short 「把页面改出来」: detect the board, split, and cut a task branch before the first edit.
- **Unsure which:** ask one question — could it finish as one task with one acceptance verdict? Yes → standalone chat. No → project work.

## Steps

1. **The main chat works out the how-to (first).** The user states what is wanted and its requirements even for ad-hoc work; the main chat, as the `advanced` tier, settles every decision the execution would otherwise make, from that plus its own questions (`references/tier-models.md` § Tier set, Which tier applies). There is no tier to judge any more (2026-12-11): everything that changes something is carried out by `pure`, except image generation, which is `design`. Where right or wrong is objectively checkable, the main chat writes a locked acceptance script now.
2. **Confirm with the user, then start.** The main chat tells the user the how-to on a card and begins only after the user confirms. A `pure` run that meets a judgment call returns it to the main chat, never settles it itself.
3. **Record, then execute.** The main chat records the how-to and the script (when there is one). Inside a project folder they go into the project's `.tasks/` as an `S` entry (2026-11-26; `references/project-without-board.md` § Task store). Outside any project the record stays in the conversation, and the main-chat-written script goes with the session outputs. Dispatch to `pure` using `references/tier-models.md` § Switching models and hand off that record per `references/delegate-new-chat.md`. A judgment the record and the script do not settle stops and reports (`SKILL.md` § Workflow › When a judgment comes up).
4. **Acceptance and merge.** The main chat re-runs the script checks itself and reads the result; where no script exists the user accepts in conversation. Failed rounds count per `references/tier-models.md` § Fallback: script-settled where the main chat wrote a script, the user's declared failures where none exists. The merge follows `SKILL.md` § Pull requests, non-project row.

## Shared mechanics (pointers only)

| Mechanic | Where |
| --- | --- |
| Tier values, layering, pre-dispatch checks, fallback | `references/tier-models.md` |
| Ways to run work on another model | `references/tier-models.md` § Switching models |
| Merge rules | `SKILL.md` § Pull requests |
| Questions to the user | `SKILL.md` § Asking the user |
