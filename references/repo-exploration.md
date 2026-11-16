# Repo exploration: avoid full recursive scans (tool timeouts)

When exploring **any** user repo—not only during skill authoring—agent shell and search tools may **hang or hit timeouts** on whole-tree recursive listing. This is **not** a compile or build failure; it is **over-broad I/O** (e.g. waiting several minutes, then **interrupted** with no useful result).

## Typical failure patterns

- Shell: `Get-ChildItem -Recurse`, `find`, or unconstrained file walks over a **plugin root**, **monorepo root**, or trees that include `Intermediate/`, `Binaries/`, `DerivedDataCache/`, `.git`, `node_modules`.
- Symptom: the user sees the agent **stuck waiting**; the session may abort the command after a long block.

## Prefer (small scope, named paths)

1. Start from paths the **user named** or from descriptors (`.uplugin`, `*.Build.cs`, `Source/<Module>/`).
2. Use **Glob** / **Grep** with a **directory prefix** (e.g. `Source/MyEditor/Public/MyFeature/`), not the entire plugin or repo root.
3. **Read** specific files once located; audit one folder at a time when checking layout or counts.
4. **Exclude** build artifacts unless the task requires them.

## UE plugin example

| Avoid | Prefer |
|-------|--------|
| `Get-ChildItem Plugins/MyPlugin -Recurse` | Glob under `Plugins/MyPlugin/Source/MyEditor/Public/MyFeature/` |
| Grep all of `Plugins/` | Grep with `path: …/Source/…` and a symbol or `#include` string |

If a broad scan is truly needed, **narrow first** (e.g. `Source/` only; `*.h` / `*.cpp` only) and state the scope so the user knows you are avoiding timeouts.

**After a timeout**: do **not** retry the same recursive command; switch to targeted Glob / Grep / Read and report what completed vs what was blocked.
