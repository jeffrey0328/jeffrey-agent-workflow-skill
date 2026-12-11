# Pitfalls

Right-or-wrong failures observed while using this skill. Each entry: Symptom, Cause, Do next time. Layout rules: `jeffrey-agent-check-skill` `references/skill-authoring.md` § Experience records.

## Distilled

(Empty until the log shows a pattern.)

## Log

### Stale skill snapshot read as current rules

**Applies to**: start of a conversation on a Cloud VM that boots from a prebuilt snapshot.
**Symptom**: a snapshot about 8 hours old still carried the previous rule text although the new rule was already on the trunk; a new conversation read the old text as current. A fresh VM also lacked pull requests merged the same day and this skill's newest rules.
**Cause**: the snapshot lags GitHub, and having run the sync was taken as proof that it worked.
**Do next time**: follow `SKILL.md` § Start of conversation: compare `git rev-parse HEAD` with `origin/<branch>` after the fetch, and check that the skill path points at that checkout, before reading any skill file.
**Logged**: 2026-11-15

### Stalled external run that was not dead

**Applies to**: external-CLI dispatch on a proxied machine.
**Symptom**: a batch stayed quiet, retried for about 1 h 45 min, and finished normally once the user reopened the proxy app.
**Cause**: the proxy service was down while the proxy env vars were set; the CLI kept reconnecting.
**Do next time**: follow `references/external-cli-dispatch.md` § Proxy env: probe the log, ask whether the proxy app is up, and do not re-dispatch.
**Logged**: 2026-11-24

### Script file blocked by the machine's execution policy

**Applies to**: any machine whose shell refuses to run script files (`.ps1` on Windows).
**Symptom**: a helper written as a `.ps1` file failed to start with a policy error, and time went into retrying.
**Cause**: the execution policy forbids script files; it is a machine setting, not a bug in the script.
**Do next time**: run the commands inline in the shell, or write the helper in Python; never change or bypass the policy to run the file.
**Logged**: 2026-12-11

### Non-ASCII text piped from the shell into Python came out mangled

**Applies to**: Windows shell sessions that hand Chinese or other non-ASCII text to Python.
**Symptom**: text sent through a pipe or a here-string into `python` arrived as question marks or wrong characters, and a file written from it was corrupt.
**Cause**: the shell and the Python process disagree on the code page of the pipe.
**Do next time**: write the text into a UTF-8 `.py` file (or use `\u` escapes) and run that file; write files with an explicit UTF-8 encoding and `newline=''` so existing line endings stay.
**Logged**: 2026-12-11

### The same multi-step git landing function written by hand again and again

**Applies to**: a session that lands several branches by pull request.
**Symptom**: the same hand-written function (push, pull request, merge, cherry-pick the shared part, sync branch, delete branches) was typed five times in one session, each time with its own small slips.
**Cause**: the Default flow existed only as prose, so each landing was rebuilt from it.
**Do next time**: use `scripts/git_land.py` (`--dry-run` first); turned into steps in `references/git-workflow.md` § Git workflow.
**Logged**: 2026-12-11
