# Corrections: making a repeated mistake impossible

Read this when the user corrects an agent for something an agent did before, when a review comment recurs, when a new check is being added, or when agent-facing text has grown.

| When | Read |
|---|---|
| The user points out a mistake | § From the first correction |
| A correction repeats | § Fix at the highest level that works |
| A new check is being added | § Prove the check fails first |
| A rule is written, kept or dropped | § The rule table |
| Agent-facing text has grown | § De-prose audit |

## From the first correction (2026-12-11)

Every time the user points out a mistake, ask at once, without waiting for it to repeat, whether it can become a script check, wholly or in part. When it can, build the check in the same change, judging its scope first (2026-12-16): a check that only targets the current project — its own paths, structure or conventions — is stored only inside that project and recorded in the project's `AGENTS.md` rule table (§ The rule table), the enforcement cell naming the script; a check that applies across skills goes in `jeffrey-agent-check-skill` `scripts/run_agent_check.py`; any other check goes in `scripts/` of the skill that owns the work. When only a part can be scripted, script that part and leave the rest as a judgment rule whose table row says why. Say in the report what the check now catches. A mistake that cannot be scripted at all stays a judgment rule, and the report says so.

## Fix at the highest level that works (2026-12-07)

A mistake class counts once it has happened twice. Read recent commits, reverts, review comments and the comments that explain workarounds, group the mistakes into classes, and fix each class at the highest level that works, in this order:

1. **Architecture.** Give each piece of state one owner and each task one supported way; hide internals so the wrong import fails; replace hand-synced lists with one source of truth; delete the old ways and the dead code an agent would copy.
2. **Types.** Make the bad state impossible to write. Where bad code still compiles, add a check rule or a CI gate whose message names the file, type or function to use instead; when the pattern is already common, fail only on a change that adds more.
3. **Tests.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
4. **Prose, last, and only for judgment calls.** Nothing fails when an agent skips it.

Fix the most frequent classes now, one commit each.

## Prove the check fails first (2026-12-07)

Every new check fails on a real past mistake before it is trusted, and the same command runs locally and in CI. An exception goes on the offending line with a reason, an expiry date and the user's approval.

## The rule table (2026-12-07)

The agent instruction file keeps a table that pairs each rule with what enforces it: a markdown table whose header names the rule and what enforces it, one row per rule, and a non-empty enforcement cell in every row. A rule that nothing enforces is written as a judgment call with its reason in the row. The check script reads this table in a project `AGENTS.md` at full depth — a missing table is a review finding, an empty enforcement cell is must-fix, and a cell that names no mechanism is a review finding the agent settles.

When the user corrects an agent, the mistake is fixed and the rule is added; a rule that was already there with nothing enforcing it is a repeat, and is fixed at the highest level in the same change. A rule is dropped once its mistake cannot happen.

## De-prose audit (2026-12-07)

When agent-facing text has grown (root instruction files, rules directories, skills, architecture and spec docs), run the de-prose audit. Its claim classes, its enforce-then-delete step and the test the survivors have to pass live in the sibling `jeffrey-agent-check-skill` `references/de-prose-audit.md`, which owns content audits; this skill keeps the trigger.
