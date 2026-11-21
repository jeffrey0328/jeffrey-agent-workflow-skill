# Agent base branches and work-branch naming

Jeffrey 2026-11-21. Global mechanics live in `SKILL.md` § Git workflow; this file carries the branch set, naming shape and propagation detail. Applies to every project repository.

## Branch set

| Branch | Role |
|--------|------|
| `main` | Neutral trunk. No agent-specific directories or files. |
| `<agent>/main` | That agent's base branch: trunk content plus its agent-specific files. The working checkout rests here between tasks. |
| `<agent>/task-<task id>-<slug>-<hash4>` | Task work branch, cut from the agent base branch; its merge request targets the base branch. |
| `<agent>/<slug>-<hash4>` | Non-task work branch (config, docs, fixes with no task). Trunk-bound work cuts from the trunk and PRs into the trunk; base-branch-only work cuts from the base branch. |

`<hash4>` is the short hash of the commit the branch was cut from — the same shape as the existing `cursor/task-204-design-spec-7e75`-style branches. Examples: `qoder/task-323-group-engine-fix-5d62`, `cursor/main`, `qoder/main`.

**Canonical wording:** this file is the source of the branch set, naming and propagation mechanics. The Qoder and Cursor specs, the stride-workbench dispatch flow, project `AGENTS.md` files and agent cloud rules restate the same set; when naming or mechanics change, update every carrier in the same change and propagate this file as shared content (trunk plus each base branch).

## Task work flow (base branch first, trunk by cherry-pick)

1. Cut `<agent>/task-<id>-<slug>-<hash4>` from `<agent>/main`; do the work there; open the merge request **into `<agent>/main`**.
2. On acceptance, merge that merge request (squash unless it says otherwise).
3. Trunk propagation: cherry-pick the task's squash commit onto a fresh trunk-cut branch (`<agent>/trunk-<slug>-<hash4>`), open a merge request into `main`, merge it. The cherry-pick carries only the task's changes, so agent-specific files never reach the trunk.
4. Merge `main` back into `<agent>/main` so the base branch carries the accepted trunk state; delete both work branches (local and remote).

**Restoring agent-specific paths on trunk→base merges:** the trunk commit that removed the agent-specific directories deletes them on the base branch too when merged (silently, if the base side did not modify them). Merge with `--no-commit`, restore **only the own agent's** paths from the base side (`git checkout HEAD -- <own paths>`), let other agents' path deletions apply, then commit the merge. Later trunk merges carry no such deletion and need no restore.

A task branch cut from the base branch carries the agent-specific directories; merging it straight into the trunk would re-add them there — hence the cherry-pick step instead of a direct trunk merge.

## Non-task work flow

Trunk-bound: cut `<agent>/<slug>-<hash4>` from `main`, PR into `main`, merge, then merge `main` into `<agent>/main`. Base-branch-only (agent-specific content): cut from `<agent>/main`, PR into `<agent>/main`, merge; no trunk propagation.

## Agent-specific content

Committed only on `<agent>/main`: for example `.qoder-customize/` on `qoder/main`, `.cursor/` and `.cursor-customize/` on `cursor/main`. A base branch carries **only its own agent's** specific files — other agents' directories and spec files must not exist there (Jeffrey 2026-11-21; applies to project, skill and plugin repositories alike). Tier-model config is therefore read at the project root on the base-branch checkout; while a trunk-cut branch is checked out, read it with `git show origin/<agent>/main:<path>`. Placement principle: `references/project-rules.md` §1.0.

## First-turn sync

The product repository fast-forwards on its base branch, not only on `main`; a checkout resting on `<agent>/main` is the normal state, not a dirty non-default branch. Each agent's spec and the project sync script state their own sync steps.

## Skill and plugin repositories (Jeffrey 2026-11-21)

The same branch set applies: `main`, `<agent>/main`, `<agent>/<change slug>` work branches (no task ids there). Agent-specific work (an app spec such as `qoder-spec.md`) is done on that agent's base branch — check out `<agent>/main` and branch `<agent>/<slug>` from it, merge back into `<agent>/main` only. Shared content (SKILL.md, references, anything every agent reads) goes through a work branch cut from `main`, then merges into `main` **and into each agent base branch, one copy each**; the trunk merges shared content only. Create the base branches when first working on a repo that lacks them.