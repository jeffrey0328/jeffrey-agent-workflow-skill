---
name: jeffrey-agent-workflow-skill
description: >-
  ALWAYS load at the start of every conversation. Do not wait to be asked.
  工作流程 skill / 工作流 skill / workflow skill / jeffrey-agent-workflow-skill is Jeffrey's
  shared operating workflow. Required default. Also routes Rule vs Skill
  triage, project rules (AGENTS.md, CLAUDE.md, .mdc) and large-repo
  exploration. Not stride-workbench, not bot-workflow.
---

# Agent workflow

Shared **operating workflow** skill for Jeffrey's agents (Cursor Cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**Default required.** Load this skill on the first turn of every conversation. Do not wait for Jeffrey to name `/jeffrey-agent-workflow-skill`. Later turns in the same conversation keep following it and do not attach it again.

**Status:** default-required; operating rules below, including the end-to-end workflow, start-of-conversation sync, model selection, pull requests, and Rule vs Skill triage with project rules and repo exploration. The end-to-end workflow is in `## Workflow`. Details beyond what is written are TBD — do not invent process beyond what Jeffrey supplied.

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

## Workflow

How a project runs from zero to merged. Follow these stages in order.

1. **Align requirements.** Starting from nothing, the agent works through the requirements with Jeffrey in conversation until they are agreed.
2. **Split into tasks.** Once the requirements are agreed, the agent splits the work into tasks, from the requirements plus this skill and `stride-workbench`. For project work the tasks live on the 任务台. No confirmation from Jeffrey is needed after the split: agreeing the big direction in step 1 is enough. If a split turns out wrong, iterate; the aim is to keep improving this skill and `stride-workbench` so splitting gets more automatic.
3. **Do the tasks one at a time.** Take a task, finish it through the stages below, then take the next.
4. **Execute.** Pick the model by kind of work (see **Model selection**) and do the task.
5. **Check.** When execution is done, run a check pass on the result. Run it on Sonnet (`claude-sonnet-5-5-high`), not on the model that executed.
6. **Submit for review.** Only a task whose check passes goes to review. For project work, review is acceptance on the 任务台. For anything else, review is Jeffrey agreeing in conversation.
7. **Merge.** Once review passes, the agent merges the PR (see **Pull requests**).

If Jeffrey raises a problem in conversation, that is feedback: record it, execute against it, run the check again, then submit again. For project work, recording feedback on the 任务台 is `stride-workbench` § Feedback, not repeated here.

## Updating skills

**Every skill update must be pushed to GitHub on the same turn.** Do not wait for Jeffrey to say push. A skill lives on GitHub. Local-only or symlink-only updates are not done.

**No repo yet.** Same rule on every machine and every agent (Cloud, desktop, and others). Do not skip create because another environment could not create.

1. **Create** the private GitHub repository. If create is possible, do it — do not only check, and do not remind Jeffrey instead of creating.
2. If create succeeds, push this turn.
3. **Remind Jeffrey only if create actually failed.** Give the intended repo name/URL. Do not treat local-only as done.

**Edit the original, do not append.** Before changing a skill, read the current `SKILL.md` (and related files). If the topic already exists, update or iterate that passage **in place**. Do not add a new block at the end. Append only when that topic does not exist yet.

**Every update: check README.** Read `README.md` (English, GitHub default) and `README.zh.md` (Chinese). Jeffrey reads the Chinese README. Update both if this change makes them incomplete or outdated. Keep the two files in sync. Do not skip this.

Then:

1. Edit the **canonical git repo** of that skill: the one GitHub checkout (see **Install paths**; `~/.cursor/skills/<name>` is that checkout, or a link to it on Cloud). Do not keep other copies (no project hook copies, no Codex or Bot copies).
2. Check README as above, then commit the change in that skill repo.
3. `git push` to GitHub before the turn ends. Local-only or symlink-only updates are not done.
4. If `~/.cursor/skills/<name>` is a symlink, commit and push the repo it points to.

This applies to `jeffrey-agent-workflow-skill` (`https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`) and to every other skill.

## Start of conversation

Global rule. A Cloud VM boots from a prebuilt snapshot, so the repositories and skills on it can be hours behind GitHub (checked 2026-11-14: a fresh VM lacked PRs merged the same day, and this skill's newest rules). On the first turn of every conversation, before relying on any skill or project rule:

1. Bring every checkout you will read or change up to the GitHub default branch (`git fetch`, then fast-forward only). That means this skill, other attached skills, and the project repository.
2. Do not fast-forward over uncommitted work or from a non-default branch. Report that in one sentence and continue.
3. If the sync changed this skill or the project's `AGENTS.md`, re-read it before acting.

If the project or environment provides a sync script, run it instead of doing this by hand. It must run before the skill is loaded, so the project's `AGENTS.md` is what triggers it; this section is the reason for it.

Read a skill file only after you have confirmed it is the synced, latest version. Having run the sync is not proof that it worked:

- For each skill checkout, check that `git rev-parse HEAD` equals `origin/<default>` (after the fetch).
- Check that `~/.cursor/skills/<name>` really points at that checkout.
- If either check fails, what you would read is a stale copy. Do not treat it as current rules. Fix the sync first, then read.
- Real case (2026-11-15): a snapshot about 8 hours old still carried the previous execution model (Composer 2.5) although DeepSeek V4.1 Flash 1017 had already been pushed to `main`. A new conversation read the old text as current.

## Model selection

Global rule for every project and every agent. Pick the model by kind of work. Project `AGENTS.md` files and other skills (including `stride-workbench` / `stride-dispatch`) must not carry their own model rules; they point here.

| Kind of work | Model | ID |
| --- | --- | --- |
| Non-execution: design (visual, IA, UX, specs), planning and solution-making, architecture, designing the underlying execution logic, design review | Claude Sonnet 5.5 | `claude-sonnet-5-5-high` |
| Modifying a skill (`SKILL.md`, `references/`, the skill's `README.md`, `AGENTS.md`, `DEVLOG.md`) | Claude Sonnet 5.5 | `claude-sonnet-5-5-high` |
| Execution of an approved plan: implement, wire, test, run | DeepSeek V4.1 Flash 1017 | `deepseek-v41-flash-1017-high` |
| Checking the result after execution (the check pass in **Workflow**) | Claude Sonnet 5.5 | `claude-sonnet-5-5-high` |

- Sonnet decides **what** and **how** (the plan). DeepSeek carries the plan out. Once the plan exists and the remaining work is following it, hand the work to DeepSeek.
- Skill edits are Sonnet work even when the change itself is mechanical: a skill is the rulebook every agent on every machine and model follows, so a wrong edit spreads far beyond one codebase and is not "pure execution" to hand to the execution model. If the conversation that starts the edit runs on another model (for example Composer 2.5), it still dispatches a Sonnet subagent to write the change and does not edit the skill itself.
- Sonnet effort defaults to `high`; the Sonnet 5.5 family also offers `low`, `medium`, `xhigh`, `max` (`claude-sonnet-5-5-<effort>`). Do not change effort unless Jeffrey says so.
- Why DeepSeek for execution: DeepSeek V4.1 Flash 1017 is the cheapest selectable subagent model ($0.3 input / $1.2 output per million tokens, against $0.5 / $2.5 for Composer 2.5). Execution is meant to be pure execution, no deep reasoning. Jeffrey decided on 2026-11-15 to run execution on it, replacing his earlier PR #7 choice of Composer 2.5.
- DeepSeek effort is `none`, `low`, `medium`, `high`, or `max` (`deepseek-v41-flash-1017-<effort>`). The table uses `high`, the same default as Sonnet, so one convention covers both; lowering execution effort was not requested, so do not do it unless Jeffrey says so.
- DeepSeek V4.1 Flash 1017 is selectable as a subagent model (probes on 2026-11-15 started `deepseek-v41-flash-1017-high` and the suffix-less `deepseek-v41-flash-1017`; both answered and ran a Shell tool call, and the subagent model list carries `deepseek-v41-flash-1017-<effort>`).
- Image input for DeepSeek V4.1 Flash 1017 is not verified. Until it is, any step that must read screenshots or images stays with Sonnet.
- A subagent's own report of which model it runs is not evidence. On 2026-11-15 a subagent started as `claude-sonnet-5-5-high` described itself as low effort, and reasoning-effort level cannot be read back from the run transcript. Judge selectability from whether the `model` slug is accepted, never from the subagent's self-description. The obvious next step, querying the sandbox's Cursor metadata API, is a trap: a Cloud subagent shares one sandbox (one pod, one `/run/cursor/api.sock`, i.e. `$CURSOR_AGENT_SOCKET`) with its parent, so that socket describes the parent agent and the parent's current turn. Measured on 2026-11-15 inside a subagent started as `claude-sonnet-5-5-high`: `GET /v1/meta-data/turn/model` returned the parent's model (`deepseek-v41-flash-1017`) and `GET /v1/meta-data/agent/id` returned the parent's bc id, while `$CURSOR_CONVERSATION_ID` returned the subagent's own bc id. Those two values disagree, which makes the socket answer easy to mistake for the subagent's own. Never use anything inside the sandbox to verify a subagent's model; check the run by its bc id in the Cursor background agent run list instead.
- If a model in this table is not selectable in the current environment, do not silently swap in another model. Tell Jeffrey which model is missing and wait.

## Pull requests

Global rule. Jeffrey does not review PRs on GitHub. He accepts work on the 任务台 (project work) or by agreeing with the agent in conversation (everything else). The agent merges the PR itself; do not wait for a separate "merge it" message.

| What the PR is | When to merge | Who merges |
| --- | --- | --- |
| Project work tracked on the 任务台 | As soon as the 任务台 task is accepted (`review_state=accepted` / 通过) | The agent, into `main` |
| Everything else: skill edits, other repositories, workspace or config changes, anything with no 任务台 task | As soon as Jeffrey has checked the change with the agent in conversation and has no objection | The agent, into the repo's default branch |

- Project work: find the PR by task id in its title or body, or by the branch the task used. Squash unless the PR says otherwise. Do this before starting the next task.
- Non-project work: do not look for a 任务台 task. Agree the intent with Jeffrey first (what changes and why). Once he has looked and is fine with it, merge without asking again.
- Callback: when a 任务台 webhook reports `task.accepted`, the woken agent merges the PR right away, then follows the project's own dispatch steps. Nobody has to ask. The webhook itself has no project filter (`project_id` null is normal), so first check whether the accepted task belongs to the current project: take `task_id` / `project_id` from the event, `show_task` it, and compare with the project this repository is tracked as. If it is the current project, find and merge its PR. If it is another project, do nothing.
- Skip the merge only if there is no open PR, it is already merged, or required CI is failing. Say so in one sentence and do not merge around a failing check.
- After a merge, sync every relevant checkout and confirm local HEAD matches the remote (see the repository's `AGENTS.md`).

## Rules, Skills and repos

**Triage before creating.** When Jeffrey asks for behavior guidance, decide Rule or Skill first, recommend one with a one-sentence reason, and wait for his confirmation. Create no files until he confirms. This holds even when the request would also match the built-in `create-rule` or `create-skill`. Criteria and the Rule creation steps: `references/rule-vs-skill.md`.

Read **one** reference per task (Grep `^## ` and read only the needed section); do not preload them.

| User intent | Read first |
| --- | --- |
| Rule vs Skill, 创建规则, `.mdc` | `references/rule-vs-skill.md` |
| Project rules, AGENTS.md, CLAUDE.md, the project rules directory | `references/project-rules.md` |
| Large repo, scan timeout, monorepo, UE explore | `references/repo-exploration.md` |
| Create or edit a Skill (shape, README, Review companions) | `/jeffrey-skills-check-skill` |

Routine UE C++ gameplay goes to `jeffrey-ue-dev-skill`, not here.

## Global commands

These are global commands, not part of any skill. Run them directly.

| Command | Action |
| --- | --- |
| `/skill-review` | Skills 总览 / 体检 (fleet check). With `/<skill>` in the same message: that skill's page only |
| `/tokenreview` | Token usage page |

## Not this skill

| Topic | Where it lives |
| --- | --- |
| 任务台 / Stride split, evidence, auto-process | `stride-workbench` |
| Bot fleet Git / roles / notify | `bot-workflow` |
| Capture, screenshot, local Codex jobs | `agent-toolbox` |
| Skill shape, README and Review companions, `/skill-review` preflight | `jeffrey-skills-check-skill` |
| Product-only rules (checkout, packaging) | that product's `AGENTS.md` |

## Layout

| Path | Role |
| --- | --- |
| `README.md` | English README (GitHub default); top link jumps to Chinese |
| `README.zh.md` | Chinese README (Jeffrey) |
| `SKILL.md` | This file — route, end-to-end workflow, start-of-conversation sync, model selection, pull requests, Rule vs Skill triage |
| `references/` | `rule-vs-skill.md`, `project-rules.md`, `repo-exploration.md` |
| `examples/` | `claude-md-adapter.md`, `project-rule-bootstrap.mdc` (used by `project-rules.md`) |
| `scripts/` | Optional helpers, none yet |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## Install paths

| Fleet | Path |
| --- | --- |
| Cursor | `~/.cursor/skills/jeffrey-agent-workflow-skill` |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

Only one checkout per machine. On Jeffrey's machine it is `~/.cursor/skills/jeffrey-agent-workflow-skill`; if it is missing, clone the repo there. On Cloud it is `/agent/repos/jeffrey-agent-workflow-skill`, and `~/.cursor/skills/jeffrey-agent-workflow-skill` is a link to it (created by the project's sync script). Edit and push in that one checkout. Do not keep other copies (no project `.cursor/skills`, no Codex or Bot paths).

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
