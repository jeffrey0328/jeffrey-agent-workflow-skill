# Unattended runs: work that runs while the user is away

Read this when the user asks for work to continue while they are away, when a long task would run without the user watching, or when an automation would start work on an event.

| When | Read |
|---|---|
| Deciding whether a run may be left alone | § Earn the trust first |
| Writing the brief for an unattended run | § The contract |
| Running the loop | § One change, one check, one log row |
| Reading the result afterwards | § The morning audit |
| Starting work from an event | § Event-driven automation |

## Earn the trust first (2026-12-07)

A run is left unattended only when all four hold:

- The user has done the task by hand, or watched an agent do it, so what good looks like is known.
- The agent has the verification means the user would use themselves (`verification.md`).
- Every stage proves its own work and can stop the line when the work misses the bar.
- The user has read a few run records and turned the repeated failures into tools, skills or checks.

Until all four hold, the run stays watched. A loop that is not trusted produces unchecked work faster, and the mess compounds with every iteration.

## The contract (2026-12-07)

The brief carries four things: the **goal**; the **finish condition**, a predicate that can pass or fail (a duration is not a finish condition); the **permissions** the run has without asking; and an **escape hatch** — when genuinely stuck, stop and write up why.

## One change, one check, one log row (2026-12-07)

Each iteration makes the smallest justified change, verifies it against the real artifact, commits when it helped and discards when it did not, and logs one decision row (time, phase, decision, reason, evidence pointer, result). The finish condition never relaxes to declare victory; a plateau means changing approach, not stopping.

## The morning audit (2026-12-07)

The run hands back a decision log the user can read, and a reviewer on a different model family reads the log and the run record. The reply ends with the items that deserve the user's scrutiny, so the user audits decisions rather than the whole run. Merging stays with acceptance: an unattended run verifies and opens the merge request, and never merges on its own.

## Event-driven automation (2026-12-07)

Work that starts on an event (a report to triage, a defect to reproduce, a fix to draft) keeps two rules: every stage can stop the line, and every stage hands over evidence. A stage that decides the report is expected behavior, that cannot reproduce the defect, or that judges the change too risky stops the line — that outcome is useful, because it keeps bad work from reaching the next stage, where it costs more to undo.
