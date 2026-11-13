# DEVLOG

## 2026-11-13

- Initialized private skill repo `jeffrey-agent-workflow-skill` (skill id `agent-workflow`).
- `SKILL.md` holds the operating rules Jeffrey supplied; remaining body TBD, do not invent process.
- Default required: attach `/agent-workflow` on the first turn of every conversation; do not wait to be named.
- Skills with a GitHub repo: read current text first (edit in place, do not append); push to GitHub on the same turn.
- Spoken names live only in each skill's `SKILL.md` (`## Names` + YAML `description`). Cursor matches on `description`. Do not copy names into `.mdc`.
- README is two files (`README.md` Chinese, `README.en.md` English) with a language switch. Jeffrey only reads README; every skill update must refresh both if needed. Rest of the skill is English.
