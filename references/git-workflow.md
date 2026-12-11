# Git workflow and review

| Situation | Read |
| --- | --- |
| Preparing project work, choosing a branch or updating checkouts after a merge | § Git workflow |
| Before a commit or push, or when collecting a secret | § Privacy in committed content |
| Acceptance, CI, merge or task-board callback | § Pull requests |

## Git workflow

Global rule (2026-11-17, base branches 2026-11-21). Applies to every project repository. A project's `AGENTS.md` only adds what is specific to that project.

- Work in the one project folder. Do not create extra folders or `git worktree`s for tasks or chats, and never anything outside the project folder (2026-11-28). Before it opens a task chat, the main chat itself switches the project folder to the task branch and checks that the design basis the task cites is on that branch; the chat is never told to switch branches or to work elsewhere. If the project folder holds uncommitted changes the main chat did not make, or its branch does not match, the main chat stops and asks the user what to do with them; it never routes around them. A `git worktree` is allowed only when the user agrees to it in that conversation, and then only inside the project folder; the main chat runs `git worktree remove` after the merge.
- **Default flow (2026-12-11).** Unless the project's own rules say otherwise, every repository's work is merged into the trunk `main` first, once it has passed its checks. Only where the current agent has a spec file (agent-specific files) in that repository does it also have a base branch `<agent>/main`, carrying those files on top of the trunk; the accepted trunk commit is then carried onto it, after the trunk. With no spec file there is no `<agent>/main`: do not create one, and the checkout rests on the trunk. The trunk `main` stays agent-neutral. Which content sits on which branch: `jeffrey-agent-check-skill` `references/rule-norms.md` § Which home.
- Project trunk content (2026-11-25): someone who clones only the trunk, with an unconfigured agent, gets a clean project — nothing in it that some agent cannot use. The trunk holds the project's own files plus content every agent can use; `AGENTS.md` on the trunk keeps only agent-neutral project facts, including the line that triggers the start-of-conversation sync. The project's `.stride/` task records stay on the trunk, tracked and never ignored. What counts as the user's own configuration is rule text: the 任务台 flow details and any per-agent sections live on the base branch, not the trunk. A base branch, where one exists, receives accepted work by cherry-pick from the trunk, so it may lag between tasks; before any work it must contain the latest trunk — § Start of conversation checks this and runs the update flow when behind (the project's own flow when its rules define one, otherwise the trunk merge below). Merge the trunk in before cutting a branch from the base (§ Branch discipline in `references/external-cli-dispatch.md` has the check). Creating `<agent>/main` in a project for the first time triggers the tier-model ask (`references/tier-models.md` § New-project ask).
- Never edit the trunk (`main`) or a base branch directly.
- Before any piece of work, push any existing uncommitted changes (on their own branch and PR). Task work branches `<agent>/task-<task id>-<slug>-<hash4>` cut from the latest trunk, merge request into the trunk; once accepted and merged, the agent base branch, where the agent has one, receives the merged commit by cherry-pick, so agent-specific files never reach the trunk. Non-task trunk-bound work cuts `<agent>/<slug>-<hash4>` from the trunk and PRs into the trunk.
- A new task gets a fresh branch from the updated trunk. Exception (epic/batch): when the user explicitly directs it, one task branch may carry later batches of other tasks and keeps its original name. Every commit title on a task branch carries its own task number.
- Support branches: the branch that brings the trunk back into the base branch is `sync/<agent>-main-trunk-<id>`.
- Branch protection is machine checks, not model discipline (enforced in each project's CI and platform settings; the agent never hand-rolls retries around them): merge requests into the trunk fail if the diff touches agent-configuration paths; non-merge commits on a base branch may change configuration paths only, except the cherry-pick propagation of accepted trunk commits; a task branch must start from the trunk or a base branch that already contains the trunk; task branches may target only the trunk or their own base branch; how far behind each base branch is gets reported, never blocked.
- After the merge, switch back to where the checkout rests and update it (`git pull --ff-only`). Where the agent has a base branch, that is the base branch: cherry-pick the merged trunk commit onto it so it carries the accepted work, and push. With no base branch it is the trunk, and there is nothing to carry over. Delete the merged work branches.
- Merging the trunk into a base branch: merge with `--no-commit`, restore only the own agent's paths from the base side (the trunk's deletion of agent-specific paths must not propagate), let other agents' path deletions apply, then commit.
- Do not sweep unrelated changes into a commit: stage only the files that belong to this piece of work.
- Temporary files (scratch outputs, experiment intermediates): after a temp file has served its purpose, ask the user whether to delete it; never delete it silently.

`<hash4>` is the short hash of the commit the branch was cut from. A base branch carries only its own agent's specific files, and exists only when the agent has such files in that repository. Skill and plugin repositories use the same branch set: agent-specific work (an app spec) stays on that agent's base branch; shared content goes through a trunk-cut branch into the trunk and into each base branch, one copy each.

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
- Other non-project work: do not look for a 任务台 task. The user does not read PRs, so tell the user in conversation what is being merged and why, per the reporting and asking norms (`jeffrey-agent-check-skill` `references/preferences.md` § Working style, and hub § Asking the user); merge once the user agrees, or right away when the user already confirmed that same content.
- Callback: when a 任务台 event reports `task.accepted` — whether it arrives through the optional push webhook or through `pull_events` / `stride watch` — the woken agent merges the PR right away, then follows the project's own dispatch steps. Nobody has to ask. A push webhook may have no project filter (`project_id` null is normal), so first check whether the accepted task belongs to the current project: take `task_id` / `project_id` from the event, `show_task` it, and compare with the project this repository is tracked as. If it is the current project, find and merge its PR. If it is another project, do nothing.
- Skip the merge only if there is no open PR, it is already merged, or required CI is failing. Say so in one sentence and do not merge around a failing check.
- After a merge, sync every relevant checkout and confirm local HEAD matches the remote (see the repository's `AGENTS.md`).
