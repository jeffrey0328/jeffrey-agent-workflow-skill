# Agent instructions

This repository is the **agent-workflow** skill (`name: agent-workflow`).

This skill is **default required**. Agents must attach `/agent-workflow` on the first turn of every conversation and keep following it. Do not wait for Jeffrey to name it.

When Jeffrey says **工作流程 skill**, **工作流 skill**, or **workflow skill**, he means this skill. Not `stride-workbench`. Not `bot-workflow`.

- Put operating workflow in `SKILL.md` and `references/`. Do not invent process beyond what Jeffrey supplied.
- After any update to this skill (or any skill that has a GitHub repo), commit and push to GitHub on the same turn.
- Do not duplicate 任务台 process (`stride-workbench`) or Bot fleet Git (`bot-workflow`) here.
- `local.md` is machine-local and gitignored; start from `local.example.md`.
- Agent-facing markdown stays English. Jeffrey-facing README is Chinese.
- After a pull request is opened, watch CI until merge or close. After merge, sync checkouts.
