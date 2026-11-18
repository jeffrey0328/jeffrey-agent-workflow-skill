[English](README.md) · [中文](README.zh.md)

# jeffrey-agent-workflow-skill

Jeffrey's shared agent operating-workflow skill. Holds the operating rules Jeffrey supplied, including the end-to-end workflow, start-of-conversation sync, pull requests, and Rule vs Skill triage with project rules and repo exploration; remaining body TBD.

**Default required:** load on the first turn of every conversation; do not wait to be named.

**Workflow** (global): align requirements with Jeffrey and settle every decision up front (he is asked the ones that are his, so execution makes no decisions) → split into as many small pure-execution tasks as possible and few advanced ones, each with a Handoff and script checks → do tasks one at a time → execute → check (scripts run by the pure-execution model; the advanced model judges only what no script covers) → submit for review → merge the PR once review passes; feedback in conversation loops back to execute and check. For project work on the 任务台 (Stride), one main chat drives the progress and starts every task in a new chat (how it is opened is the current agent app's own procedure); the prompt begins with a mark, `【纯执行】` or `【高级】`, taken from the task's stored tier (`执行档位`), which the procedure resolves to a model through the tier map (project override first, then the skill default). The task chat keeps the task through feedback until it is accepted. See `## Workflow` in `SKILL.md`, the Stride plugin's `/stride-dispatch` command, and `references/delegate-new-chat.md`.

**Pure execution** (global): a subagent cannot switch model here, so pure execution (plan decided, only carrying it out left) can go to a new chat on the tier's model. Where the current agent app's procedure supports it, the agent creates the chat programmatically (model from the tier map: a project-level config file overrides the skill default, prompt filled and sent, no manual clicks); otherwise it asks Jeffrey how to proceed and follows his answer. Watching the new chat's transcript is a tool, not a default step: the agent starts it when the conversation or the governing skill asks for the result, waits for the turn to end, then verifies the result itself. The exact procedure lives in that agent app's own `<agent>-spec.md` (on its branch of this skill repo), not on the default branch. A task that needs no thinking (the edit is explicit, nothing to decide or plan first, one test shows whether it is right) goes right away; other pure execution goes only when writing the Handoff costs clearly less than doing the work, otherwise the agent does it itself. See `references/delegate-new-chat.md`.

**Start of conversation** (global): Cloud VMs boot from a snapshot, so on the first turn fast-forward every checkout you will use (skills and the project repo) to the GitHub default branch, then re-read anything that changed. Read a skill only after the sync is verified as successful, not merely run. See `## Start of conversation` in `SKILL.md`.

**Git workflow** (global): work in the one project folder (no extra folders or worktrees); never edit the default branch; before each piece of work push any existing changes, branch from the latest default branch, open a PR and merge it, then switch back and update the default branch. See `## Git workflow` in `SKILL.md`.

**Pull requests** (global): project work is merged by the agent as soon as the 任务台 task is accepted; everything else (skills, other repos, workspace) is merged by the agent once Jeffrey has been told in conversation what it holds (each item written out, since he does not read PRs) and agreed. Content he already confirmed in conversation is merged without asking again, then reported in a sentence or two. No separate "merge it" message needed. The `task.accepted` webhook triggers the merge automatically (after checking the task belongs to the current project). See `## Pull requests` in `SKILL.md`.

**Rules, Skills and repos** (global): before creating any Rule or Skill, triage which one it is, recommend it, and wait for Jeffrey's confirmation; no files until he confirms. Project rules (`AGENTS.md`, agent-specific adapter files, `.mdc`) and large-repo exploration are routed from `SKILL.md` to `references/project-rules.md` and `references/repo-exploration.md`, one reference per task. Agent-specific content stays out of the shared parts (skills, plugins, `AGENTS.md`): an agent app's own rules, scripts and commands go in its own config repo (one repo per agent app, no branches); the agent-only part of a skill shared by several agent apps goes on a per-agent branch of that skill's repo as one `<agent>-spec.md` in the skill folder (indexed from `SKILL.md` by the naming rule only; the rule lives in `jeffrey-skills-check-skill`), pinned by that app's skills parent repo (see `references/rule-vs-skill.md`). Skill shape and companion files belong to `jeffrey-skills-check-skill`, not here. Skills 总览 (`/skill-review`) and token usage (`/tokenreview`) are global commands, not part of this skill. See `## Rules, Skills and repos` and `## Global commands` in `SKILL.md`.

**Asking Jeffrey** (global): a question with a yes/no answer or a few likely answers goes on the question card with preset options; open-ended questions stay as plain conversation. See `## Asking Jeffrey` in `SKILL.md`.

**Unrelated input** (global): one conversation does one thing, or a few related things. When a new message is clearly unrelated to what this conversation has done, the agent does not do it: it says why, asks on the card which model the new chat should use (a few options the agent judges fitting for the message, plus a type-your-own option), then opens the new chat on the chosen model with the current agent app's new-chat procedure and Jeffrey's message as the prompt. When unsure it asks on the card (new chat or continue here); when related it carries on. The first message of a conversation never counts as unrelated. See `## Unrelated input` in `SKILL.md`.

**After every skill update, the agent asks Jeffrey** (as a card) whether to push; it commits and pushes to GitHub only after he agrees (creating a missing repo is asked first too). A push command he types himself (`/push-git`, `/cursor-config-push`) already counts as agreement. Read the current text first; if the topic exists, edit it in place (do not append).

**Skill shape, README and companion files, 叫法 and file language** are decided by `/jeffrey-skills-check-skill` (`skill-authoring.md`), not here.

**Product / project repos** (not skills): Chinese `README.md` says what the project is for; Chinese `DEVLOG.md` (开发日志) records how far it has gotten; everything else is English. Check both on every update. Do not add an English README unless Jeffrey asks.

- Skill id / frontmatter `name`: `jeffrey-agent-workflow-skill`
- Spoken names: see the YAML `description` in this repo's `SKILL.md`
- Repo: https://github.com/jeffrey0328/jeffrey-agent-workflow-skill (private)

## Install paths

| Fleet | Path |
| --- | --- |
| Current agent app | `<skills path>/jeffrey-agent-workflow-skill` |

One checkout per machine. On Jeffrey's machine it is that path (clone it there if missing). On Cloud the checkout is `/agent/repos/jeffrey-agent-workflow-skill` and that path is a link to it. Do not keep other copies (project hooks, other agent apps).

## Layout

- `README.md` — English (this file; GitHub default)
- `README.zh.md` — 中文
- `SKILL.md` — entry (operating rules, workflow, pull requests and Rule vs Skill triage in; rest TBD)
- `references/` — `rule-vs-skill.md`, `project-rules.md`, `repo-exploration.md`, `delegate-new-chat.md`
- `examples/` — `agent-adapter.md`, `project-rule-bootstrap.mdc`
- `local.example.md` → per-machine `local.md`
