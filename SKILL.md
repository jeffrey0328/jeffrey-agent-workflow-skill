---
name: agent-workflow
description: >-
  ALWAYS load at the start of every conversation. Do not wait to be asked.
  工作流程 skill / 工作流 skill / workflow skill / agent-workflow is Jeffrey's
  shared operating workflow. Required default. Not stride-workbench, not
  bot-workflow.
---

# Agent workflow

Shared **operating workflow** skill for Jeffrey's agents (Cursor Cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**Default required.** Load this skill on the first turn of every conversation. Do not wait for Jeffrey to name `/agent-workflow`. Later turns in the same conversation keep following it and do not attach it again.

**Name.** When Jeffrey says **工作流程 skill**, **工作流 skill**, or **workflow skill**, he means **this** skill (`agent-workflow`, repo `jeffrey-agent-workflow-skill`). He does not mean `stride-workbench` or `bot-workflow`.

**Status:** default-required; operating rules below. Remaining workflow body TBD — do not invent process beyond what Jeffrey supplied.

## Updating skills that have a GitHub repo

If a skill has its own GitHub repository, **every update must be pushed to GitHub on the same turn**. Do not wait for Jeffrey to say push.

**Edit the original, do not append.** Before changing a skill, read the current `SKILL.md` (and related files). If the topic already exists, update or iterate that passage **in place**. Do not add a new block at the end. Append only when that topic does not exist yet.

Then:

1. Edit the **canonical git repo** of that skill (the GitHub checkout), not only a copy under `~/.cursor/skills` or a product tree.
2. Read `README.md` and `README.en.md`. Jeffrey only reads README. Update both if this change makes them incomplete or outdated. Keep the two files in sync and linked to each other.
3. Commit the change in that skill repo.
4. `git push` to GitHub before the turn ends. Local-only or symlink-only updates are not done.
5. If `~/.cursor/skills/<name>` is a symlink, commit and push the repo it points to.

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
| `README.md` | Chinese README (Jeffrey; GitHub default) |
| `README.en.md` | English README; linked from `README.md` |
| `SKILL.md` | This file — route + (later) workflow |
| `references/` | Detailed sections, added as content lands |
| `scripts/` | Optional helpers, none yet |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## Install paths

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/agent-workflow` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

## Language and skill format

Speak to Jeffrey in his language. Inside a skill, write **English** wherever possible (`SKILL.md`, `AGENTS.md`, `references/`, `DEVLOG.md`, headings, body).

YAML `description` is English and also lists Jeffrey's Chinese invoke names (工作流程 skill, 工作流 skill, 查回调, 拍任务, and so on) so a Chinese-only invoke still matches.

**README (every skill):** two files that link to each other:

- `README.md` — Chinese (Jeffrey reads this; GitHub default)
- `README.en.md` — English

Language switch at the top of each: `[中文](README.md) · [English](README.en.md)`.

Jeffrey only reads README. On every skill update, check both README files and fix missing or outdated claims. Do not ship a skill change whose README is stale.

This applies to every skill.
