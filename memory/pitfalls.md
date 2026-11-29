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
