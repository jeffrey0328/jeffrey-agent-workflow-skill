# Agent instructions

This repository is the **jeffrey-agent-workflow-skill** skill (`name: jeffrey-agent-workflow-skill`).

This skill is **default required**. Agents must attach `/jeffrey-agent-workflow-skill` on the first turn of every conversation and keep following it. Do not wait for Jeffrey to name it.

Spoken names for this skill live in the YAML `description` of `SKILL.md`. Do not duplicate them here.

- Put operating workflow in `SKILL.md` and `references/`. Do not invent process beyond what Jeffrey supplied.
- After any skill update: read the current text first; if the topic exists, edit it in place (do not append). Then ask Jeffrey whether to push; commit and push to GitHub only after he agrees. If there is no repo yet, give the intended name/URL and ask before creating it.
- Skill shape, README and companion files, 叫法 and file language are decided by `/jeffrey-skills-check-skill`; read its `skill-authoring.md` when creating or editing any skill.
- A product / project repo (not a skill) has two Chinese files: `README.md` (what the project is for) and `DEVLOG.md` (开发日志: how far it has gotten). Everything else in that repo is English. On every project update, check both. Do not add an English README unless Jeffrey asks.
- Do not duplicate 任务台 process (`stride-workbench`) or Bot fleet Git (`bot-workflow`) here.
- `local.md` is machine-local and gitignored; start from `local.example.md`.
- Speak to Jeffrey in his language. After a pull request is opened, watch CI until merge or close. After merge, sync checkouts.
