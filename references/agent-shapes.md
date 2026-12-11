# Agent shapes: conversational and role-based

One skill, one four-tier system, two carriers (writer design, 2026-11-26, open to the user's overrule). The tiers, the rulings and the gates are shared; only what carries the work differs.

- **Conversational app** — opens as many chats as it needs. Every rule in this skill is written in its terms (main chat, new chat, subagent); follow them as written.
- **Role-based app** — work is split into roles; each role has a duty, the projects it takes part in and a fixed model, and one role faces the human and creates or assigns the other roles. Read the rest of the skill through the translation below.

Which shape the current agent app is, and how it creates a role and pins its model, is in its spec (`SKILL.md` § Agent-specific spec index). Until the spec records role-model pinning as verified, the app runs no role mode: stop and report. How a role-based app takes unrelated input (`SKILL.md` § Unrelated input) is its spec's to state too (2026-11-26).

## Tiers as roles

- **The human-facing role is `advanced`.** It carries every `advanced` duty (`references/tier-models.md` § Tier set: planning, judgment, acceptance, dispatch, and the fix after two failed `pure` rounds) and runs on the effective `advanced` value. It does no other execution.
- **Every other role carries one tier:** role = that tier's duty + the tier's effective model for the project + the projects the human-facing role assigns it. The `pure`, `design` and `fallback` work is done by roles of those tiers, created or assigned by the human-facing role when the stage needs them. A tier may have several roles for parallel tasks, all on the same effective value.
- **Values per project.** A role's model comes from the effective value (global file ⊕ project override) of the project it serves; a project whose value differs gets its own role. Creating, re-assigning or re-pinning a role is a dispatch: C1–C4 run first (`references/tier-models.md` § Pre-dispatch checks).
- **A role's model is fixed at creation**, as a running chat's is (`references/tier-models.md` § Main chat). A changed tier value takes effect through a new role.

## Translation

| Conversational wording | Role-based reading |
| --- | --- |
| Main chat (`advanced`) | The human-facing `advanced` role |
| Way 1: new chat or run, re-dispatched (`references/tier-models.md` § Switching models) | A fresh session of a role of the needed tier, or a new role |
| Way 2, judgment: subagent pinned to a model | One short question to a role of the needed tier; the answer returns to the human-facing role |
| Way 2, parallel small pieces: a batch of pinned subagents | Several short calls in one round, one piece each, to `pure` roles, made by the human-facing role or by the role holding the task (for its own task's pieces); the results return to the caller, and a task role's results ride in its report to the human-facing role. The disjoint-files condition holds unless the app's spec records that each role session works on its own copy of the files |
| Task chat, one task per chat | The role session holding the task, one task per session |
| `advanced` takes a problem over after two failed `pure` rounds | The human-facing role fixes it itself; no new role |
| Fallback re-dispatch in a new chat | A fresh `fallback` role session with the re-dispatch brief; the failed roles' session ids go in the task notes |
| `design` revision continues the generation session | The `design` role keeps that task's generation session |
| Every new chat is announced (`SKILL.md` § Unrelated input) | Every role created or assigned is announced: which role, which task, which model |

## Who does what

- **Only the human-facing role dispatches.** It creates and assigns roles, hands out tasks, counts failed rounds, keeps the dispatch record, does the acceptance bookkeeping (board or `references/project-without-board.md`) and is the only role that speaks to the user or asks the user on a card. Every other role finishes its task or stops and reports to it (`SKILL.md` § Workflow › When a judgment comes up), within the limits of `references/external-worker.md` § Scope and § Output; a role holding a task may make the parallel-pieces calls of the Translation table for its own task, and creating roles, opening sessions and speaking to the user stay with the human-facing role.
- **Writers stay fixed.** Memory entries, skill files and rule files are written by the human-facing `advanced` role, which announces memory writes (`SKILL.md` § Memory updates; `references/tier-models.md` § Tier set, Not configured here).

## Unchanged in both shapes

Tier values are the user's picks (`references/tier-models.md` § Values); C1–C4 before every dispatch; the escalation chain `pure` → `advanced` → `fallback` after two counted rounds on a problem (a change plus a failed check, whatever the cause), and `design` never falls back (§ Fallback there); the project and standalone-chat flows; `SKILL.md` § Git workflow and § Pull requests.
