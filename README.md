[English](README.md) · [中文](README.zh.md)

# jeffrey-agent-workflow-skill

Jeffrey's shared agent operating-workflow skill. Holds the operating rules Jeffrey supplied, including the end-to-end workflow, start-of-conversation sync, model selection, pull requests, and Rule vs Skill triage with project rules and repo exploration; remaining body TBD.

**Default required:** load on the first turn of every conversation; do not wait to be named.

**Model selection** (global): Claude Sonnet 5.5 (`claude-sonnet-5-5-high`) for non-execution work (design, planning, architecture, execution-logic design); DeepSeek V4.1 Flash 1017 (`deepseek-v41-flash-1017-high`) for executing an approved plan; Sonnet also runs the post-execution check and writes every skill modification (even when the current conversation runs on another model, it dispatches a Sonnet subagent), because a skill binds every agent and is not pure execution. DeepSeek is the cheapest selectable subagent model, and Jeffrey chose it for execution on 2026-11-15, replacing Composer 2.5. A subagent's own claim about its model is not evidence, and neither is the sandbox metadata API (it reports the parent's model, not the subagent's); verify by bc id in the Cursor background run list. See `## Model selection` in `SKILL.md`.

**Workflow** (global): align requirements with Jeffrey → split into tasks → do tasks one at a time → execute (model per **Model selection**) → check on Sonnet → submit for review → merge the PR once review passes; feedback in conversation loops back to execute and check. See `## Workflow` in `SKILL.md`.

**Start of conversation** (global): Cloud VMs boot from a snapshot, so on the first turn fast-forward every checkout you will use (skills and the project repo) to the GitHub default branch, then re-read anything that changed. Read a skill only after the sync is verified as successful, not merely run. See `## Start of conversation` in `SKILL.md`.

**Pull requests** (global): project work is merged by the agent as soon as the 任务台 task is accepted; everything else (skills, other repos, workspace) is merged by the agent once Jeffrey has checked it in conversation. No separate "merge it" message needed. The `task.accepted` webhook triggers the merge automatically (after checking the task belongs to the current project). See `## Pull requests` in `SKILL.md`.

**Rules, Skills and repos** (global): before creating any Rule or Skill, triage which one it is, recommend it, and wait for Jeffrey's confirmation; no files until he confirms. Project rules (`AGENTS.md`, `CLAUDE.md`, `.mdc`) and large-repo exploration are routed from `SKILL.md` to `references/project-rules.md` and `references/repo-exploration.md`, one reference per task. Skill shape and companion files belong to `jeffrey-skills-check-skill`, not here. Skills 总览 (`/skill-review`) and token usage (`/tokenreview`) are global commands, not part of this skill. See `## Rules, Skills and repos` and `## Global commands` in `SKILL.md`.

**Every skill update must be pushed to GitHub** on the same turn. Read the current text first; if the topic exists, edit it in place (do not append). Do not leave updates only local. A skill lives on GitHub. Same on every machine: if there is no repo yet, create it when that is possible; remind Jeffrey only when create actually failed (give the intended name/URL).

**Creating a skill** (do every block): ask Jeffrey for 叫法 first (write them in that skill's `SKILL.md`; do not invent; do not copy into `.mdc`) → English `README.md` (GitHub default) and Chinese `README.zh.md` with a top link to jump to Chinese → English everywhere else → push to GitHub the same turn.

**Every update: check README.** Jeffrey reads the Chinese README. After any skill change, read both `README.md` and `README.zh.md` and update them if incomplete or outdated. Do not skip this.

**Product / project repos** (not skills): Chinese `README.md` says what the project is for; Chinese `DEVLOG.md` (开发日志) records how far it has gotten; everything else is English. Check both on every update. Do not add an English README unless Jeffrey asks.

- Skill id / frontmatter `name`: `jeffrey-agent-workflow-skill`
- Spoken names: see `## Names` in this repo's `SKILL.md`
- Repo: https://github.com/jeffrey0328/jeffrey-agent-workflow-skill (private)

Not a 任务台 skill and not `bot-workflow`. Task-board process stays in `stride-workbench`.

## Install paths

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/jeffrey-agent-workflow-skill` |

One checkout per machine. On Jeffrey's machine it is that path (clone it there if missing). On Cloud the checkout is `/agent/repos/jeffrey-agent-workflow-skill` and that path is a link to it. Do not keep other copies (project hooks, Codex, Bot).

## Layout

- `README.md` — English (this file; GitHub default)
- `README.zh.md` — 中文
- `SKILL.md` — entry (operating rules, workflow, model selection, pull requests and Rule vs Skill triage in; rest TBD)
- `references/` — `rule-vs-skill.md`, `project-rules.md`, `repo-exploration.md`
- `examples/` — `claude-md-adapter.md`, `project-rule-bootstrap.mdc`
- `scripts/` — optional helpers (none yet)
- `local.example.md` → per-machine `local.md`
