# Agent instructions

This repository is the **agent-workflow** skill (`name: agent-workflow`).

This skill is **default required**. Agents must attach `/agent-workflow` on the first turn of every conversation and keep following it. Do not wait for Jeffrey to name it.

- Put operating workflow in `SKILL.md` and `references/`. Do not invent process while the body is still a stub.
- Do not duplicate 任务台 process (`stride-workbench`) or Bot fleet Git (`bot-workflow`) here.
- `local.md` is machine-local and gitignored; start from `local.example.md`.
- Agent-facing markdown stays English. Jeffrey-facing README is Chinese.
- After a pull request is opened, watch CI until merge or close. After merge, sync checkouts.
