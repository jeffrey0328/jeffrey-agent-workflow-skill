# Chat workflow: standalone-chat work

Two flows share one tier set (the user 2026-11-26): **project work** runs the seven stages of `SKILL.md` § Workflow with the 任务台; **standalone-chat work** runs the four steps below. Both take their models from the same seven-tier configuration (`references/tier-models.md`).

## Which flow

- **Project work** — the requirements genuinely need aligning and splitting into tasks first. Follow `SKILL.md` § Workflow; the tasks live on the 任务台, or in the repo's `.tasks/` with no board.
- **Standalone-chat work** — a request that can be executed directly in a conversation, inside or outside a project folder. Working in a project folder alone does not make it project work; the need to split does.
- **Unsure which:** ask one question — could it finish as one task with one acceptance verdict? Yes → standalone chat. No → project work.

## Steps

1. **Host testability call (first).** The host places the work itself, without asking the user and without a card: right or wrong objectively settleable by a locked acceptance script → `pure`; judgment, taste, restoration or a choice between viable solutions → `advanced` (`references/tier-models.md` § Tier set, Which tier applies).
2. **`rework` triage, only when unsure.** When the host cannot tell how the work should be done or which tier fits, it sends the request to the `rework` model by one of the legal ways in `references/tier-models.md` § Switching models (a new run, or a pinned subagent where the app's spec has verified it). The `rework` model settles how to do it and the tier; when it lands on `pure`, it also writes the lockable acceptance script or checks for that work.
3. **Record, then execute.** The host records the how-to, the tier and the script (when `pure`). Inside a project folder they go into the project's `.tasks/` as an `S` entry (the user 2026-11-26; `references/project-without-board.md` § Task store). Outside any project the record stays in the conversation, and the `rework`-written script goes with the session outputs. Execution runs on the decided tier and follows that record. A judgment the record and the script do not settle stops and reports (`SKILL.md` § Workflow › When a judgment comes up).
4. **Acceptance and merge.** Acceptance is the script checks where they exist, plus the user in conversation. Failed rounds count per `references/tier-models.md` § Fallback: script-settled where the triage wrote a script, the user's declared failures where none exists. The merge follows `SKILL.md` § Pull requests, non-project row.

## Shared mechanics (pointers only)

| Mechanic | Where |
| --- | --- |
| Tier values, layering, pre-dispatch checks, fallback | `references/tier-models.md` |
| Ways to run work on another model | `references/tier-models.md` § Switching models |
| Merge rules | `SKILL.md` § Pull requests |
| Questions to the user | `SKILL.md` § Asking the user |
