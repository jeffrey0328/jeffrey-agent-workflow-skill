# Chat workflow: standalone-chat work

Two flows share one tier set (Jeffrey 2026-11-26): **project work** runs the seven stages of `SKILL.md` § Workflow with the 任务台; **standalone-chat work** runs the four steps below (the host judges the tier, Jeffrey confirms it, then record and execute, then acceptance). Both take their models from the same six-tier configuration (`references/tier-models.md`).

## Which flow

- **Project work** — the requirements genuinely need aligning and splitting into tasks first. Follow `SKILL.md` § Workflow; the tasks live on the 任务台, or in the repo's `.tasks/` with no board.
- **Standalone-chat work** — a request that can be executed directly in a conversation, inside or outside a project folder. Working in a project folder alone does not make it project work; the need to split does.
- **Unsure which:** ask one question — could it finish as one task with one acceptance verdict? Yes → standalone chat. No → project work.

## Steps

1. **Host judges the tier (first).** Jeffrey states what he wants and its requirements even for ad-hoc work; the host judges the tier from that plus its own questions (Jeffrey 2026-11-28): right or wrong objectively settleable by a locked acceptance script → `pure`; judgment, taste, restoration in code, design pages or a choice between viable solutions → `advanced` (`references/tier-models.md` § Tier set, Which tier applies). Image generation is `design`.
2. **Confirm with Jeffrey, then start.** The host tells him the how-to and the tier on a card and begins only after he confirms. A `pure` run that meets a judgment call returns it to the host, never settles it itself. When `pure` needs a lockable acceptance script, the host writes it before the run.
3. **Record, then execute.** The host records the how-to, the tier and the script (when `pure`). Inside a project folder they go into the project's `.tasks/` as an `S` entry (Jeffrey 2026-11-26; `references/project-without-board.md` § Task store). Outside any project the record stays in the conversation, and the host-written script goes with the session outputs. Execution runs on the decided tier and follows that record. A judgment the record and the script do not settle stops and reports (`SKILL.md` § Workflow › When a judgment comes up).
4. **Acceptance and merge.** Acceptance is the script checks where they exist, plus Jeffrey in conversation. Failed rounds count per `references/tier-models.md` § Fallback: script-settled where the triage wrote a script, Jeffrey's declared failures where none exists. The merge follows `SKILL.md` § Pull requests, non-project row.

## Shared mechanics (pointers only)

| Mechanic | Where |
| --- | --- |
| Tier values, layering, pre-dispatch checks, fallback | `references/tier-models.md` |
| Ways to run work on another model | `references/tier-models.md` § Switching models |
| Merge rules | `SKILL.md` § Pull requests |
| Questions to Jeffrey | `SKILL.md` § Asking Jeffrey |
