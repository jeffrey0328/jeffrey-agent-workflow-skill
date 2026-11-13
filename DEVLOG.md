# DEVLOG

## 2026-11-13

- Initialized private skill repo `jeffrey-agent-workflow-skill` (skill id `agent-workflow`).
- `SKILL.md` holds the operating rules Jeffrey supplied; remaining body TBD, do not invent process.
- Default required: attach `/agent-workflow` on the first turn of every conversation; do not wait to be named.
- Every skill update: read current text first (edit in place, do not append); push to GitHub on the same turn. A skill lives on GitHub. Same on every machine: if there is no repo yet, create it when possible; remind Jeffrey only when create actually failed.
- Spoken names live only in each skill's `SKILL.md` (`## Names` + YAML `description`). Cursor matches on `description`. Do not copy names into `.mdc`.
- Creating a skill: ask Jeffrey for 叫法 first; English `README.md` (GitHub default) + Chinese `README.zh.md` (one-click jump); English everywhere else; push to GitHub the same turn. Jeffrey reads the Chinese README; refresh both on every update.
- Product / project repos: Chinese `README.md` (what it is) + Chinese `DEVLOG.md` (how far); everything else English. Check both on every update.
