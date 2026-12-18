# local.md (copy this file to local.md on each machine)

Gitignored. Fill real paths on the machine that runs the skill. Do not commit `local.md`.

```text
SKILL_ROOT=
BUN_PATH=
```

`SKILL_ROOT` is the absolute directory that contains this skill's `SKILL.md`.

`BUN_PATH` is the absolute path of a `bun` executable on this machine when `bun` is not on the shell's PATH (the repository's `packageManager` names the version). Call it by that path for installs, checks and tests; do not change the PATH or install another copy.

The common library root key `COMMON_LIBRARY_ROOT` moved to `jeffrey-design-taste-skill/local.example.md` with the library layout (`references/library-structure.md`).
