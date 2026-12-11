# Update loop

This skill is evolving (`kind.txt` is `演进`). Follow `jeffrey-agent-check-skill/references/skill-authoring.md` § Experience records + § Skill kind for record layout, `## Distilled`, steps-before-content, the three-line user brief (更新标准 / 更新依据 / 更新条目), and cases after repeated failure. Apply that mechanism here:

- **Observe.** When the user corrects an agent, a step fails, or a hand-done step repeats, note the task kind, what happened and what the cause was.
- **Record.** Append generic entries to `memory/pitfalls.md` (Symptom, Cause, Do next time, Applies to, Logged); no names, machine paths or accounts.
- **Turn into steps.** Move a pattern into the fitting reference (`references/git-workflow.md`, `references/conversation-norms.md`, `references/project-rules.md`, `references/external-cli-dispatch.md`, ...) or into a script in `scripts/` once it becomes ordered steps, and mark the record. Correct wrong or outdated skill text in place without a prior record; a mistake that can be a script check follows `references/corrections.md` § From the first correction.
- **Cases.** When a rule is repeatedly misapplied despite its text, add a real case to `examples/` and point to its record.
- **Discover on your own.** After work that touches this skill's domain (Git flow, conversation norms, project rules, dispatch), look for what the work showed that the skill does not yet hold: a manual step done a second time, a user preference, a failure with its cause, a case, wrong or outdated text. Put it into the skill through this loop without waiting to be asked, and give the three-line brief afterwards.
