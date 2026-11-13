---
name: agent-workflow
description: >-
  Jeffrey's shared agent workflow (agent-workflow). Stub — operating rules
  to be filled. Use when an agent needs the fleet operating workflow for how
  to start, dispatch, run, and close work. Not a product skill (not Stride
  task-board process, not bot-workflow).
---

# Agent workflow

Shared **operating workflow** skill for Jeffrey's agents (Cursor Cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**Status: initialized. Body TBD — Jeffrey will supply the content. Do not invent process here.**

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
| Cursor | `~/.cursor/skills/jeffrey-agent-workflow-skill` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

## Agent language

Keep Agent-facing instructions in English. Speak to Jeffrey in his language.
