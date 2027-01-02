---
name: jeffrey-agent-workflow-skill
description: >-
  Load on request or for work that needs the user's operating workflow; sync
  this skill's checkout before applying it. Covers aligning requirements and splitting
  tasks, dispatching to a chat, subagent or external CLI, model tiers and
  fallback, verifying a change and recording a demo video, Git, commit, merge
  and pull requests, writing project rules and AGENTS.md, building a library,
  exploring a large repo, unattended runs, corrections, installing skills and
  plugins, skill and memory updates, question cards, reply rules, research
  evidence. 工作流程 skill / 工作流 skill / workflow skill /
  jeffrey-agent-workflow-skill.
---

# Agent workflow

The user's shared operating workflow. Read **every** item in the matching row; if two rows match, read both. Reload this hub when the work changes stage.

## Once loaded

1. **Sync first.** Before acting on a skill's text, sync its checkout: `python scripts/preflight.py --agent <agent> --skill <dir>`; sync the project checkout before relying on its rules. Re-read if the text changed. Rule: `references/startup-and-layout.md` § Start of conversation.
2. **Chinese prose, report shape.** Replies are Simplified Chinese with no English words in prose. A report after a change or decision: what changed, then what is different in practice (benefit, risk, what to accept). Run `python scripts/check_reply.py --report <file>` on the draft; fix every finding. Rule: `references/conversation-norms.md` § Language.
3. **Cards for every question with options.** Any yes/no or preset question, including a closing one, goes on a question card carrying its own context. Never ask what the user already answered. Rule: `references/conversation-norms.md` § Asking the user.
4. **No guessed requirement or judgment.** Judge every request the user raises, at any point, for whether it is clear; when it is not, interview before acting and end with a restatement the user confirms (`references/requirements-interview.md`). On an open judgment met during work, stop and report up the chain; the main chat judges, the user last (`references/workflow.md` § When a judgment comes up).
5. **Writers.** Memory, skill and rule writes are `advanced` work; ask before a memory write and say afterwards what changed. Rule: `references/configuration-updates.md` § Memory updates.

## Situations — read every item in the row

| The user says, or the work is | Read all of these |
| --- | --- |
| new project or feature, requirements unsettled | `references/workflow.md` § Workflow · `references/requirements-interview.md` · `references/tier-models.md` § Switching models · `references/delegate-new-chat.md` · `references/verification.md` · `references/git-workflow.md` |
| starting work or adding scope to unfinished work; short task or project split | `references/workflow.md` § Standalone flow · `references/tier-models.md` § Switching models · `references/verification.md` |
| changes are verified; deciding whether to merge or package | `references/workflow.md` § Finish verified work · `references/git-workflow.md` § Pull requests |
| hand off execution to a chat, subagent or role; a board task | `references/delegate-new-chat.md` · `references/tier-models.md` § Switching models + § Fallback · `references/git-workflow.md` § Git workflow · `references/conversation-norms.md` § Announcing a new chat |
| an external CLI the user names | `references/external-cli-dispatch.md` · `references/external-worker.md` · `references/delegate-new-chat.md` § Watchdog · `references/tier-models.md` § Dispatch choices |
| model tiers, two failed rounds, fallback, parallel work | `references/tier-models.md` · `references/workflow.md` § Workflow step 5 · `references/acceptance.md` |
| acceptance, demo video, verification, review by artifacts, formal proof | `references/verification.md` · `references/acceptance.md` · `references/tier-models.md` § Fallback |
| commit, merge, pull request, branch, trunk sync, worktree | `references/git-workflow.md` · `references/startup-and-layout.md` § Start of conversation |
| project rules, AGENTS.md, .mdc, migrating project rules | `jeffrey-agent-check-skill/references/project-rules.md` · `jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage · `jeffrey-agent-check-skill/references/repo-exploration.md` |
| an unclear request in any field | `references/requirements-interview.md` |
| a library, filing an entry, proposing a reusable design principle | `references/library.md` · `references/library-structure.md` |
| unattended runs, working while away, event automation | `references/unattended-runs.md` · `references/verification.md` § Prove the real artifact |
| a correction, a recurring review comment, the same mistake again | `references/corrections.md` · `jeffrey-agent-check-skill/references/de-prose-audit.md` |
| installing an external skill or plugin | `references/configuration-updates.md` § Installing external skills and plugins · `jeffrey-agent-check-skill/references/memory-norms.md` § Write |
| editing a skill, a memory write, a profile update | `references/configuration-updates.md` § Updating skills + § Memory updates · `jeffrey-agent-check-skill/references/skill-authoring.md` · `references/cross-reference.md` · `references/git-workflow.md` § Pull requests |
| research, looking something up | `references/conversation-norms.md` § Research and evidence |
| a message may not belong here, opening a new chat | `references/conversation-norms.md` § Unrelated input + § Announcing a new chat · `references/delegate-new-chat.md` § Agent-specific procedure |
| role-based app, no task board, a large repo | `references/agent-shapes.md` · `references/project-without-board.md` · `jeffrey-agent-check-skill/references/repo-exploration.md` |
| a rule marked 不生效 / NOT IN EFFECT | `references/conversation-norms.md` § Suspended content |
| after work in this skill's domain | `references/update-loop.md` · `memory/pitfalls.md` § Distilled |

## Agent-specific spec index

Read this folder's `<agent>-spec.md` (lowercase app name) on the current app's base branch, if present. Ownership: `jeffrey-agent-check-skill/references/content-boundaries.md` § Judging agent-specific content.

## Global commands

Run `/tokenreview` directly to open the token usage page.
