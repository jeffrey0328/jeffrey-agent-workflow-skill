# jeffrey-agent-workflow-skill

[中文](README.md)

Jeffrey's shared agent operating-workflow skill: the end-to-end workflow from requirements to merged PR, plus the global operating rules — start-of-conversation sync, Git and PR handling, question cards, conversation language, unrelated input, primary-source research evidence, pure-execution delegation, and Rule vs Skill triage.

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
- Dispatches tasks on a time window: tasks the agent can finish and pass alone go out only between 22:00 and 08:00 the next morning; daytime dispatch defaults to tasks the agent cannot finish alone (needing Jeffrey to complete, assist, or review); when a task needs a login or authorization, Jeffrey is asked to do only that step and the agent does the rest; in-flight tasks finish normally, and creating tasks or recording decisions is allowed any time.
- Triages Rule vs Skill before creating either, and routes project rules and large-repo exploration to dedicated references; agent-only content stays out of the shared parts.
- Keeps conversation discipline: yes/no questions go on question cards; clearly unrelated messages are pre-filled into a new chat instead of being done here.
- Speaks Simplified Chinese to Jeffrey: every reply's prose carries zero English words; code, commands, paths, identifiers and link URLs keep their original form, while terms, menus and tiers use Chinese wording (任务台, 标准档, 合并请求, 电脑端).
- Research and lookups rest on primary evidence only: for videos, docs, code repos, or any content type, the conclusion comes from the original the agent read or watched itself, with a citation; third-party reviews and retellings are only leads to the original. If the original is unreachable, the agent says so and labels the conclusion unverified.
- Updates skills safely: edit the original in place in the one canonical checkout, then ask Jeffrey before pushing; project repos keep a Chinese README.md (with an English README-EN.md companion, linked both ways) and a Chinese DEVLOG.
- Reports every memory update: creating, changing, or deleting any memory entry (user or project scope) is told to Jeffrey in the conversation — which entry, what it now says, and why; several updates in one turn become one short list, never silent writes.

## How to use

**Resident (default required)** — the skill loads on the first turn of every conversation without `@` or keywords, and keeps applying for the rest of the conversation. You can still say `/jeffrey-agent-workflow-skill` or `@jeffrey-agent-workflow-skill`.

| You say | What happens |
|---------|--------------|
| (any first message of a conversation) | The skill loads on its own and syncs the checkouts first |
| “run this project from scratch” | The seven-stage workflow: decisions → split → execute → check → review → merge |
| “create a rule / skill that …” | Triage first, recommend, wait for your confirmation before any file |
| “hand this to a new chat” | Pure-execution check, Handoff file, pre-filled prompt for you to send |
| “research / look up …” | Reads the original (doc, code, video) itself, then concludes with citations; third-party reviews are only leads |
| “update this skill” | Edits the original in place, then asks whether to push |

## Common changes

Say one of these to the agent; it finds and edits the right file itself.

| What to change | Say to the agent |
|----------------|------------------|
| The workflow stages or the decision sweep | “Change the workflow: `<new rule>`” |
| When pure execution goes to a new chat | “Change the delegation rule: `<rule>`” |
| The task dispatch time window | “Change the dispatch-window rule: `<rule>`” |
| Git workflow or PR merge rules | “Change the git / PR rule: `<rule>`” |
| Start-of-conversation sync | “Change the sync rule: `<rule>`” |
| Conversation language | “Change the conversation-language rule: `<rule>`” |
| Research evidence standard | “Change the research-evidence rule: `<rule>`” |
| Rule vs Skill criteria | “Change the triage criteria: `<rule>`” |
| Project README / DEVLOG rules | “Change the project-doc rule: `<rule>`” |
| Skill shape, companion files, 叫法, file language | Those belong to `jeffrey-agent-check-skill` — say it there |