#!/usr/bin/env python3
"""Land the current work branch by pull request, following the Default flow.

When: finished work sits committed on its work branch and has passed its checks
(references/git-workflow.md § Git workflow, Default flow).

    python scripts/git_land.py --repo DIR --agent NAME --title T --body B [--dry-run] [--no-fetch] [--wait SEC]

With a base branch `<NAME>/main` (see git_state.py): the work branch is merged into it by
pull request (merge commit); its shared commits (those that touch no `*-spec.md`) are
cherry-picked onto a branch cut from `origin/<trunk>`, whose diff must hold no `*-spec.md`,
and merged into the trunk; a `sync/<NAME>-main-trunk-<hash4>` branch brings the trunk back
into the base branch; the checkout rests on the base branch and the merged branches are
deleted. Without a base branch: the work branch is merged into the trunk and the checkout
rests there. Never force-pushes; never deletes a branch whose pull request did not merge.
`--dry-run` prints the steps and branch names and runs no git write and no gh call.
Exit 0: landed (or dry run printed); exit 1: stopped, the output says where.
"""
import argparse
import fnmatch
import os
import re
import subprocess
import sys
import time
from collections import namedtuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import git_state  # noqa: E402

BLOCKING = {"NO_REPO", "NO_REMOTE", "FETCH_FAILED", "DETACHED",
            "BEHIND_REMOTE", "BEHIND_TRUNK", "EDITING_PROTECTED", "DIRTY"}

Step = namedtuple("Step", "op text args group", defaults=(None,))


class Stop(Exception):
    pass


def is_spec(path):
    return fnmatch.fnmatchcase(path.replace("\\", "/").rsplit("/", 1)[-1], "*-spec.md")


def spec_paths(paths):
    """The agent-spec files among paths: none may reach the trunk."""
    return [p for p in paths if is_spec(p)]


def classify(commits):
    """commits: [(sha, [paths])] -> (shared, agent_only, mixed) lists of shas."""
    shared, agent_only, mixed = [], [], []
    for sha, paths in commits:
        n = len(spec_paths(paths))
        (shared if n == 0 else agent_only if n == len(paths) else mixed).append(sha)
    return shared, agent_only, mixed


def trunk_branch_name(work):
    return f"{work}-trunk"


def sync_branch_name(agent, tip):
    return f"sync/{agent}-main-trunk-{tip}"


def _pr(head, into, title, body):
    return [
        Step("pr_create", f"open PR {head} -> {into} (gh pr create)", (head, into, title, body)),
        Step("pr_merge", f"merge that PR with a merge commit (gh pr merge --merge)", (head,)),
        Step("pr_wait", f"wait until PR {head} -> {into} is MERGED", (head,)),
    ]


def plan(agent, work, trunk, base, title, body, shared, tip):
    """Ordered steps that land `work`. `shared`: shas for the trunk (base case only);
    `tip`: short hash naming the sync branch. Pure: runs and reads nothing."""
    start = base or trunk
    steps = [Step("git", f"git push -u origin {work}", ("push", "-u", "origin", work)), *_pr(work, start, title, body)]
    steps.append(Step("git", "git fetch origin --prune", ("fetch", "origin", "--prune")))
    deletes = [work]
    if base and shared:
        t = trunk_branch_name(work)
        s = sync_branch_name(agent, tip)
        short = " ".join(x[:8] for x in shared)
        steps += [
            Step("git", f"git switch -c {t} --no-track origin/{trunk}", ("switch", "-c", t, "--no-track", f"origin/{trunk}")),
            Step("cherry_pick", f"git cherry-pick {short}", (shared, work, t)),
            Step("check_trunk_diff", f"check that {t} differs from origin/{trunk} in no *-spec.md", (trunk, work, t)),
            Step("git", f"git push -u origin {t}", ("push", "-u", "origin", t)),
            *_pr(t, trunk, title, body),
            Step("git", "git fetch origin --prune", ("fetch", "origin", "--prune")),
            Step("git", f"git switch -c {s} --no-track origin/{base}", ("switch", "-c", s, "--no-track", f"origin/{base}"), "sync"),
            Step("sync_merge", f"git merge --no-commit --no-ff origin/{trunk} (abort on conflict)", (trunk, base, s), "sync"),
            Step("git", f"git commit -m 'Merge {trunk} into {base}'", ("commit", "-m", f"Merge {trunk} into {base}"), "sync"),
            Step("git", f"git push -u origin {s}", ("push", "-u", "origin", s), "sync"),
            *[st._replace(group="sync") for st in _pr(s, base, f"Merge {trunk} into {base}", f"Brings the trunk back into {base} after: {title}")],
            Step("git", "git fetch origin --prune", ("fetch", "origin", "--prune")),
        ]
        deletes += [(t, None), (s, "sync")]
    steps += [
        Step("git", f"git switch {start}", ("switch", start)),
        Step("git", "git pull --ff-only", ("pull", "--ff-only")),
    ]
    for d in deletes:
        name, group = d if isinstance(d, tuple) else (d, None)
        steps.append(Step("delete_branch", f"delete branch {name} locally and on origin", (name,), group))
    return steps


def run(repo, *cmd):
    p = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def preflight(repo, agent, fetch=True):
    """Read-only look at the checkout. Returns the facts plan() needs, or raises Stop."""
    r = git_state.check(repo, agent, fetch=fetch)
    blocked = [f for f in r["flags"] if f in BLOCKING]
    if blocked:
        raise Stop("not ready to land:\n" + "\n".join(f"  {f}: {git_state.MOVES[f]}" for f in blocked))
    top = r["repo"]
    trunk, base = git_state.branches(top, agent)
    work = r["facts"]["branch"]
    if work in {trunk, base}:
        raise Stop(f"on {work}, which is never landed from: switch to the work branch first")
    start = base or trunk
    if not git_state.exists(top, f"origin/{start}"):
        raise Stop(f"origin/{start} not found")
    if git_state.count(top, f"HEAD..origin/{start}"):
        raise Stop(f"{work} does not contain the latest {start}: update the work branch first")
    ahead = git_state.count(top, f"origin/{start}..HEAD")
    if not ahead:
        raise Stop(f"{work} has no commits ahead of {start}: nothing to land")
    if git_state.git(top, "rev-list", "--merges", f"origin/{start}..HEAD")[1]:
        raise Stop(f"{work} holds merge commits: not handled, judge it by hand")
    shas = git_state.git(top, "rev-list", "--reverse", f"origin/{start}..HEAD")[1].split()
    shared = []
    if base:
        commits = [(s, [p for p in git_state.git(top, "diff-tree", "--root", "--no-commit-id", "--name-only", "-r", s)[1].splitlines() if p])
                   for s in shas]
        shared, agent_only, mixed = classify(commits)
        if mixed:
            raise Stop("commits mixing a *-spec.md with other files cannot go to the trunk: split them first: "
                       + " ".join(m[:8] for m in mixed))
    tip = git_state.git(top, "rev-parse", "--short=4", "HEAD")[1]
    return dict(repo=top, agent=agent, work=work, trunk=trunk, base=base, start=start,
                commits=len(shas), shared=shared, tip=tip)


def origin_slug(repo):
    """owner/name of the GitHub repository behind `origin`, so gh never falls back to `upstream`."""
    code, out, _ = run(repo, "git", "remote", "get-url", "origin")
    m = re.search(r"github\.com[:/]([^/]+/[^/]+?)(?:\.git)?/?$", out.strip()) if code == 0 else None
    return m.group(1) if m else None


class Lander:
    def __init__(self, repo, gh=None, wait=90, interval=2, out=print):
        self.repo, self.wait, self.interval, self.out = repo, wait, interval, out
        slug = origin_slug(repo) if gh is None else None
        self.gh = gh or (lambda *a: run(repo, "gh", *a, *(("-R", slug) if slug else ())))
        self.urls = {}
        self.skip = set()

    def git(self, *args, check=True):
        code, out, err = run(self.repo, "git", *args)
        if check and code:
            raise Stop(f"git {args[0]} failed: {err or out}")
        return code, out

    def drop(self, branch, back):
        self.git("merge", "--abort", check=False)
        self.git("switch", back, check=False)
        self.git("branch", "-D", branch, check=False)

    def do(self, step):
        op, a = step.op, step.args
        if op == "git":
            self.git(*a)
        elif op == "pr_create":
            head, into, title, body = a
            code, out, err = self.gh("pr", "create", "--base", into, "--head", head, "--title", title, "--body", body)
            url = out.splitlines()[-1].strip() if out else ""
            if code or not url:
                raise Stop(f"gh pr create failed: {err or out}")
            self.urls[head] = url
        elif op == "pr_merge":
            code, out, err = self.gh("pr", "merge", self.urls[a[0]], "--merge")
            if code:
                raise Stop(f"gh pr merge failed (the PR stays open, its branch stays): {err or out}")
        elif op == "pr_wait":
            deadline = time.time() + self.wait
            while True:
                code, out, err = self.gh("pr", "view", self.urls[a[0]], "--json", "state", "-q", ".state")
                if code == 0 and out == "MERGED":
                    return
                if code == 0 and out == "CLOSED" or time.time() >= deadline:
                    raise Stop(f"PR {self.urls[a[0]]} did not reach MERGED (state {out or err or 'unknown'}); its branch stays")
                time.sleep(self.interval)
        elif op == "cherry_pick":
            shas, work, t = a
            code, out = self.git("cherry-pick", *shas, check=False)
            if code:
                self.git("cherry-pick", "--abort", check=False)
                self.drop(t, work)
                raise Stop(f"cherry-pick onto the trunk failed (conflict); {t} dropped, the work branch is already merged into the base branch: {out}")
        elif op == "check_trunk_diff":
            trunk, work, t = a
            bad = spec_paths(self.git("diff", "--name-only", f"origin/{trunk}..HEAD")[1].splitlines())
            if bad:
                self.drop(t, work)
                raise Stop(f"trunk branch {t} would carry spec files {bad}; dropped, nothing was pushed for it")
        elif op == "sync_merge":
            trunk, base, s = a
            code, out = self.git("merge", "--no-commit", "--no-ff", f"origin/{trunk}", check=False)
            if code:
                self.drop(s, base)
                raise Stop(f"merging {trunk} into {base} conflicts; sync branch dropped, resolve by hand: {out}")
            if self.git("rev-parse", "-q", "--verify", "MERGE_HEAD", check=False)[0]:
                self.drop(s, base)
                self.skip.add("sync")
                return
            gone = [l[1:].strip() for l in self.git("diff", "--cached", "--name-status")[1].splitlines() if l.startswith("D")]
            if spec_paths(gone):
                self.drop(s, base)
                raise Stop(f"the trunk would delete {spec_paths(gone)} from {base}; sync branch dropped, merge by hand")
        elif op == "delete_branch":
            name = a[0]
            if self.git("rev-parse", "--verify", "--quiet", f"refs/heads/{name}", check=False)[0] == 0:
                self.git("branch", "-d", name)
            if run(self.repo, "git", "ls-remote", "--exit-code", "--heads", "origin", name)[0] == 0:
                self.git("push", "origin", "--delete", name)
        else:
            raise Stop(f"unknown step {op}")

    def execute(self, steps):
        n = len(steps)
        for i, st in enumerate(steps, 1):
            if st.group and st.group in self.skip:
                self.out(f"[{i}/{n}] skipped: {st.text}")
                continue
            self.out(f"[{i}/{n}] {st.text}")
            self.do(st)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--agent", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--body", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-fetch", action="store_true")
    ap.add_argument("--wait", type=int, default=90, help="seconds to wait for each PR to reach MERGED")
    a = ap.parse_args(argv)
    fetch = not (a.no_fetch or a.dry_run)
    try:
        f = preflight(a.repo, a.agent, fetch=fetch)
        steps = plan(a.agent, f["work"], f["trunk"], f["base"], a.title, a.body, f["shared"], f["tip"])
        print(f"{f['repo']}: landing {f['work']} ({f['commits']} commits, {len(f['shared'])} shared) "
              f"into {f['start']}; trunk {f['trunk']}, base {f['base'] or 'none'}")
        if a.dry_run:
            print("dry run: nothing is run" + ("; refs as of the last fetch" if not a.no_fetch else ""))
            for i, st in enumerate(steps, 1):
                print(f"[{i}/{len(steps)}] {st.text}")
            return 0
        Lander(f["repo"], wait=a.wait).execute(steps)
    except Stop as e:
        print(f"STOPPED: {e}")
        return 1
    print(f"landed; checkout rests on {f['start']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
