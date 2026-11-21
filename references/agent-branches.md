# Agent base branches and work-branch naming

Jeffrey 2026-11-21. Global mechanics live in `SKILL.md` § Git workflow; this file carries the branch set, naming shape and propagation detail. Applies to every project repository.

## Branch set

| Branch | Role |
|--------|------|
| `main` | Neutral trunk. No agent-specific directories or files. |
| `<agent>/main` | That agent's base branch: trunk content plus its agent-specific files. The working checkout rests here between tasks. |
| `<agent>/task-<task id>-<slug>-<hash4>` | Task work branch (Stride task id), cut from the latest trunk. |
| `<agent>/<slug>-<hash4>` | Non-task work branch (config, docs, fixes with no task), cut from the latest trunk. |

`<hash4>` is the short hash of the trunk commit the branch was cut from — the same shape as the existing `cursor/task-204-design-spec-7e75`-style branches. Examples: `qoder/task-323-group-engine-fix-5d62`, `cursor/main`, `qoder/main`.

## Why work branches cut from the trunk

A branch cut from `<agent>/main` carries that agent's directories; a PR from it into `main` would re-add those directories to the neutral trunk. Cutting from `main` keeps trunk PRs to the work's own changes. The base branch receives the accepted work afterwards through a trunk merge, so it never falls behind.

## Propagation after acceptance

1. Merge the work PR into `main` (squash unless the PR says otherwise).
2. Check out `<agent>/main`, `git pull --ff-only`.
3. `git merge main` — brings the accepted work in while keeping the agent-specific files.
4. Delete the merged work branch (local and remote).

## Agent-specific content

Committed only on `<agent>/main`: for example `.qoder-customize/` on `qoder/main`, `.cursor/` and `.cursor-customize/` on `cursor/main`. Tier-model config is therefore read at the project root on the base-branch checkout; no cross-branch read is needed. Placement principle: `references/project-rules.md` §1.0.

## First-turn sync

The product repository fast-forwards on its base branch, not only on `main`; a checkout resting on `<agent>/main` is the normal state, not a dirty non-default branch. Each agent's spec and the project sync script state their own sync steps.