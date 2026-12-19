# Configuration updates

| Situation | Read |
| --- | --- |
| Installing an external skill or plugin, or investigating a reported install problem | § Installing external skills and plugins |
| Editing existing content; checking, committing or pushing a skill update | § Updating skills |
| Creating, editing or deleting memory; a new signal for the user's profile | § Memory updates |

## Installing external skills and plugins

Global rule (2026-11-22). Applies whenever an external skill or plugin is installed into the current agent app.

- **First install of an item: research the adaptation, then record it.** Check how the item adapts to the current agent app — read the app's own spec, carry out the install, verify it works in the app — then write the verified adaptation and install procedure into a memory entry, one entry per item.
- **Later installs of the same item: follow the memory entry.** Install by the recorded procedure without re-researching, unless the user reports a problem with it.
- **On a reported problem: re-research, verify, then update the entry.** Research the adaptation again, get the install working with the new procedure, and update that memory entry only after the new procedure has installed successfully. Both the first record and the update go through the memory write gate (§ Memory updates).

## Updating skills

**Skill writer.** Writing skill files is `advanced` work (`references/tier-models.md` § Tier set). An update with one acceptance verdict follows the short-task path in `references/workflow.md` § Standalone flow; use independent execution support for bounded mechanical work when permitted. The check gate runs regardless of writer; commit, merge and push follow the rule below.

**After every skill update, tell the user what changed.** For the agent-configuration repositories (skill repositories, the skills fleet repository, the user config repository) the agent commits, merges and pushes by itself once the check passes, the privacy scan is clean (`references/git-workflow.md` § Privacy in committed content) and nothing in the change is the user's to decide; it asks only when unsure (as a card, see `references/conversation-norms.md` § Asking the user) (2026-11-29). Force-pushing and rewriting history stay out of this permission. Other repositories keep the ask: commit and push only after the user agrees. Creating a missing repo always asks first (give the intended repo name/URL). Running a push command the user typed (`/push-git`, `/cursor-config-push`, and the like) already counts as the user's agreement; do not ask again. Applies on every machine and every agent (Cloud, desktop, and others).

**Edit the original, do not append.** Global rule for any content update (a skill, a rule, `AGENTS.md`, a doc, config, or anything else). Before changing it, read the current original (for a skill: `SKILL.md` and related files). If the topic already exists, update or iterate that passage **in place**. If it does not exist yet, add it at the **fitting place** (the section where that kind of content belongs), not by default at the end of the file.

Where to edit:

1. Edit the **canonical git repo** of that skill: the one GitHub checkout (see `references/startup-and-layout.md` § Install paths; `<skills path>/<name>` is that checkout, or a link to it on Cloud). Keep a single copy (no project hook copies, no copies under other agent apps).
2. If `<skills path>/<name>` is a symlink, the repo it points to is the one to commit and push.

Skill shape, README and companion files, 叫法 and file language are decided by `/jeffrey-agent-check-skill`; read its `common.md` (shared norms) and `skill-authoring.md` (skill shape) when editing any skill.

This applies to `jeffrey-agent-workflow-skill` (`https://github.com/jeffrey0328/jeffrey-agent-workflow-skill`) and to every other skill.

## Memory updates

**Ask before every write; tell the user what changed.** The write gate — a question card before any create, update or delete of a memory entry (either scope, topic file or index line), batched per turn — is `jeffrey-agent-check-skill` `references/memory-norms.md` § Write. After a write, say in the conversation which memory changed, what it now says in one plain-language line, and why.

**Memory writer.** Writing memory entries is `advanced` work (`references/tier-models.md` § Tier set). Verbatim records of the user's own corrections may be written by the current chat quoting the user's words.

**Auto-maintain the user's profile (2026-11-21).** User-scope memory keeps a living profile of the user's decision tendencies and language system (`user-decision-language-profile`). Whenever the user's messages reveal a new or changed tendency, term, or communication preference, update that profile in place in the same turn — do not wait to be asked, and do not make the user repeat what is settled. The update goes through the write gate above like any other memory write. Facts about the user go to the profile; durable agent-behavior rules go to the fitting skill, not memory.
