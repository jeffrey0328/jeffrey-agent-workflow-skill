# Corrections: making a repeated mistake impossible

Read this when the user corrects an agent for something an agent did before, when a review comment recurs, when a new check is being added, or when agent-facing text has grown.

| When | Read |
|---|---|
| A correction repeats | § Fix at the highest level that works |
| A new check is being added | § Prove the check fails first |
| A rule is written, kept or dropped | § The rule table |
| Agent-facing text has grown | § De-prose audit |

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

The agent instruction file keeps a table that pairs each rule with what enforces it. When the user corrects an agent, the mistake is fixed and the rule is added; a rule that was already there with nothing enforcing it is a repeat, and is fixed at the highest level in the same change. A rule is dropped once its mistake cannot happen.

## De-prose audit (2026-12-07)

Audit the agent-facing text in scope — root instruction files, rules directories, skills, architecture and spec docs — claim by claim rather than file by file. Every claim is one of three kinds:

- **Restates code, types, package scripts or a rule an existing check already enforces** → delete it.
- **Mechanically enforceable** → convert it into a type, a typed API, a check whose message names the replacement, or a test; verify the new check fails on a real violation, then delete the prose it replaced completely.
- **An irreducible judgment call** → keep it, and keep it short.

An operational, runtime or security rule stays until real enforcing code exists and passes verification; it is never deleted on the strength of a sketch for code that was not inspected or edited. Always-on root files shrink to the survivors no check can catch, and task-specific judgment calls live in on-demand skills or path-scoped rules.

The surviving prose then earns its place on real tasks: pick one or two representative tasks with an objective rubric, write the keep-or-drop rule down before any run, and run each condition in fresh isolated replicates on clean commits that differ only in the text under test (the full current text; domain-only text; minimal root text with no skills). Grade blinded diffs and artifacts only, with a judge model from another vendor. Delete what misses the pre-registered bar, and turn every recurring failure seen across the runs into a check rather than new prose.
