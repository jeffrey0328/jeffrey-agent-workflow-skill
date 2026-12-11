# local.md (copy this file to local.md on each machine)

Gitignored. Fill real paths on the machine that runs the skill. Do not commit `local.md`.

```text
SKILL_ROOT=
COMMON_LIBRARY_ROOT=
BUN_PATH=
```

`SKILL_ROOT` is the absolute directory that contains this skill's `SKILL.md`.

`COMMON_LIBRARY_ROOT` is the absolute directory that holds every library on this machine (`references/library-structure.md`). Leave it empty until the user chooses a location.

`BUN_PATH` is the absolute path of a `bun` executable on this machine when `bun` is not on the shell's PATH (the repository's `packageManager` names the version). Call it by that path for installs, checks and tests; do not change the PATH or install another copy.
