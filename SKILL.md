---
name: jeffrey-agent-workflow-skill
description: >-
  ALWAYS load at the start of every conversation. Do not wait to be asked.
  工作流程 skill / 工作流 skill / workflow skill / jeffrey-agent-workflow-skill is Jeffrey's
  shared operating workflow. Required default. Not stride-workbench, not
  bot-workflow.
---

# Agent workflow

Shared **operating workflow** skill for Jeffrey's agents (Cursor Cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**Default required.** Load this skill on the first turn of every conversation. Do not wait for Jeffrey to name `/jeffrey-agent-workflow-skill`. Later turns in the same conversation keep following it and do not attach it again.

**Status:** default-required; operating rules below. Remaining workflow body TBD — do not invent process beyond what Jeffrey supplied.

## Names

Spoken names for **this** skill (also in YAML `description` above):

- 工作流程 skill
- 工作流 skill
- workflow skill
- jeffrey-agent-workflow-skill
- `/jeffrey-agent-workflow-skill`

Not `stride-workbench`. Not `bot-workflow`.

**Every skill** records its own spoken names in **its own** `SKILL.md` only: YAML `description` (required for matching) and a `## Names` section. To look up a 叫法, open that skill's `SKILL.md`. Do not copy spoken names into `.mdc` files or into a product `AGENTS.md`. When creating a skill, **ask Jeffrey for 叫法 first** — do not invent them.

**How matching works:** Cursor matches skills from the YAML `description` on each `SKILL.md`. Put every spoken name in that field so a Chinese-only invoke still loads the skill. `.mdc` is not a name catalog.

## Updating skills

**Every skill update must be pushed to GitHub on the same turn.** Do not wait for Jeffrey to say push. A skill lives on GitHub. Local-only or symlink-only updates are not done.

**No repo yet.** Same rule on every machine and every agent (Cloud, desktop, and others). Do not skip create because another environment could not create.

1. **Create** the private GitHub repository. If create is possible, do it — do not only check, and do not remind Jeffrey instead of creating.
2. If create succeeds, push this turn.
3. **Remind Jeffrey only if create actually failed.** Give the intended repo name/URL. Do not treat local-only as done.

**Edit the original, do not append.** Before changing a skill, read the current `SKILL.md` (and related files). If the topic already exists, update or iterate that passage **in place**. Do not add a new block at the end. Append only when that topic does not exist yet.

**Every update: check README.** Read `README.md` (English, GitHub default) and `README.zh.md` (Chinese). Jeffrey reads the Chinese README. Update both if this change makes them incomplete or outdated. Keep the two files in sync. Do not skip this.

Then:

1. Edit the **canonical git repo** of that skill: the GitHub checkout under `~/.cursor/skills/<name>`. Do not keep other copies (no project hook copies, no Codex or Bot copies).
2. Check README as above, then commit the change in that skill repo.
3. `git push` to GitHub before the turn ends. Local-only or symlink-only updates are not done.
4. If `~/.cursor/skills/<name>` is a symlink, commit and push the repo it points to.

This applies to `jeffrey-agent-workflow-skill` (`https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`) and to every other skill.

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
| `README.md` | English README (GitHub default); top link jumps to Chinese |
| `README.zh.md` | Chinese README (Jeffrey) |
| `SKILL.md` | This file — route + (later) workflow |
| `references/` | Detailed sections, added as content lands |
| `scripts/` | Optional helpers, none yet |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## Install paths

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/jeffrey-agent-workflow-skill` |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

Only one copy: the git checkout at `~/.cursor/skills/jeffrey-agent-workflow-skill`. If it is missing on a machine, clone the repo there. Do not keep copies elsewhere (no `/agent/repos`, no project `.cursor/skills`, no Codex or Bot paths).

## Creating and writing a skill

When creating a **new** skill, do these blocks. Do not skip. This applies to every skill.

1. **Ask for 叫法.** Ask Jeffrey what spoken names the skill should answer to. Do not invent 叫法. Write them only in that skill's `SKILL.md` (YAML `description` + `## Names`). Cursor matches on `description`. Do not copy names into `.mdc`.
2. **README.** Write `README.md` in English (GitHub default) and `README.zh.md` in Chinese (Jeffrey reads this). Language switch at the top of each so one click from English jumps to Chinese: `[English](README.md) · [中文](README.zh.md)`.
3. **English everywhere else.** `SKILL.md`, `AGENTS.md`, `references/`, `DEVLOG.md`, headings, body: English wherever possible. YAML `description` still includes this skill's spoken names.
4. **GitHub.** Every skill lives on GitHub. If there is no repo yet, follow **Updating skills**: create it when that is possible; remind Jeffrey only when create failed. Then edit in place, check README, push the same turn.
5. **Every update: check README.** After any skill change, read `README.md` and `README.zh.md` and update them if incomplete or outdated. Jeffrey reads the Chinese README. Do not skip this.

Speak to Jeffrey in his language. On later updates: check README, edit in place, push. Do not ship a skill change whose README is stale.

## Projects

A **product / project** repo (not a skill) has two Chinese files Jeffrey reads. Everything else in that repo is English.

1. **README.md** (Chinese). Introduce what the project is for. Not a progress dump — that belongs in 开发日志.
2. **DEVLOG.md** (开发日志, Chinese). Record how far the work has gotten. Update it when progress changes.

On every project update: check whether `README.md` still describes the project; update `DEVLOG.md` so current progress is not stale. Do not skip this.

Do not add an English skill-style README pair unless Jeffrey asks. Skills use English `README.md` + Chinese `README.zh.md`; projects keep a Chinese `README.md` by default.
