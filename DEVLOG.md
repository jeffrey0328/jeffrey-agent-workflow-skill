# DEVLOG

## 2026-11-15

- Model selection: DeepSeek V4.1 Flash 1017 is now a selectable Cloud subagent model again (`deepseek-v41-flash-1017-<effort>` appears in the subagent model list; probes started both `deepseek-v41-flash-1017-high` and the suffix-less slug, and each answered and ran a Shell tool call). Composer 2.5 stays the execution model because Jeffrey chose it in PR #7 (weekly Cursor-model pool instead of prepaid credit), so the earlier "DeepSeek cannot be used" note was corrected in place rather than reverted. Also recorded that a subagent's self-reported model/effort is not evidence; selectability comes from the `model` slug being accepted. Updated both READMEs.
- Model selection: modifying a skill (`SKILL.md`, `references/`, README, `AGENTS.md`, `DEVLOG.md`) now belongs to Sonnet 5.5 (`claude-sonnet-5-5-high`), per Jeffrey. A skill binds every agent on every machine and model, so a wrong edit has a much wider blast radius than ordinary code and is not pure execution for Composer. If the conversation that starts the edit runs on another model (for example DeepSeek V4.1 Flash), it dispatches a Sonnet subagent instead of editing the skill itself. Added a table row before the execution row and a bullet under the table. Updated both READMEs.
- Model selection: execution now uses Composer 2.5 (`composer-2.5`, not Fast) instead of DeepSeek, because a Cloud subagent could not be started on DeepSeek at the time. Composer counts against the weekly Cursor-model pool; a probe subagent on it started fine. Recorded that Composer image input is unverified. Updated both READMEs.
- `## Workflow`: splitting into tasks needs no confirmation from Jeffrey (the agreed big direction is enough; iterate if wrong). Added the feedback loop (record, execute, re-check, re-submit); 任务台 feedback handling stays in `stride-workbench` § Feedback. Updated both READMEs.
- Added `## Workflow` to `SKILL.md`: align requirements with Jeffrey, split into tasks, do tasks one at a time, execute (model per Model selection), check on Sonnet, submit for review, merge the PR once review passes. Added a Sonnet row for the check pass to the Model selection table. Updated both READMEs.
- Wording fix: `## Updating skills` now points at `## Install paths` for the checkout location (Cloud keeps one real checkout under `/agent/repos`, linked from `~/.cursor/skills`), and the Layout row lists start-of-conversation sync.
- Added `## Start of conversation` to `SKILL.md` as a global rule: Cloud VMs boot from a stale snapshot (a fresh VM lacked PRs merged the same day, including this skill's newest rules), so on the first turn fast-forward every checkout in use to the GitHub default branch and re-read what changed. Never fast-forward over uncommitted work or from a non-default branch. Install paths now say the Cloud checkout lives at `/agent/repos/jeffrey-agent-workflow-skill` and `~/.cursor/skills/...` links to it. Updated both READMEs.
- Added `## Pull requests` to `SKILL.md` as a global rule: project work is merged by the agent as soon as the 任务台 task is accepted; non-project work (skills, other repos, workspace) is merged by the agent once Jeffrey has checked it in conversation. No separate merge instruction needed. Also covers the `task.accepted` webhook: the woken agent merges immediately and first checks that the accepted task belongs to the current project (the webhook has no project filter, so an empty webhook `project_id` is normal) and only then merges. Moved here from AgentWorkbench `AGENTS.md`. Updated both READMEs.

## 2026-11-14

- Added `## Model selection` to `SKILL.md` as a global rule: Claude Sonnet 5.5 (`claude-sonnet-5-5-high`) for non-execution work (design, planning, architecture, execution-logic design); DeepSeek V4.1 Flash 1017 (`deepseek-v41-flash-1017`) for executing an approved plan. Project `AGENTS.md` and other skills point here instead of carrying model rules. Updated both READMEs.
- Single-copy rule: the only copy is the git checkout at `~/.cursor/skills/jeffrey-agent-workflow-skill`. Removed the Codex and Bot install paths and the `/agent/repos` and project-hook fallbacks from `SKILL.md`, `README.md`, and `README.zh.md`.
- Renamed the skill id and frontmatter `name` from `agent-workflow` to `jeffrey-agent-workflow-skill`, so it matches the repository name. The invoke command is now `/jeffrey-agent-workflow-skill`. Install paths for Cursor, Codex, and Bot use the same folder name. Spoken names (工作流程 skill, 工作流 skill, workflow skill) are unchanged.
- Projects that referenced the old id (`.cursor/skills/agent-workflow`, `/agent-workflow` in `AGENTS.md`) must be updated to the new name.

## 2026-11-13

- Initialized private skill repo `jeffrey-agent-workflow-skill` (skill id `agent-workflow`).
- `SKILL.md` holds the operating rules Jeffrey supplied; remaining body TBD, do not invent process.
- Default required: attach `/agent-workflow` on the first turn of every conversation; do not wait to be named.
- Every skill update: read current text first (edit in place, do not append); push to GitHub on the same turn. A skill lives on GitHub. Same on every machine: if there is no repo yet, create it when possible; remind Jeffrey only when create actually failed.
- Spoken names live only in each skill's `SKILL.md` (`## Names` + YAML `description`). Cursor matches on `description`. Do not copy names into `.mdc`.
- Creating a skill: ask Jeffrey for 叫法 first; English `README.md` (GitHub default) + Chinese `README.zh.md` (one-click jump); English everywhere else; push to GitHub the same turn. Jeffrey reads the Chinese README; refresh both on every update.
- Product / project repos: Chinese `README.md` (what it is) + Chinese `DEVLOG.md` (how far); everything else English. Check both on every update.
