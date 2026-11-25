# jeffrey-agent-workflow-skill

[中文](README.md)

Jeffrey's shared agent operating-workflow skill: the end-to-end workflow from requirements to merged PR, plus the global operating rules — start-of-conversation sync, Git and PR handling, question cards, conversation language, unrelated input, primary-source research evidence, asking which design principles to follow, external skill/plugin install procedures researched once and kept in memory, pure-execution delegation, external-CLI dispatch, and Rule vs Skill triage.

## Install

Install through the current agent. Paste the fenced block to that agent.

```
Install the skill "jeffrey-agent-workflow-skill" into the agent app you are currently running in.
Repo: https://github.com/jeffrey0328/jeffrey-agent-workflow-skill.git
Steps:
1. First read and follow this agent app's current skill spec (install directory, frontmatter, how skills are attached, project pointers, human-page requirements). Do not edit files until that spec is read. Do not apply another agent product's paths or fields from memory.
2. Following that spec, clone this repo into this agent app's default skills path, using the folder name "jeffrey-agent-workflow-skill".
3. Then change only the parts of this skill that must bind to the current agent, following that spec. Do not read through the process prose in references/ or examples/.
```

One checkout per machine: `<skills path>/jeffrey-agent-workflow-skill` (on Cloud the real checkout is `/agent/repos/jeffrey-agent-workflow-skill`, linked from the skills path). Do not keep other copies. The repo is private.

Per-machine values: `local.example.md` lists the keys; copy it to a git-ignored `local.md` and fill in the values on each machine.

## Features

- Runs project work end to end: align requirements and settle every decision up front, split into many small pure-execution tasks and few advanced ones (each with a Handoff and script checks), then execute → check → review → merge one task at a time; feedback loops back to execution.
- Syncs at the start of every conversation: fast-forwards the checkouts it will use to the GitHub default branch and verifies the sync before reading any skill.
- Keeps Git work tidy: one project folder, no extra worktrees, never edit the default branch; each piece of work gets its own branch and PR, and merged branches are deleted.
- Merges PRs without GitHub review: project work merges when the 任务台 task is accepted (webhook included); everything else merges after Jeffrey agrees in conversation to an item-by-item report.
- Hands pure execution to a new chat Jeffrey starts on his chosen model: the agent writes a Handoff, pre-fills the prompt, and watches only after he confirms; tasks that need no thinking go right away, others only when the Handoff is clearly cheaper.
- All task-dispatch execution details are agent-specific: how to open the task chat, tier marks, model selection, watching and verifying, together with the dispatch time window and dispatch chain, live in the spec file on that agent app's branch of this skill repo; the shared parts keep only the concept (one chat per task, main chat owns the board, task chat owns execution) and a pointer. The board flow (claim, callbacks, wrap-up) is in the Stride plugin's stride-workbench skill.
- External-CLI dispatch has pinned flows: on 「使用 cursor 跑…」/「用 claude」/「用codex cli」 the agent runs the corresponding CLI for Jeffrey (he never types commands himself); before launching, one card round settles three choices — model (every option listed), thinking level, and forwarding mode (verbatim: only the question he wants forwarded, as written; rewritten: concise model-friendly wording to cut interpretation loss and input cost) — whatever he already stated is never re-asked. Cursor always carries `--yolo` and a single-line prompt pointing at an instruction file; Codex build/test checkers use the full-access sandbox and force a rerun, resume continues a session, and quota exhaustion waits for the CLI-stated reset time then resumes (beyond 5 hours a card asks: switch CLI or the current chat finishes); the proxy env stays set. While a run is in flight its progress is checked every 30 minutes — 30 minutes without completion, callback or notification triggers an active probe (the process can be killed silently); a stalled run triggers a question about the proxy app first. Subscription budget and channel rules live in the same file. The flows live in references/external-cli-dispatch.md, shared by every agent; host-specific details (e.g. proxy injection) stay in each app's spec.
- Triages Rule vs Skill before creating either, and routes project rules and large-repo exploration to dedicated references; agent-only content stays out of the shared parts. When reading project or skill content it judges ownership automatically (shared / current app / another app) and applies only the shared and current-app parts. The criteria, rule-creation steps and ownership judgment live in jeffrey-agent-check-skill's references/content-boundaries.md (the boundary file).
- Keeps conversation discipline: yes/no questions go on question cards, and every card carries its own context (subject + one-line background + the question — he reads cards cold); a question he already answered is never asked again, open decisions are batched into one card round; a message with no connection to this conversation raises a card asking whether to open a new chat, and Jeffrey chooses.
- Speaks Simplified Chinese to Jeffrey: every reply's prose carries zero English words; code, commands, paths, identifiers and link URLs keep their original form, while terms, menus and tiers use Chinese wording (任务台, 标准档, 合并请求, 电脑端).
- Research and lookups rest on primary evidence only: for videos, docs, code repos, or any content type, the conclusion comes from the original the agent read or watched itself, with a citation; third-party reviews and retellings are only leads to the original. If the original is unreachable, the agent says so and labels the conclusion unverified.
- Design work asks which principles first: when a task sets or reshapes the visual design of a page, site or UI (new build, redesign, restyle, look-and-feel review), a question card asks Jeffrey before designing whether to follow `frontend-design` (a distinctive identity grown from the brief, judgment-led) or `taste-skill` (the design-taste-frontend pipeline: dealt tokens, one system, browser-checked finish); a skill named in the project's AGENTS.md, a skill he names in the request, or a choice already made in the conversation stands, and the whole task follows the one chosen set without mixing.
- External skill/plugin installs research the adaptation once and keep it in memory: the first install checks how the item adapts to the current agent app (reads the app's spec, verifies the install works) and records the verified procedure as a memory entry, one per item; later installs of the same item follow the recorded procedure without re-researching; only a problem Jeffrey reports triggers fresh research, and the memory entry is updated only after the new procedure installs successfully.
- Updates skills safely: edit the original in place in the one canonical checkout, then ask Jeffrey before pushing; project repos keep a Chinese README.md (with an English README-EN.md companion, linked both ways) and a Chinese DEVLOG.
- Reports every memory update: creating, changing, or deleting any memory entry (user or project scope) is told to Jeffrey in the conversation — which entry, what it now says, and why; several updates in one turn become one short list, never silent writes.
- Auto-maintains Jeffrey's profile: user-scope memory keeps a living profile of his decision tendencies and language system (user-decision-language-profile); every new signal in conversation updates it in place in the same turn, announced, without waiting to be asked.

## How to use

**Resident (default required)** — the skill loads on the first turn of every conversation without `@` or keywords, and keeps applying for the rest of the conversation. You can still say `/jeffrey-agent-workflow-skill` or `@jeffrey-agent-workflow-skill`.

| You say | What happens |
|---------|--------------|
| (any first message of a conversation) | The skill loads on its own and syncs the checkouts first |
| “run this project from scratch” | The seven-stage workflow: decisions → split → execute → check → review → merge |
| “create a rule / skill that …” | Triage first, recommend, wait for your confirmation before any file |
| “hand this to a new chat” | Pure-execution check, Handoff file, pre-filled prompt for you to send |
| “run this with cursor / claude / codex” | Runs the CLI per references/external-cli-dispatch.md; one card round settles model, thinking level and forwarding mode (already-stated choices are not re-asked) |
| “research / look up …” | Reads the original (doc, code, video) itself, then concludes with citations; third-party reviews are only leads |
| “build a company site / redesign this page” | A card asks whether to follow frontend-design or taste-skill principles; the whole task then follows the chosen one |
| “install this skill / plugin” | First install: research the adaptation, verify, record the procedure in memory; later installs follow the recorded procedure |
| “update this skill” | Edits the original in place, then asks whether to push |

## Common changes

Say one of these to the agent; it finds and edits the right file itself.

| What to change | Say to the agent |
|----------------|------------------|
| The workflow stages or the decision sweep | “Change the workflow: `<new rule>`” |
| When pure execution goes to a new chat | “Change the delegation rule: `<rule>`” |
| Dispatch execution details / time window (agent-specific: opening chats, tier marks, model selection, watching, dispatch chain) | “Change the dispatch rule: `<rule>`” (edits the spec file on that app's branch) |
| External-CLI dispatch flows (Cursor / Claude Code / Codex) | “Change the external-dispatch flow: `<rule>`” (edits references/external-cli-dispatch.md) |
| Git workflow or PR merge rules | “Change the git / PR rule: `<rule>`” |
| Start-of-conversation sync | “Change the sync rule: `<rule>`” |
| Conversation language | “Change the conversation-language rule: `<rule>`” |
| Research evidence standard | “Change the research-evidence rule: `<rule>`” |
| Which design principles to follow, and when to ask | “Change the design-question rule: `<rule>`” |
| External skill/plugin install adaptation and the memory procedure | “Change the install-adaptation rule: `<rule>`” |
| Rule vs Skill criteria | “Change the triage criteria: `<rule>`” |
| Content-ownership judgment criteria (shared / current app / another app) | “Change the ownership-judgment criteria: `<rule>`” |
| Project README / DEVLOG rules | “Change the project-doc rule: `<rule>`” |
| Skill shape, companion files, 叫法, file language | Those belong to `jeffrey-agent-check-skill` — say it there |