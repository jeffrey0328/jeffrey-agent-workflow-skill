# Agent shapes: conversational and role-based

One skill, one four-tier system, two carriers (writer design, 2026-11-26, open to the user's overrule). The tiers, the rulings and the gates are shared; only what carries the work differs.

- **Conversational app** — opens as many chats as it needs. Every rule in this skill is written in its terms (main chat, new chat, subagent); follow them as written.
- **Role-based app** — work is split into roles; each role has a duty, the projects it takes part in and a fixed model, and one role faces the human and creates or assigns the other roles. Read the rest of the skill through the translation below.

Which shape the current agent app is, and how it creates a role and pins its model, is in its spec (`SKILL.md` § Agent-specific spec index). Until the spec records role-model pinning as verified, the app runs no role mode: stop and report. How a role-based app takes unrelated input (`references/conversation-norms.md` § Unrelated input) is its spec's to state too (2026-11-26).

## Tiers as roles

- **The human-facing role is `advanced`.** It carries every `advanced` duty (`references/tier-models.md` § Tier set). It fixes the problem after two failed `pure` rounds and does no other execution.
- **Every other role carries one tier.** The human-facing role assigns the work and uses the confirmed choice for each new run (`references/tier-models.md` § Recommendation order). A tier may have several roles for parallel tasks.
- **A role's model is fixed at creation**, as a running chat's is (`references/tier-models.md` § Main chat). A different confirmed model takes effect through a new role.

## Translation

| Conversational wording | Role-based reading |
| --- | --- |
| Main chat (`advanced`) | The human-facing `advanced` role |
| New chat or run (`references/tier-models.md` § Switching models) | A fresh session of a role of the needed tier, or a new role |
| Subagent for a second opinion | One short question to a role of the needed tier; the answer returns to the human-facing role |
| Subagent for execution | Assign the task or piece to a `pure` role. For independent pieces, dispatch in parallel using the test in `references/tier-models.md` § Switching models. The results return to the caller |
| Execution run associated with a task | Record the role session or call that holds the task so acceptance and feedback can find it |
| `advanced` takes a problem over after two failed `pure` rounds | The human-facing role fixes it itself; no new role |
| Fallback re-dispatch in a new chat | A fresh `fallback` role session with the re-dispatch brief; the failed roles' session ids go in the task notes |
| `design` revision continues the same subagent or generation session | The `design` role keeps that task's session |
| Every new chat is announced (`references/conversation-norms.md` § Announcing a new chat) | Every role created or assigned is announced: which role, which task, which model |

## Who does what

- **Only the human-facing role dispatches.** It creates and assigns roles, hands out tasks, counts failed rounds, keeps the dispatch record, does the acceptance bookkeeping (board or `references/project-without-board.md`) and is the only role that speaks to the user or asks the user on a card. Every other role finishes its task or stops and reports to it (`references/workflow.md` § When a judgment comes up), within the limits of `references/external-worker.md` § Scope and § Output; a role holding a task may make the parallel-pieces calls of the Translation table for its own task, and creating roles, opening sessions and speaking to the user stay with the human-facing role.
- **Writers stay fixed.** Memory entries, skill files and rule files are written by the human-facing `advanced` role, which announces memory writes (`references/configuration-updates.md` § Memory updates).

## Unchanged in both shapes

The user's per-run model choice and the escalation chain follow `references/tier-models.md`. The project and standalone-chat flows and `references/git-workflow.md` § Git workflow and § Pull requests apply to both shapes.
