---
name: agent-workflow
description: >-
  每次对话开头必须加载 / ALWAYS load at the start of every conversation. Do not wait
  to be asked. 工作流程 skill / 工作流 skill / workflow skill / agent-workflow
  is Jeffrey's shared operating workflow. Required default.
  不是任务台 skill，不是 bot-workflow / Not stride-workbench, not bot-workflow.
---

# 工作流程 / Agent workflow

Shared **operating workflow** skill for Jeffrey's agents (Cursor Cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**默认必载 / Default required.** Load this skill on the first turn of every conversation. Do not wait for Jeffrey to name `/agent-workflow`. Later turns in the same conversation keep following it and do not attach it again.

**名称 / Name.** When Jeffrey says **工作流程 skill**, **工作流 skill**, or **workflow skill**, he means **this** skill (`agent-workflow`, repo `jeffrey-agent-workflow-skill`). He does not mean `stride-workbench` or `bot-workflow`.

**现状 / Status:** default-required; operating rules below. Remaining workflow body TBD — do not invent process beyond what Jeffrey supplied.

## 更新有 GitHub 仓的 skill / Updating skills that have a GitHub repo

If a skill has its own GitHub repository, **every update must be pushed to GitHub on the same turn**. Do not wait for Jeffrey to say push.

**改原文，不要往文末堆 / Edit the original, do not append.** Before changing a skill, read the current `SKILL.md` (and related files). If the topic already exists, update or iterate that passage **in place**. Do not add a new block at the end. Append only when that topic does not exist yet.

Then:

1. Edit the **canonical git repo** of that skill (the GitHub checkout), not only a copy under `~/.cursor/skills` or a product tree.
2. Commit the change in that skill repo.
3. `git push` to GitHub before the turn ends. Local-only or symlink-only updates are not done.
4. If `~/.cursor/skills/<name>` is a symlink, commit and push the repo it points to.

This applies to `agent-workflow` (`https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`) and to every other skill that has a backing GitHub repo.

## 不是本 skill / Not this skill

| Topic | Where it lives |
| --- | --- |
| 任务台 / Stride split, evidence, auto-process | `stride-workbench` |
| Bot fleet Git / roles / notify | `bot-workflow` |
| Capture, screenshot, local Codex jobs | `agent-toolbox` |
| Skills + Git CLI auth on Jeffrey's machine | `jeffrey-workflow-skill` |
| Product-only rules (checkout, packaging) | that product's `AGENTS.md` |

## 目录 / Layout

| Path | Role |
| --- | --- |
| `SKILL.md` | This file — route + (later) workflow |
| `references/` | Detailed sections, added as content lands |
| `scripts/` | Optional helpers, none yet |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## 安装路径 / Install paths

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/agent-workflow` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

## 用语与 skill 写法 / Language and skill format

Speak to Jeffrey in his language. Agent-facing body of this skill stays English except as required below.

**Every skill** (this one and all others) must use **Chinese and English** in both of:

- YAML `description` — both languages in the same field, so a Chinese-only invoke still matches
- Every heading / title — bilingual, e.g. `## 更新 skill / Updating skills`

Do not write `description` or headings in only one language.
