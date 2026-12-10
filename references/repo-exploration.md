# Repo exploration: avoid full recursive scans (tool timeouts)

When exploring **any** user repo—not only during skill authoring—agent shell and search tools may **hang or hit timeouts** on whole-tree recursive listing. This is **not** a compile or build failure; it is **over-broad I/O**. Name the directory before any recursive listing or search.

## Typical failure patterns

- Shell: `Get-ChildItem -Recurse`, `find`, or unconstrained file walks over a **plugin root**, **monorepo root**, or trees that include `Intermediate/`, `Binaries/`, `DerivedDataCache/`, `.git`, `node_modules`.

## Prefer (small scope, named paths)

1. Start from paths the **user named** or from descriptors (`.uplugin`, `*.Build.cs`, `Source/<Module>/`).
2. Use file-finding / search tools with a **directory prefix** (e.g. `Source/MyEditor/Public/MyFeature/`), not the entire plugin or repo root.
3. Read specific files once located; audit one folder at a time when checking layout or counts.
4. **Exclude** build artifacts unless the task requires them.

## UE plugin example

| Avoid | Prefer |
|-------|--------|
| `Get-ChildItem Plugins/MyPlugin -Recurse` | Scoped file-finding under `Plugins/MyPlugin/Source/MyEditor/Public/MyFeature/` |
| Recursive search across all of `Plugins/` | Scoped search under `…/Source/…` for a symbol or `#include` string |

If a broad scan is truly needed, **narrow first** (e.g. `Source/` only; `*.h` / `*.cpp` only) and state the scope so the user knows you are avoiding timeouts.

**After a timeout**: do **not** retry the same recursive command; switch to targeted file-search / file-read tools and report what completed vs what was blocked.
