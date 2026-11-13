[中文](README.md) · [English](README.en.md)

# agent-workflow

Jeffrey's shared agent operating-workflow skill. Repo is initialized; remaining body TBD.

**Default required:** load on the first turn of every conversation; do not wait to be named.

**Skills with a GitHub repo:** read the current text first; if the topic exists, edit it in place (do not append); then push to GitHub on the same turn. Do not leave updates only local.

**README:** every skill has Chinese `README.md` and English `README.en.md`, linked at the top. Jeffrey only reads README, so every skill update must check both files for missing or outdated claims.

**Everything else in the skill:** English wherever possible. YAML `description` still includes Chinese invoke names so a Chinese-only invoke matches.

- Skill id / frontmatter `name`: `agent-workflow`
- Display name: 工作流程 skill
- Spoken names: **工作流程 skill** / **工作流 skill** / **workflow skill** mean this skill, not the task board and not `bot-workflow`
- Repo: https://github.com/jeffrey0328/jeffrey-agent-workflow-skill (private)

Not a 任务台 skill and not `bot-workflow`. Task-board process stays in `stride-workbench`.

## Install paths

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/agent-workflow` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

## Layout

- `README.md` — Chinese (Jeffrey; GitHub default)
- `README.en.md` — this file
- `SKILL.md` — entry (some operating rules in; rest TBD)
- `references/` — detailed sections (TBD)
- `scripts/` — optional helpers (none yet)
- `local.example.md` → per-machine `local.md`
