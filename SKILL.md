---
name: jeffrey-agent-workflow-skill
description: >-
  Load on every first turn for the user's shared operating workflow: startup sync,
  requirements, task splitting and handoff, model tiers, Git and pull requests,
  conversation and evidence rules, memory and skill updates, and external installs.
  Routes Rule vs Skill triage, project rules (AGENTS.md, adapters, .mdc), libraries,
  large-repo exploration and external CLI dispatch. The task board itself uses
  stride-workbench. 工作流程 skill / 工作流 skill / workflow skill / jeffrey-agent-workflow-skill.
---

# Agent workflow

The user's shared operating workflow.

- **Required:** Attach once on the first turn, even if the project sync script is missing; reading `SKILL.md` alone does not count. Keep applying it on later turns.
- **Every report (2026-12-12):** the reply rules in § Language (Chinese prose, no English words) and § Report shape (what changed, then what is different in practice, with benefit and risk) apply to every reply, not only when the topic is reporting. Before sending a report after a change or a decision, write the draft to a temporary file and run `scripts/check_reply.py --report <file>`; fix every finding first.
- **Startup:** Follow § Start of conversation; read § Suspended content, § Asking the user, § Language, § Unrelated input and § Memory updates below.
- Read matching rules in `references/` and relevant cases in `examples/`. Apply only the process the user supplied.

## Workflow
Project split: [stages, feedback and judgment](references/workflow.md). No split: [standalone chat](references/chat-workflow.md).

## Suspended content
[Suspension and restoration](references/conversation-norms.md#suspended-content)

## Asking the user
[Questions and cards](references/conversation-norms.md#asking-the-user)

## Language
[User-facing replies](references/conversation-norms.md#language)

## Unrelated input
[Unrelated requests and new-chat notices](references/conversation-norms.md#unrelated-input)

## Research and evidence
[Research and lookup](references/conversation-norms.md#research-and-evidence)

## Installing external skills and plugins
[First install, repeat install or reported problem](references/configuration-updates.md#installing-external-skills-and-plugins)

## Updating skills
[Skill maintenance and any content edit](references/configuration-updates.md#updating-skills)

## Memory updates
[Memory writes and profile maintenance](references/configuration-updates.md#memory-updates)

## Start of conversation
[Sync before relying on a checkout](references/startup-and-layout.md#start-of-conversation)

## Git workflow
[Project branches and repository workflow](references/git-workflow.md#git-workflow)

## Privacy in committed content
[Before a commit, push or secret collection](references/git-workflow.md#privacy-in-committed-content)

## Pull requests
[Acceptance, merge and callbacks](references/git-workflow.md#pull-requests)

## Rules, Skills and repos

**Before creating:** follow `jeffrey-agent-check-skill/references/content-boundaries.md` § Rule vs Skill triage and confirmation, even for built-in `create-rule` or `create-skill`.

| Situation | Read |
| --- | --- |
| Tier, model configuration, switch or fallback | `references/tier-models.md` |
| Rule vs Skill, rule creation, `.mdc` or where content belongs | `jeffrey-agent-check-skill/references/content-boundaries.md` |
| Project rules, `AGENTS.md`, `.agents/` or adapters | `references/project-rules.md` §1.0 onward |
| Large repo, scan timeout, monorepo exploration | `references/repo-exploration.md` |
| Create, extend or move a library; name or file an entry | `references/library-structure.md` |
| Idea or request with unclear requirements | `references/requirements-interview.md` |
| Project without the task board; in-project standalone record | `references/project-without-board.md` |
| Role-based app | `references/agent-shapes.md` |
| Hand off execution to a subagent or separate chat, including a board task | `references/delegate-new-chat.md` |
| Run a task via an external CLI | `references/external-cli-dispatch.md` |
| Prove a change on the real artifact, a project's verification skill and feature map, review by artifacts, a demo video for the user's acceptance, formal verification | `references/verification.md` |
| The user points out a mistake, a correction repeats, making a recurring mistake impossible, the rule↔enforcement table, when to run the de-prose audit | `references/corrections.md` |
| Work that runs while the user is away, the unattended contract and decision log, event-driven automation | `references/unattended-runs.md` |
| Create or edit a skill and its companions | `/jeffrey-agent-check-skill` |
| Work in this skill's domain showed something it does not yet hold (a manual step done twice, a preference, a failure, a case, outdated text) | `references/update-loop.md` |

## Agent-specific spec index
Read this folder's `<agent>-spec.md` (lowercase app name) on the current app's base branch, if present. Judge ownership automatically per `jeffrey-agent-check-skill/references/content-boundaries.md` § Judging agent-specific content.

## Global commands
Run `/tokenreview` directly to open the token usage page.

## Layout
[File roles and experience records](references/startup-and-layout.md#layout)

## Install paths
[Canonical checkout and installation](references/startup-and-layout.md#install-paths)

## Projects
[Project documentation updates](references/startup-and-layout.md#projects)
