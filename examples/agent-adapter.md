# Agent adapter file template (copy to project repo root)

Use when **`AGENTS.md`** is the canonical hub and one agent needs its own file that only redirects to it. The file name is whatever that agent's spec says; the agent finds it there.

**Do not** paste `AGENTS.md` body here—duplication doubles token load and causes drift.

```markdown
# [ProjectName]

**Canonical agent instructions:** [AGENTS.md](./AGENTS.md) — read that file first.

This file is an **adapter** only. Do not duplicate bootstrap text here.
Cross-tool rules live in **`AGENTS.md`**.

## Agent-only notes

(none — add imports, subagent paths, or settings pointers when this agent needs them)
```

Replace `[ProjectName]` with the repo name. Keep this file **under ~15 lines** unless agent-specific machinery is required.