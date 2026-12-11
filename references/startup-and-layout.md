# Startup and repository layout

| Situation | Read |
| --- | --- |
| First turn, before relying on skills or project rules | § Start of conversation |
| Finding file roles, experience records or the cross-reference map before editing | § Layout |
| Installing or locating the canonical checkout | § Install paths |
| Updating a product or project | § Projects |

## Start of conversation

Global rule. A Cloud VM boots from a prebuilt snapshot, so the repositories and skills on it can be hours behind GitHub. On the first turn of every conversation, before relying on any skill or project rule:

1. Bring every checkout you will read or change up to its GitHub branch (`git fetch`, then fast-forward only): the trunk for trunk-resting checkouts, the current agent's base branch for checkouts resting there. The trunk is the normal state when the agent has no spec file in the repository; the base branch exists only where it has one (`references/git-workflow.md` § Git workflow, Default flow). That means this skill, other attached skills, and the project repository.
2. A project checkout resting on an agent base branch must also contain the latest trunk before any work: after the fetch, `git rev-list --count HEAD..origin/main` is zero. When it is not, run the update flow first — the project's own trunk-update flow when the project's rules define one, otherwise merge the trunk into the base branch (§ Git workflow, "Merging the trunk into a base branch") and push. A trunk-resting checkout is already current after step 1.
3. Do not fast-forward over uncommitted work or from a task work branch; resting on the trunk or an agent base branch is normal, not a dirty non-default branch. Report exceptions in one sentence and continue.
4. If the sync changed this skill or the project's `AGENTS.md`, re-read it before acting.

If the project or environment provides a sync script, run it instead of doing this by hand. It must run before the skill is loaded, so the project's `AGENTS.md` is what triggers it; this section is the reason for it.

Read a skill file only after you have confirmed it is the synced, latest version. Having run the sync is not proof that it worked:

- For each skill checkout, check that `git rev-parse HEAD` equals `origin/` plus the branch it rests on (after the fetch).
- Check that `<skills path>/<name>` really points at that checkout.
- If either check fails, what you would read is a stale copy. Do not treat it as current rules. Fix the sync first, then read.

## Layout

| Path | Role |
| --- | --- |
| `README.md` | Chinese README (default human page); top link jumps to English |
| `README-EN.md` | English README; top link jumps to Chinese |
| `DEVLOG.md` | Chinese update log: newest first, each entry covers what changed, why and files involved |
| `SKILL.md` | Required attachment, situation routes and global command pointer |
| `references/` | `workflow.md`, `conversation-norms.md`, `configuration-updates.md`, `git-workflow.md`, `startup-and-layout.md`, `project-rules.md`, `repo-exploration.md`, `requirements-interview.md`, `chat-workflow.md`, `project-without-board.md`, `agent-shapes.md`, `delegate-new-chat.md`, `external-cli-dispatch.md`, `external-worker.md`, `tier-models.md`, `library-structure.md`, `verification.md`, `corrections.md`, `unattended-runs.md`, `cross-reference.md` (cross-reference map) |
| `examples/` | [`agent-adapter.md`](../examples/agent-adapter.md) and [`project-rule-bootstrap.mdc`](../examples/project-rule-bootstrap.mdc), selected by `references/project-rules.md` |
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

1. **README.md** (Chinese). Introduce what the project is for. Not a progress dump — that belongs in the update log.
2. **README-EN.md** (English). The same introduction for English readers; top link back to `README.md`.
3. **DEVLOG.md** (Chinese update log). Record how far the work has gotten. Update it when progress changes.

On every project update: check whether `README.md` and `README-EN.md` still describe the project; update `DEVLOG.md` so current progress is not stale. Do not skip this.

File language and the README pair shape follow `/jeffrey-agent-check-skill`; a project's `README.md` stays Chinese by default.
