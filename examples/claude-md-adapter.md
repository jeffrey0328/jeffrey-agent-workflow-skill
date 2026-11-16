# CLAUDE.md adapter template (copy to project repo root)

Use when **`AGENTS.md`** is the canonical hub and **`CLAUDE.md`** should only redirect agents that read CLAUDE.md (and humans who expect that filename).

**Do not** paste `AGENTS.md` body here—duplication doubles token load and causes drift.

```markdown
# [ProjectName]

**Canonical agent instructions:** [AGENTS.md](./AGENTS.md) — read that file first.

This file is a **CLAUDE.md adapter** only. Do not duplicate bootstrap text here.
Cross-tool rules live in **`AGENTS.md`**. Project glob rules live in the project's `.mdc` rules directory.

## CLAUDE.md only

(none — add `@AGENTS.md` imports, subagent paths, or settings pointers when needed)
```

Replace `[ProjectName]` with the repo name. Keep this file **under ~15 lines** unless Claude-specific machinery is required.
