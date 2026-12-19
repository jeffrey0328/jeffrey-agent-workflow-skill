#!/usr/bin/env python3
"""Sync the checkouts this turn will read, before acting on their text.

When: the first time a skill is invoked in a conversation, and on the first turn
of every conversation for the project repository (references/startup-and-layout.md
§ Start of conversation).

    python scripts/preflight.py --agent NAME --skill DIR [--skill DIR ...] [--project DIR] [--no-fetch] [--json]

For each checkout: when the only flag is BEHIND_REMOTE and the checkout is clean,
it runs `git pull --ff-only`; anything else is reported as needs-attention with
its move (git_state.py MOVES). Exit 0: every checkout is level with its remote;
exit 1: something needs the agent.
"""
import argparse
import json
import sys

import git_state


def sync(repo, agent, fetch=True):
    state = git_state.check(repo, agent, fetch=fetch)
    result = {"repo": state["repo"], "flags": list(state["flags"]), "synced": False,
              "before": None, "after": None, "error": None}
    if result["flags"] == ["BEHIND_REMOTE"]:
        result["before"] = git_state.git(state["repo"], "rev-parse", "--short", "HEAD")[1]
        code, out = git_state.git(state["repo"], "pull", "--quiet", "--ff-only")
        result["after"] = git_state.git(state["repo"], "rev-parse", "--short", "HEAD")[1]
        after_state = git_state.check(state["repo"], agent, fetch=False)
        result["flags"] = list(after_state["flags"])
        result["synced"] = code == 0
        if code != 0:
            result["error"] = out
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--agent", required=True)
    ap.add_argument("--skill", action="append", default=[], metavar="DIR")
    ap.add_argument("--project", action="append", default=[], metavar="DIR")
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    targets = a.skill + a.project
    if not targets:
        ap.error("give at least one --skill DIR or --project DIR")

    results = [sync(t, a.agent, fetch=not a.no_fetch) for t in targets]
    if a.json:
        print(json.dumps({"results": results}, indent=2))
    else:
        for r in results:
            if not r["flags"] and r["synced"]:
                print(f"synced {r['repo']} {r['before']}→{r['after']}")
            elif not r["flags"]:
                print(f"{r['repo']}: OK")
            else:
                print(f"{r['repo']}: needs attention: {', '.join(r['flags'])}")
                for flag in r["flags"]:
                    print(f"  {flag}: {git_state.MOVES.get(flag, 'see references/startup-and-layout.md')}")
                if r["error"]:
                    print(f"  pull failed: {r['error']}")
    return 1 if any(r["flags"] for r in results) else 0


if __name__ == "__main__":
    sys.exit(main())
