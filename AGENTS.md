# Agent instructions

This repository is the **jeffrey-agent-workflow-skill** skill (`name: jeffrey-agent-workflow-skill`).

This skill is **default required**. Agents must attach `/jeffrey-agent-workflow-skill` on the first turn of every conversation and keep following it. Do not wait for the user to name it.

Spoken names for this skill live in the YAML `description` of `SKILL.md`. Do not duplicate them here.

- Put operating workflow in `SKILL.md` and `references/`. Do not invent process beyond what the user supplied.
- After any skill update: read the current text first; if the topic exists, edit it in place (do not append). Then commit, merge and push as `SKILL.md` § Updating skills says (agent-configuration repositories: the agent does it itself once the check passes; other repositories: ask first). If there is no repo yet, give the intended name/URL and ask before creating it.
- Skill shape, README and companion files, 叫法 and file language are decided by `/jeffrey-agent-check-skill`; read its `common.md` (shared norms: structure principles, language, wording, body writing) and `skill-authoring.md` (skill shape) when creating or editing any skill.
- A product / project repo (not a skill) carries the README pair — `README.md` Chinese (what the project is for) + `README-EN.md` English (same facts, linked both ways) — plus a Chinese `DEVLOG.md` (开发日志: how far it has gotten). Everything else in that repo is English. On every project update, check all three (`SKILL.md` § Projects).
- Do not duplicate 任务台 process (`stride-workbench`) here; Git and merge-request norms are this skill's own (`SKILL.md` § Git workflow, § Pull requests).
- `local.md` is machine-local and gitignored; start from `local.example.md`.
- Speak to the user in the user's language. After a pull request is opened, watch CI until merge or close. After merge, sync checkouts.
