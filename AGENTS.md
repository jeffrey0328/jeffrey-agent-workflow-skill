# Agent instructions

This repository is the **jeffrey-agent-workflow-skill** skill (`name: jeffrey-agent-workflow-skill`).

This skill is **default required**. Agents must attach `/jeffrey-agent-workflow-skill` on the first turn of every conversation and keep following it. Do not wait for Jeffrey to name it.

Spoken names for this skill live in `SKILL.md` (`## Names` and YAML `description`). Do not duplicate them here.

- Put operating workflow in `SKILL.md` and `references/`. Do not invent process beyond what Jeffrey supplied.
- After any skill update: read the current text first; if the topic exists, edit it in place (do not append); then commit and push to GitHub on the same turn. Every skill lives on GitHub. Local-only updates are not done. Same on every machine: if there is no repo yet, create it when that is possible; remind Jeffrey only when create actually failed (give the intended name/URL).
- On that same turn, read `README.md` (English, GitHub default) and `README.zh.md` (Chinese) and update any missing or outdated claims. Jeffrey reads the Chinese README. Keep the two files in sync, with a top link from English to Chinese.
- When creating a skill, follow **Creating and writing a skill** in `SKILL.md`: ask Jeffrey for 叫法 first, write English `README.md` + Chinese `README.zh.md`, English everywhere else, push to GitHub the same turn. Every later update must check whether README needs to change.
- Inside the skill, write English wherever possible. Each skill keeps its spoken names in its own `SKILL.md` so Cursor can match on `description`. Do not copy names into `.mdc`.
- A product / project repo (not a skill) has two Chinese files: `README.md` (what the project is for) and `DEVLOG.md` (开发日志: how far it has gotten). Everything else in that repo is English. On every project update, check both. Do not add an English README unless Jeffrey asks.
- Do not duplicate 任务台 process (`stride-workbench`) or Bot fleet Git (`bot-workflow`) here.
- `local.md` is machine-local and gitignored; start from `local.example.md`.
- Speak to Jeffrey in his language. After a pull request is opened, watch CI until merge or close. After merge, sync checkouts.
