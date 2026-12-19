#!/usr/bin/env python3
"""Where does this checkout rest, and is it level with the remote?

When: first turn of a conversation, before using a skill or project, and before
cutting a work branch (references/git-workflow.md, references/startup-and-layout.md).

    python scripts/git_state.py [--repo DIR] --agent NAME [--no-fetch] [--json]
    python scripts/git_state.py [--repo DIR] --agent NAME --branch-name SLUG [--task ID]

NAME is the lowercase name of the current agent app. A base branch `<NAME>/main`
counts as existing only when `origin/<NAME>/main` carries `<NAME>-spec.md`; without
it the checkout belongs on the trunk. Exit 0: nothing to do; exit 1: flags found.
"""
import argparse
import json
import subprocess
import sys

MOVES = {
    "NO_REPO": "the folder is not a git repository: create the repository first (ask the user for its name or URL)",
    "NO_REMOTE": "the repository has no remote: create the remote first (ask the user for its name or URL)",
    "FETCH_FAILED": "fetch failed: report it; do not judge the other flags",
    "DETACHED": "HEAD is detached: judge the unfinished work, then switch to the branch it belongs on",
    "NOT_ON_EXPECTED": "not on the branch it belongs on: judge any unfinished work, then switch there",
    "ON_WORK_BRANCH": "on a work branch: finish or park the work first; never fast-forward over it",
    "BEHIND_REMOTE": "behind its remote branch: fast-forward only (git pull --ff-only)",
    "UNPUSHED": "commits not pushed: push them on their own branch and pull request, or judge them first",
    "NO_UPSTREAM": "branch is not on the remote yet: push it, or judge it first",
    "BEHIND_TRUNK": "does not contain the latest trunk: run the update flow (merge the trunk in on a sync branch, then pull request)",
    "DIRTY": "uncommitted changes: judge them; to park them, commit locally on their own branch first",
    "EDITING_PROTECTED": "uncommitted edits sit on the trunk or a base branch, which are never edited directly: move them onto a work branch before going on",
}


def git(repo, *args):
    p = subprocess.run(
        ["git", "-C", repo, *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return p.returncode, p.stdout.strip()


def count(repo, spec):
    code, out = git(repo, "rev-list", "--count", spec)
    return int(out) if code == 0 and out.isdigit() else None


def exists(repo, ref):
    return git(repo, "rev-parse", "--verify", "--quiet", ref)[0] == 0


def branches(repo, agent):
    """(trunk, base): base is `<agent>/main` only when origin/<agent>/main carries `<agent>-spec.md`, else None."""
    code, trunk_ref = git(repo, "symbolic-ref", "--short", "-q", "refs/remotes/origin/HEAD")
    trunk = trunk_ref.split("/", 1)[1] if code == 0 and "/" in trunk_ref else "main"
    base = None
    if agent and exists(repo, f"origin/{agent}/main"):
        tree = git(repo, "ls-tree", "--name-only", f"origin/{agent}/main", f"{agent}-spec.md")[1]
        if tree:
            base = f"{agent}/main"
    return trunk, base


def check(repo, agent, fetch=True):
    r = {"repo": repo, "agent": agent, "flags": [], "facts": {}}
    flags = r["flags"]
    code, top = git(repo, "rev-parse", "--show-toplevel")
    if code:
        flags.append("NO_REPO")
        return r
    repo = top
    r["repo"] = top
    if not git(repo, "remote")[1]:
        flags.append("NO_REMOTE")
        return r
    if fetch and git(repo, "fetch", "--quiet", "--prune")[0]:
        flags.append("FETCH_FAILED")
        return r

    code, head = git(repo, "symbolic-ref", "--short", "-q", "HEAD")
    branch = head if code == 0 else None
    trunk, base = branches(repo, agent)
    expected = base or trunk
    r["facts"].update(branch=branch, trunk=trunk, base=base, expected=expected)

    if branch is None:
        flags.append("DETACHED")
    else:
        if branch != expected:
            work = agent and (branch.startswith(f"{agent}/") or branch.startswith("sync/"))
            flags.append("ON_WORK_BRANCH" if work else "NOT_ON_EXPECTED")
        if exists(repo, f"origin/{branch}"):
            behind = count(repo, f"HEAD..origin/{branch}")
            ahead = count(repo, f"origin/{branch}..HEAD")
            r["facts"].update(behind_remote=behind, unpushed=ahead)
            if behind:
                flags.append("BEHIND_REMOTE")
            if ahead:
                flags.append("UNPUSHED")
        else:
            flags.append("NO_UPSTREAM")
        if branch != trunk and exists(repo, f"origin/{trunk}"):
            behind_trunk = count(repo, f"HEAD..origin/{trunk}")
            r["facts"]["behind_trunk"] = behind_trunk
            if behind_trunk:
                flags.append("BEHIND_TRUNK")

    dirty = [l for l in git(repo, "status", "--porcelain")[1].splitlines() if l.strip()]
    r["facts"]["dirty_files"] = len(dirty)
    if dirty:
        flags.append("EDITING_PROTECTED" if branch in {trunk, base} else "DIRTY")
    return r


def branch_name(repo, agent, slug, task=None):
    code, h = git(repo, "rev-parse", "--short=4", "HEAD")
    if code:
        raise SystemExit("no commit to cut from")
    prefix = f"{agent}/task-{task}-{slug}" if task else f"{agent}/{slug}"
    return f"{prefix}-{h}"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--agent", required=True)
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--branch-name", metavar="SLUG")
    ap.add_argument("--task", metavar="ID")
    a = ap.parse_args(argv)

    if a.branch_name:
        print(branch_name(a.repo, a.agent, a.branch_name, a.task))
        return 0
    r = check(a.repo, a.agent, fetch=not a.no_fetch)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        f = r["facts"]
        print(f"{r['repo']}: on {f.get('branch')}, belongs on {f.get('expected')}"
              f" (trunk {f.get('trunk')}, base {f.get('base') or 'none'})")
        for flag in r["flags"]:
            print(f"  {flag}: {MOVES[flag]}")
        if not r["flags"]:
            print("  OK")
    return 1 if r["flags"] else 0


if __name__ == "__main__":
    sys.exit(main())
