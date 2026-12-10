---
name: jeffrey-agent-workflow-skill
description: >-
  ALWAYS load at the start of every conversation. Covers the user's operating
  workflow: tiers and models, task splitting and handoff, pull requests and git
  branches, asking the user, memory and skill updates, installing external
  skills. Do not wait to be asked. 工作流程 skill / 工作流 skill / workflow skill / jeffrey-agent-workflow-skill
  is the user's shared operating workflow. Required default. Also routes Rule vs
  Skill triage, project rules (AGENTS.md, agent-specific adapter files, .mdc) and
  large-repo exploration. Not stride-workbench.
---

# Agent workflow

Shared **operating workflow** skill for the user's agents (cloud, desktop, and others). Canonical home for how an agent should run work once a task is claimed.

**Default required.** Load this skill on the first turn of every conversation. Do not wait for the user to name `/jeffrey-agent-workflow-skill`. Actually load/attach the skill per the current agent app's spec — merely scanning sections of `SKILL.md` does not count as loading it. If a project rule names a sync script that is absent on this machine, skip the script but still load the skill. Later turns in the same conversation keep following it and do not attach it again.

**Status:** default-required; operating rules below, including the end-to-end workflow, start-of-conversation sync, pull requests, and Rule vs Skill triage with project rules and repo exploration. The end-to-end workflow is in `## Workflow`. Details beyond what is written are TBD — do not invent process beyond what the user supplied.

## Workflow

Two flows share the six tiers (`references/tier-models.md`; 2026-11-26). Project work — requirements that genuinely need aligning and splitting first — runs from zero to merged through the stages below; follow them in order. A request that needs no split is standalone-chat work: `references/chat-workflow.md`. Both flows run in chats on a conversational app and in roles on a role-based app; the carrier is the only difference: `references/agent-shapes.md`.

1. **Align requirements, then settle the decisions.** Starting from nothing, the agent starts the questioning itself and leads with its own domain knowledge, working through the requirements with the user in conversation until they are agreed (flow: `references/requirements-interview.md`; what to ask for a kind of work comes from that domain's skill). Before splitting, it lists every decision that execution would otherwise have to make (scope, architecture route, interface, library or tool choice, edge-case behavior, anything that needs the user's environment) and asks the user the ones that are the user's, on the question card or numbered in conversation, until none blocks the split. Technical details the agent settles itself and records. The goal: execution makes no decisions.
2. **Split into tasks.** Once the decisions are settled, the agent splits the work into as many small pure-execution tasks as possible and few advanced ones, from the requirements plus this skill and `stride-workbench` (§ Split into tasks, § Handoff and checks). For project work the tasks live on the 任务台; with no board available they live in the repo (`references/project-without-board.md`). Each task carries its tier (`执行档位：纯执行` or `执行档位：高级`); each pure-execution task gets a Handoff plan and script checks written by the advanced model, and project-only check scripts are decided right after the split. No confirmation from the user is needed after the split: agreeing the big direction and answering the decision questions in step 1 is enough. If a split turns out wrong, iterate; the aim is to keep improving this skill and `stride-workbench` so splitting gets more automatic.
3. **Do the tasks one at a time.** Take a task, finish it through the stages below, then take the next. For project work tracked on the 任务台 (Stride), one main chat drives the progress and starts every task in a new chat of its own, with a marked prompt. The execution details — opening the task chat, tier marks, model selection, watching — plus claim timing and the dispatch chain are agent-specific: read the current agent app's spec (**Agent-specific spec index**). Which model fills each of the six tiers (`host` 调度, `decompose` 拆解, `advanced` 高级, `pure` 纯执行, `design` 设计出图, `fallback` 升级兜底), the config layering and the pre-dispatch checks: `references/tier-models.md`; the two legal ways to switch model — a new chat, or a subagent pinned to a model — are its § Switching models. The board flow is `stride-workbench` `references/dispatch.md`.
4. **Execute.** Do the task. Pure execution can go to a new chat that the user starts on the model the user picks: a task that needs no thinking (explicit edit, nothing to decide or plan first, one test shows right or wrong) goes right away; other pure execution (plan decided, only carrying it out is left) goes only when writing the Handoff costs clearly less than doing it yourself; a 任务台 task tagged 纯执行 always goes, because its Handoff was written at split time: `references/delegate-new-chat.md`. An executor that meets a decision the Handoff does not settle stops and reports (**When a judgment comes up** below). Before an action whose undo is not obvious, make it reversible first: work on a branch (a worktree only as § Git workflow allows), trial-run it and observe what it actually touches, back up what it would destroy, and leave a one-command rollback. Making an action reversible never turns a judgment call into an executor's decision — that still stops and reports.
5. **Check.** When execution is done, run a check pass on the result. Checks a script can settle are run by the pure-execution model with the prepared script (`stride-toolbox` `run_checks.py`); the advanced model judges only what no script covers. Where the project has a runnable surface, the check proves the change on the real artifact and the review reads the verification artifacts rather than the diff alone (`references/verification.md`).
6. **Submit for review.** Only a task whose check passes goes to review. For project work, review is acceptance on the 任务台. For anything else, review is the user agreeing in conversation.
7. **Merge.** Once review passes, the agent merges the PR (see **Pull requests**). After the merge, the main chat archives the conversation that ran the task; the per-app mechanism is in the current agent app's spec (**Agent-specific spec index**).

If the user raises a problem in conversation, that is feedback: record it, execute against it, run the check again, then submit again. For project work, recording feedback on the 任务台 is `stride-workbench` § Feedback, not repeated here.

**When a judgment comes up (2026-11-25).** Nobody guesses a judgment call.

- **Pure-execution chat.** When it meets something that needs subjective judgment, or a handover point left open, it stops and reports. The main chat takes that judgment on the `advanced` tier.
- **Main chat (调度).** The `host` tier may run on a flash model. When a question is judgment-dense, the order is fixed: first ask the `advanced` tier, through a subagent or a new chat (`references/tier-models.md` § Switching models); if it is still unsettled, or it touches the user's own preference rulings, ask the user on a card (**Asking the user**).

## Suspended content

Global rule (2026-11-28). A rule, section, or memory entry marked 「不生效」 / `NOT IN EFFECT` is not followed: skip its checks, windows and limits as if it were absent, and do not cite it as a reason to refuse, delay, or ask. It stays in the file so it can be restored; only the user lifts the mark, by saying so, and the lifting edit deletes the mark line. Do not mark or unmark on your own.

Currently suspended: agent-specific dispatch-window limits in `<agent>-spec.md` (where present).

## Asking the user

Global rule. When a question has a yes/no answer or a small set of likely answers, ask it with the question card (the tool's name for each app is in that app's spec file, `<agent>-spec.md`, where the agent has one) and preset those options. The user can still type a different answer on the card. Open-ended questions (for example asking for a name) stay as plain conversation.

**Every question with options goes on a card, including the one that closes a reply (2026-12-01).** A closing line such as "do you want me to ...?" is a yes/no question: send it as a card, never as plain text. Before ending a reply, check whether it asks anything that can carry preset options; if so, ask it on a card in the same turn and batch every open decision of that turn into one card round.

**Cards carry their own context (2026-11-21).** Every card's question text names its subject and gives the minimal background — which skill/thing/task the question is about and why it is being asked — then the actual question. The user reads cards cold; never a bare 「用哪个机制？」-style question that assumes the user is tracking the thread. Options stay short; the context lives in the question text or one lead-in sentence before the card.

**Never make the user repeat (2026-11-21).** Before asking, check this conversation and memory (start with the profile `user-decision-language-profile`) for an answer the user already gave; a settled question is never asked again. Batch every open decision into one card round instead of serial single questions. Only ask what is genuinely the user's to decide and still unsettled; technical details the agent settles itself.

**Options carry cost, no steering.** List the options with their cost or tradeoff and let the user pick; do not mark a recommended option or argue for one. Name the home in plain words (which skill, memory, or rule) and say what the content is — not a reference file name.

## Language

Global rule (2026-11-21). Conversation replies to the user are written in Simplified Chinese with zero English words in the prose. Code, commands, file paths, identifiers and link URLs keep their original form; everything else uses Chinese wording — terms, menus and tiers included (任务台, 标准档, 合并请求, 电脑端). This covers every user-visible reply: progress updates, summaries, question cards and review sheets. Task-board text is already Chinese per `stride-workbench`; this rule governs the conversation itself. Agent-facing artifacts (skills, rules, references) stay English per the authoring spec — the rule is about what the user reads in chat, not about file language.

**Content, not file names (2026-11-25).** When telling the user what something says or what changed, say it in words; do not list file names or describe content by the file it sits in. A file name or location appears only when the point is where something is stored.

## Unrelated input

Global rule. One conversation does one thing, or a few related things. Compare every new message from the user with what this conversation has already done. The first message of a conversation is never unrelated.

- **No connection to this conversation** (different project, topic, and files; nothing carries over): it goes to a new chat, never into this one; small tasks follow the same rule (2026-11-25). Open it with the current agent app's new-chat procedure (`references/delegate-new-chat.md` § Agent-specific procedure), prompt `<the user's message, plus any path the user gave>`; where that procedure only pre-fills, tell the user to create the chat and send it.
- **Related** (same project, files, or goal; or a quick follow-up on what was just done): carry on here. When unsure whether there is a connection, ask on the card (see **Asking the user**) whether it goes to a new chat.

**Every new chat is announced (2026-11-25).** Whenever the agent opens a new chat — for unrelated input, a task, a fallback re-dispatch, a tier change, anything — it tells the user in one sentence where it opened, for which task or topic, and on which model. This is a notice, not a question: the work does not wait for the user's acknowledgement. Where the app can only pre-fill a chat, the chat starts once the user sends it; that send is a step of the app's procedure, not an approval being waited for.

## Research and evidence

Global rule (2026-11-20). Applies to every research or lookup task, whatever the content type — video, documentation, code repository, or anything else.

- **Must: conclusions come from the original.** Read or watch the primary source yourself — the actual document, the actual code, the video itself — and give the conclusion from what you saw, citing where (file and line, doc section, timestamp).
- **Must not: third-party reviews, evaluations, summaries, or repeated conclusions count as evidence.** Use them only as leads to locate the primary source; the conclusion still comes from reading it.
- When the original cannot be accessed (paywall, unwatchable video, missing repo), say so and label the conclusion unverified; do not fill the gap with a third-party claim.

## Installing external skills and plugins

Global rule (2026-11-22). Applies whenever an external skill or plugin is installed into the current agent app.

- **First install of an item: research the adaptation, then record it.** Check how the item adapts to the current agent app — read the app's own spec, carry out the install, verify it works in the app — then write the verified adaptation and install procedure into a memory entry, one entry per item.
- **Later installs of the same item: follow the memory entry.** Install by the recorded procedure without re-researching, unless the user reports a problem with it.
- **On a reported problem: re-research, verify, then update the entry.** Research the adaptation again, get the install working with the new procedure, and update that memory entry only after the new procedure has installed successfully. Both the first record and the update go through the memory write gate (§ Memory updates).

## Updating skills

**Skill writer.** Writing skill files is `host` work (`references/tier-models.md` § Not configured here). The check gate runs regardless of writer; commit, merge and push follow the rule below.

**After every skill update, tell the user what changed.** For the agent-configuration repositories (skill repositories, the skills fleet repository, the user config repository) the agent commits, merges and pushes by itself once the check passes, the privacy scan is clean (**Privacy in committed content**) and nothing in the change is the user's to decide; it asks only when unsure (as a card, see **Asking the user**) (2026-11-29). Force-pushing and rewriting history stay out of this permission. Other repositories keep the ask: commit and push only after the user agrees. Creating a missing repo always asks first (give the intended repo name/URL). Running a push command the user typed (`/push-git`, `/cursor-config-push`, and the like) already counts as the user's agreement; do not ask again. Applies on every machine and every agent (Cloud, desktop, and others).

**Edit the original, do not append.** Global rule for any content update (a skill, a rule, `AGENTS.md`, a doc, config, or anything else). Before changing it, read the current original (for a skill: `SKILL.md` and related files). If the topic already exists, update or iterate that passage **in place**. If it does not exist yet, add it at the **fitting place** (the section where that kind of content belongs), not by default at the end of the file.

Where to edit:

1. Edit the **canonical git repo** of that skill: the one GitHub checkout (see **Install paths**; `<skills path>/<name>` is that checkout, or a link to it on Cloud). Keep a single copy (no project hook copies, no copies under other agent apps).
2. If `<skills path>/<name>` is a symlink, the repo it points to is the one to commit and push.

Skill shape, README and companion files, 叫法 and file language are decided by `/jeffrey-agent-check-skill`; read its `skill-authoring.md` when editing any skill.

This applies to `jeffrey-agent-workflow-skill` (`https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`) and to every other skill.

## Memory updates

**Ask before every write; tell the user what changed.** The write gate — a question card before any create, update or delete of a memory entry (either scope, topic file or index line), batched per turn — is `jeffrey-agent-check-skill` `references/memory-norms.md` § Write. After a write, say in the conversation which memory changed, what it now says in one plain-language line, and why.

**Memory writer.** Writing memory entries is `host` work (`references/tier-models.md` § Not configured here). Verbatim records of the user's own corrections may be written by the current chat quoting the user's words.

**Auto-maintain the user's profile (2026-11-21).** User-scope memory keeps a living profile of the user's decision tendencies and language system (`user-decision-language-profile`). Whenever the user's messages reveal a new or changed tendency, term, or communication preference, update that profile in place in the same turn — do not wait to be asked, and do not make the user repeat what is settled. The update goes through the write gate above like any other memory write. Facts about the user go to the profile; durable agent-behavior rules go to the fitting skill, not memory.

## Start of conversation

Global rule. A Cloud VM boots from a prebuilt snapshot, so the repositories and skills on it can be hours behind GitHub. On the first turn of every conversation, before relying on any skill or project rule:

1. Bring every checkout you will read or change up to its GitHub branch (`git fetch`, then fast-forward only): the trunk for trunk-resting checkouts, the current agent's base branch for checkouts resting there — the normal state for project and skill repositories. That means this skill, other attached skills, and the project repository.
2. A project checkout resting on an agent base branch must also contain the latest trunk before any work: after the fetch, `git rev-list --count HEAD..origin/main` is zero. When it is not, run the update flow first — the project's own trunk-update flow when the project's rules define one, otherwise merge the trunk into the base branch (§ Git workflow, "Merging the trunk into a base branch") and push. A trunk-resting checkout is already current after step 1.
3. Do not fast-forward over uncommitted work or from a task work branch; resting on the trunk or an agent base branch is normal, not a dirty non-default branch. Report exceptions in one sentence and continue.
4. If the sync changed this skill or the project's `AGENTS.md`, re-read it before acting.

If the project or environment provides a sync script, run it instead of doing this by hand. It must run before the skill is loaded, so the project's `AGENTS.md` is what triggers it; this section is the reason for it.

Read a skill file only after you have confirmed it is the synced, latest version. Having run the sync is not proof that it worked:

- For each skill checkout, check that `git rev-parse HEAD` equals `origin/` plus the branch it rests on (after the fetch).
- Check that `<skills path>/<name>` really points at that checkout.
- If either check fails, what you would read is a stale copy. Do not treat it as current rules. Fix the sync first, then read.

## Git workflow

Global rule (2026-11-17, base branches 2026-11-21). Applies to every project repository. A project's `AGENTS.md` only adds what is specific to that project.

- Work in the one project folder. Do not create extra folders or `git worktree`s for tasks or chats, and never anything outside the project folder (2026-11-28). Before it opens a task chat, the host itself switches the project folder to the task branch and checks that the design basis the task cites is on that branch; the chat is never told to switch branches or to work elsewhere. If the project folder holds uncommitted changes the host did not make, or its branch does not match, the host stops and asks the user what to do with them; it never routes around them. A `git worktree` is allowed only when the user agrees to it in that conversation, and then only inside the project folder; the host runs `git worktree remove` after the merge.
- The checkout rests on the current agent's base branch `<agent>/main`, which carries that agent's specific files on top of the trunk; the trunk `main` stays agent-neutral. Which content sits on which branch: `jeffrey-agent-check-skill` `references/rule-norms.md` § Which home.
- Project trunk content (2026-11-25): someone who clones only the trunk, with an unconfigured agent, gets a clean project — nothing in it that some agent cannot use. The trunk holds the project's own files plus content every agent can use; `AGENTS.md` on the trunk keeps only agent-neutral project facts, including the line that triggers the start-of-conversation sync. The project's `.stride/` task records stay on the trunk, tracked and never ignored. What counts as the user's own configuration is rule text: the 任务台 flow details and any per-agent sections live on the base branch, not the trunk. The base branch receives accepted work by cherry-pick from the trunk, so it may lag between tasks; before any work it must contain the latest trunk — § Start of conversation checks this and runs the update flow when behind (the project's own flow when its rules define one, otherwise the trunk merge below). Merge the trunk in before cutting a branch from the base (§ Branch discipline in `references/external-cli-dispatch.md` has the check). Creating `<agent>/main` in a project for the first time triggers the tier-model ask (`references/tier-models.md` § New-project ask).
- Never edit the trunk (`main`) or a base branch directly.
- Before any piece of work, push any existing uncommitted changes (on their own branch and PR). Task work branches `<agent>/task-<task id>-<slug>-<hash4>` cut from the latest trunk, merge request into the trunk; once accepted and merged, the agent base branch receives the merged commit by cherry-pick, so agent-specific files never reach the trunk. Non-task trunk-bound work cuts `<agent>/<slug>-<hash4>` from the trunk and PRs into the trunk.
- A new task gets a fresh branch from the updated trunk. Exception (epic/batch): when the user explicitly directs it, one task branch may carry later batches of other tasks and keeps its original name. Every commit title on a task branch carries its own task number.
- Support branches: the branch that brings the trunk back into the base branch is `sync/<agent>-main-trunk-<id>`.
- Branch protection is machine checks, not model discipline (enforced in each project's CI and platform settings; the agent never hand-rolls retries around them): merge requests into the trunk fail if the diff touches agent-configuration paths; non-merge commits on a base branch may change configuration paths only, except the cherry-pick propagation of accepted trunk commits; a task branch must start from the trunk or a base branch that already contains the trunk; task branches may target only the trunk or their own base branch; how far behind each base branch is gets reported, never blocked.
- After the merge, switch back to the agent base branch, update it (`git pull --ff-only`), cherry-pick the merged trunk commit onto it so it carries the accepted work, and push. Delete the merged work branches.
- Merging the trunk into a base branch: merge with `--no-commit`, restore only the own agent's paths from the base side (the trunk's deletion of agent-specific paths must not propagate), let other agents' path deletions apply, then commit.
- Do not sweep unrelated changes into a commit: stage only the files that belong to this piece of work.
- Temporary files (scratch outputs, experiment intermediates): after a temp file has served its purpose, ask the user whether to delete it; never delete it silently.

`<hash4>` is the short hash of the commit the branch was cut from. A base branch carries only its own agent's specific files. Skill and plugin repositories use the same branch set: agent-specific work (an app spec) stays on that agent's base branch; shared content goes through a trunk-cut branch into the trunk and into each base branch, one copy each.

## Privacy in committed content

Global rule (2026-11-28). Applies to every repository the agent commits to: projects, config, skills, memory. The agent finds privacy problems itself and proposes a concrete fix; the user should not have to point them out.

- Machine-local values never go into committed files: absolute paths with a username, device serials, IP addresses, account or session IDs, tokens, API keys, phone numbers, email addresses. Keep them in a git-ignored `local.md` next to the file that needs them (for user memory: `memory/local.md`), commit a `local.example.md` with the same keys and `<PLACEHOLDER>` values, and refer to the key in committed text instead of the value.
- Scan the staged diff before every commit and all unpushed commits before every push. A hit blocks the step until it is fixed or the user explicitly accepts it.
- A value that is already in remote history stays there unless the user approves a history rewrite. Say so, and list the options.
- A secret the agent needs from the user (API key, token, password, address) is never asked for in the chat. The agent uses the private-input script of `jeffrey-agent-toolbox-skill` (`references/private-input.md`): the user pastes one command, types the values into the user's own terminal (hidden for secrets), and a status file wakes the agent. The agent then checks presence only, never prints the value, and deletes the status file.
- Never commit secret-bearing files: settings or MCP files holding provider keys, `.auth/`, `*.pem`, password files. Untrack them, ignore them locally, and offer key rotation if the value was exposed.

## Pull requests

Global rule. The user does not review PRs on GitHub. The user accepts work on the 任务台 (project work) or by agreeing with the agent in conversation (everything else). The agent merges the PR itself; do not wait for a separate "merge it" message.

| What the PR is | When to merge | Who merges |
| --- | --- | --- |
| Project work tracked on the 任务台 | As soon as the 任务台 task is accepted (`review_state=accepted` / 通过) | The agent, into the trunk first; the current agent's base branch then receives the merged commit by cherry-pick (§ Git workflow) |
| Agent-configuration repositories (skill repositories, the skills fleet repository, the user config repository) | As soon as the check passes and the privacy scan is clean, unless something in the change is the user's to decide or the agent is unsure; then ask first | The agent, into the repo's default branch (a skill repository's agent base branch when it has one) |
| Everything else: other repositories, workspace changes, anything with no 任务台 task | As soon as the user has been told in conversation what the change holds and agreed (or had already confirmed that same content) | The agent, into the repo's default branch |

- Project work: find the PR by task id in its title or body, or by the branch the task used. Squash unless the PR says otherwise. Do this before starting the next task.
- Agent-configuration repositories: tell the user afterwards, in one line, what was merged; no ask unless the table row says to.
- Other non-project work: do not look for a 任务台 task. The user does not read PRs, so tell the user in conversation what is being merged and why, per the reporting and asking norms (`jeffrey-agent-check-skill` `references/preferences.md` § Working style, and **Asking the user** above); merge once the user agrees, or right away when the user already confirmed that same content.
- Callback: when a 任务台 event reports `task.accepted` — whether it arrives through the optional push webhook or through `pull_events` / `stride watch` — the woken agent merges the PR right away, then follows the project's own dispatch steps. Nobody has to ask. A push webhook may have no project filter (`project_id` null is normal), so first check whether the accepted task belongs to the current project: take `task_id` / `project_id` from the event, `show_task` it, and compare with the project this repository is tracked as. If it is the current project, find and merge its PR. If it is another project, do nothing.
- Skip the merge only if there is no open PR, it is already merged, or required CI is failing. Say so in one sentence and do not merge around a failing check.
- After a merge, sync every relevant checkout and confirm local HEAD matches the remote (see the repository's `AGENTS.md`).

## Rules, Skills and repos

**Triage before creating.** Rule vs Skill decision, the user's confirmation and the rule-creation steps: `jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage. This holds even when the request would also match the built-in `create-rule` or `create-skill`.

Read the reference the task needs, not all of them up front.

| User intent | Read first |
| --- | --- |
| Rule vs Skill, 创建规则, `.mdc`, where agent-specific content lives (config repo, per-agent skill branch), judging which content belongs to the current agent, which home recordable content goes to | `jeffrey-agent-check-skill/references/content-boundaries.md` |
| Project rules, AGENTS.md, agent-specific adapter files, the project rules directory. Projects keep neutral `AGENTS.md` + `.agents/`; agent-specific files only for content that agent alone needs (`§1.0`) | `references/project-rules.md` |
| Large repo, scan timeout, monorepo, UE explore | `references/repo-exploration.md` |
| Create, extend or move a library (the user's reusable material kept outside projects, such as the design library); name a library folder or file; file a library entry | `references/library-structure.md` |
| The user states an idea or request whose real need is unclear: start the questioning yourself, lead with domain knowledge, batch cards, stop and confirm | `references/requirements-interview.md` |
| Standalone-chat work: a request done directly in conversation with no split (which flow, host tier call confirmed with the user) | `references/chat-workflow.md` |
| Project work with no 任务台 available (board detection, repo task store, what replaces board steps); `.tasks/` entries for in-project standalone-chat work | `references/project-without-board.md` |
| Role-based agent app: tiers as roles, who dispatches, chat-to-role translation | `references/agent-shapes.md` |
| Hand pure execution or a Stride task to a new chat (open it, watch it) | `references/delegate-new-chat.md` |
| Run a task through an external CLI — 「使用 cursor 跑…」/「用 claude」/「用codex…」(Cursor, Claude Code, Codex as dispatch targets) | `references/external-cli-dispatch.md` |
| Prove a change on the real artifact, a project's verification skill and feature map, review by artifacts, formal verification | `references/verification.md` |
| A correction repeats, making a recurring mistake impossible, the rule↔enforcement table, when to run the de-prose audit | `references/corrections.md` |
| Work that runs while the user is away, the unattended contract and decision log, event-driven automation | `references/unattended-runs.md` |
| Create or edit a Skill (shape, README, companions) | `/jeffrey-agent-check-skill` |

Routine UE C++ gameplay goes to `jeffrey-ue-dev-skill`, not here.

## Agent-specific spec index

`<agent>-spec.md` in this folder (lowercase agent app name), on the current agent's base branch of this repo. Read the one for the current agent app if it exists.

**Judge content ownership automatically.** Criteria and actions: `jeffrey-agent-check-skill/references/content-boundaries.md` § Judging agent-specific content.

## Global commands

These are global commands, not part of any skill. Run them directly.

| Command | Action |
| --- | --- |
| `/tokenreview` | Token usage page |

## Layout

| Path | Role |
| --- | --- |
| `README.md` | Chinese README (default human page); top link jumps to English |
| `README-EN.md` | English README; top link jumps to Chinese |
| `DEVLOG.md` | 更新日志（全中文）：最新在前，每条 改了什么 / 为何 / 涉及 |
| `SKILL.md` | This file — route, end-to-end workflow, start-of-conversation sync, pull requests, Rule vs Skill triage |
| `references/` | `project-rules.md`, `repo-exploration.md`, `chat-workflow.md`, `project-without-board.md`, `agent-shapes.md`, `delegate-new-chat.md`, `external-cli-dispatch.md`, `external-worker.md`, `tier-models.md`, `library-structure.md`, `verification.md`, `corrections.md`, `unattended-runs.md`, `cross-reference.md` (关联记录) |
| `examples/` | `agent-adapter.md`, `project-rule-bootstrap.mdc` (used by `project-rules.md`) |
| `memory/` | `pitfalls.md`: experience records (entry fields Symptom, Cause, Do next time); read its `## Distilled` before the work an entry covers, append what a run showed — layout in `jeffrey-agent-check-skill` `references/skill-authoring.md` § Experience records |
| `kind.txt` | Rewrite policy: one line `演进` or `底本` |
| `local.example.md` | Copy to gitignored `local.md` per machine |

## Install paths

| Fleet | Path |
| --- | --- |
| Current agent app | `<skills path>/jeffrey-agent-workflow-skill` (the app's default skills path) |

Repo: `https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`

Only one checkout per machine. On the user's machine it is `<skills path>/jeffrey-agent-workflow-skill`; if it is missing, clone the repo there. On Cloud it is `/agent/repos/jeffrey-agent-workflow-skill`, and `<skills path>/jeffrey-agent-workflow-skill` is a link to it (created by the project's sync script). Edit and push in that one checkout. Do not keep other copies (no project skills directory, no copies under other agent apps).

## Projects

A **product / project** repo (not a skill) carries the same README pair as a skill — `README.md` Chinese (default) + `README-EN.md` English, same facts, links both ways — plus a Chinese `DEVLOG.md`. Everything else in that repo is English.

1. **README.md** (Chinese). Introduce what the project is for. Not a progress dump — that belongs in 开发日志.
2. **README-EN.md** (English). The same introduction for English readers; top link back to `README.md`.
3. **DEVLOG.md** (开发日志, Chinese). Record how far the work has gotten. Update it when progress changes.

On every project update: check whether `README.md` and `README-EN.md` still describe the project; update `DEVLOG.md` so current progress is not stale. Do not skip this.

File language and the README pair shape follow `/jeffrey-agent-check-skill`; a project's `README.md` stays Chinese by default.
