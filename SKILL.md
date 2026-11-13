---
name: agent-workflow
description: >-
  ALWAYS load this skill at the start of every conversation. Do not wait
  to be asked. Jeffrey's shared agent operating workflow (agent-workflow).
  When Jeffrey says 工作流程 skill / 工作流 skill / workflow skill, he means
  this skill. Required default. Not stride-workbench, not bot-workflow.
---

# Agent workflow

Shared **operating workflow** skill for Jeffrey's agents (Cursor Cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**Default required.** Load this skill on the first turn of every conversation. Do not wait for Jeffrey to name `/agent-workflow`. Later turns in the same conversation keep following it and do not attach it again.

**Name.** When Jeffrey says **工作流程 skill**, **工作流 skill**, or **workflow skill**, he means **this** skill (`agent-workflow`, repo `jeffrey-agent-workflow-skill`). He does not mean `stride-workbench` or `bot-workflow`.

**Status:** default-required; first operating rules below. Remaining workflow body TBD — do not invent process beyond what Jeffrey supplied.

## Skills that have a GitHub repo

If a skill has its own GitHub repository, **every update must be pushed to GitHub on the same turn**. Do not wait for Jeffrey to say push.

1. Edit the **canonical git repo** of that skill (the GitHub checkout), not only a copy under `~/.cursor/skills` or a product tree.
2. Commit the change in that skill repo.
3. `git push` to GitHub before the turn ends. Local-only or symlink-only updates are not done.
4. If `~/.cursor/skills/<name>` is a symlink, commit and push the repo it points to.

This applies to `agent-workflow` (`https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`) and to every other skill that has a backing GitHub repo.

## Not this skill

| Topic | Where it lives |
| --- | --- |
| 任务台 / Stride split, evidence, auto-process | `stride-workbench` |
| Bot fleet Git / roles / notify | `bot-workflow` |
| Capture, screenshot, local Codex jobs | `agent-toolbox` |
| Skills + Git CLI auth on Jeffrey's machine | `jeffrey-workflow-skill` |
| Product-only rules (checkout, packaging) | that product's `AGENTS.md` |

## Layout

| Path | Role |
| --- | --- |
| `SKILL.md` | This file — route + (later) workflow |
| `references/` | Detailed sections, added as content lands |
| `scripts/` | Optional helpers, none yet |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## Install paths (planned)

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/agent-workflow` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

## Agent language

Keep Agent-facing instructions in English. Speak to Jeffrey in his language.
