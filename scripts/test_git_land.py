"""Tests for git_land.py: the planning function, the spec-file check, and whole landings
against a local bare remote with a fake `gh` (no network, the real gh is never called)."""
import contextlib
import io
import os
import subprocess
import tempfile
import unittest

import git_land
import git_state

ENV = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}


def run(cwd, *args):
    return subprocess.run(["git", "-C", cwd, *args], check=True, capture_output=True, text=True).stdout.strip()


def commit(cwd, name, text="x"):
    with open(os.path.join(cwd, name), "w", encoding="utf-8") as f:
        f.write(text)
    run(cwd, "add", "-A")
    run(cwd, "commit", "-q", "-m", name)


class FakeGh:
    """Stands in for `gh`: opens PRs, merges them with a merge commit in a scratch clone, reports state."""

    def __init__(self, remote, scratch, state="MERGED"):
        self.remote, self.scratch, self.state = remote, scratch, state
        self.prs = {}
        subprocess.run(["git", "clone", "-q", remote, scratch], check=True, capture_output=True)

    def __call__(self, *a):
        if a[:2] == ("pr", "create"):
            opt = dict(zip(a[2::2], a[3::2]))
            url = f"https://example.test/pr/{len(self.prs) + 1}"
            self.prs[url] = (opt["--head"], opt["--base"])
            return 0, url, ""
        if a[:2] == ("pr", "merge"):
            head, into = self.prs[a[2]]
            if self.state == "MERGED":
                run(self.scratch, "fetch", "-q", "origin")
                run(self.scratch, "checkout", "-q", "-B", into, f"origin/{into}")
                run(self.scratch, "merge", "-q", "--no-ff", f"origin/{head}", "-m", f"Merge {head}")
                run(self.scratch, "push", "-q", "origin", into)
            return 0, "", ""
        if a[:2] == ("pr", "view"):
            return 0, self.state, ""
        return 1, "", "unexpected gh call"


class Land(unittest.TestCase):
    def setUp(self):
        self._env = {k: os.environ.get(k) for k in ENV}
        os.environ.update(ENV)
        self.tmp = tempfile.TemporaryDirectory()
        t = self.tmp.name
        self.remote = os.path.join(t, "remote.git")
        self.work = os.path.join(t, "work")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", self.remote], check=True)
        subprocess.run(["git", "clone", "-q", self.remote, self.work], check=True, capture_output=True)
        run(self.work, "checkout", "-q", "-b", "main")
        commit(self.work, "a.txt")
        run(self.work, "push", "-q", "-u", "origin", "main")
        run(self.work, "remote", "set-head", "origin", "main")

    def tearDown(self):
        for k, v in self._env.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        self.tmp.cleanup()

    def add_base(self):
        run(self.work, "checkout", "-q", "-b", "opencode/main")
        commit(self.work, "opencode-spec.md", "spec")
        run(self.work, "push", "-q", "-u", "origin", "opencode/main")

    def land(self, gh=None, wait=0):
        f = git_land.preflight(self.work, "opencode")
        steps = git_land.plan("opencode", f["work"], f["trunk"], f["base"], "T", "B", f["shared"], f["tip"])
        gh = gh or FakeGh(self.remote, os.path.join(self.tmp.name, "scratch"))
        git_land.Lander(f["repo"], gh=gh, wait=wait, interval=0, out=lambda *_: None).execute(steps)
        return gh

    def remote_heads(self):
        out = run(self.work, "ls-remote", "--heads", "origin")
        return sorted(l.split("refs/heads/")[1] for l in out.splitlines())

    def remote_files(self, ref):
        return run(self.work, "ls-tree", "-r", "--name-only", ref).splitlines()

    # planning and the spec-file check

    def test_plan_without_base(self):
        ops = [s.op for s in git_land.plan("opencode", "opencode/x-1", "main", None, "T", "B", [], "ab12")]
        self.assertEqual(ops, ["git", "pr_create", "pr_merge", "pr_wait", "git", "git", "git", "delete_branch"])
        steps = git_land.plan("opencode", "opencode/x-1", "main", None, "T", "B", [], "ab12")
        self.assertEqual(steps[1].args[:2], ("opencode/x-1", "main"))
        self.assertEqual(steps[5].args, ("switch", "main"))

    def test_plan_with_base_orders_base_first_then_trunk_then_sync(self):
        steps = git_land.plan("opencode", "opencode/x-1", "main", "opencode/main", "T", "B", ["c" * 40], "ab12")
        prs = [s.args[:2] for s in steps if s.op == "pr_create"]
        self.assertEqual(prs, [("opencode/x-1", "opencode/main"),
                               ("opencode/x-1-trunk", "main"),
                               ("sync/opencode-main-trunk-ab12", "opencode/main")])
        ops = [s.op for s in steps]
        self.assertLess(ops.index("cherry_pick"), ops.index("check_trunk_diff"))
        self.assertLess(ops.index("check_trunk_diff"), ops.index("sync_merge"))
        self.assertEqual(steps[-5].args, ("switch", "opencode/main"))
        self.assertEqual([s.args[0] for s in steps if s.op == "delete_branch"],
                         ["opencode/x-1", "opencode/x-1-trunk", "sync/opencode-main-trunk-ab12"])

    def test_plan_with_base_and_nothing_shared_skips_the_trunk(self):
        steps = git_land.plan("opencode", "opencode/x-1", "main", "opencode/main", "T", "B", [], "ab12")
        self.assertEqual([s.args[:2] for s in steps if s.op == "pr_create"], [("opencode/x-1", "opencode/main")])

    def test_trunk_diff_check_rejects_spec_files(self):
        self.assertEqual(git_land.spec_paths(["a.txt", "docs/opencode-spec.md", "claude-spec.md"]),
                         ["docs/opencode-spec.md", "claude-spec.md"])
        self.assertEqual(git_land.spec_paths(["a.txt", "spec.md", "x/my-spec.txt"]), [])

    def test_classify(self):
        shared, agent_only, mixed = git_land.classify([("1", ["a.txt"]), ("2", ["opencode-spec.md"]),
                                                       ("3", ["opencode-spec.md", "b.txt"])])
        self.assertEqual((shared, agent_only, mixed), (["1"], ["2"], ["3"]))

    def test_origin_slug_names_the_origin_repository_not_upstream(self):
        sub = lambda *a: subprocess.run(a, cwd=self.tmp.name, check=True, capture_output=True)
        d = os.path.join(self.tmp.name, "slug")
        os.makedirs(d)
        subprocess.run(["git", "init", "-q", d], check=True)
        subprocess.run(["git", "-C", d, "remote", "add", "origin", "https://github.com/me/fork.git"], check=True)
        subprocess.run(["git", "-C", d, "remote", "add", "upstream", "https://github.com/them/orig.git"], check=True)
        self.assertEqual(git_land.origin_slug(d), "me/fork")
        subprocess.run(["git", "-C", d, "remote", "set-url", "origin", "git@github.com:me/ssh-fork.git"], check=True)
        self.assertEqual(git_land.origin_slug(d), "me/ssh-fork")

    # refusing to start

    def test_refuses_dirty_and_nothing_to_land_and_trunk(self):
        with self.assertRaises(git_land.Stop):
            git_land.preflight(self.work, "opencode")  # on main, nothing ahead
        run(self.work, "checkout", "-q", "-b", "opencode/x-1")
        with self.assertRaises(git_land.Stop):
            git_land.preflight(self.work, "opencode")  # no commits ahead
        commit(self.work, "b.txt")
        with open(os.path.join(self.work, "c.txt"), "w") as f:
            f.write("dirty")
        with self.assertRaisesRegex(git_land.Stop, "DIRTY"):
            git_land.preflight(self.work, "opencode")

    def test_refuses_a_commit_that_mixes_spec_and_shared_files(self):
        self.add_base()
        run(self.work, "checkout", "-q", "-b", "opencode/x-1")
        with open(os.path.join(self.work, "opencode-spec.md"), "w") as f:
            f.write("more")
        commit(self.work, "b.txt")
        with self.assertRaisesRegex(git_land.Stop, "mixing"):
            git_land.preflight(self.work, "opencode")

    # whole landings

    def test_lands_without_base(self):
        run(self.work, "checkout", "-q", "-b", "opencode/x-1")
        commit(self.work, "b.txt")
        self.land()
        run(self.work, "fetch", "-q", "--prune")
        self.assertEqual(self.remote_heads(), ["main"])
        self.assertIn("b.txt", self.remote_files("origin/main"))
        self.assertEqual(run(self.work, "branch", "--show-current"), "main")
        self.assertEqual(run(self.work, "branch", "--format=%(refname:short)"), "main")
        self.assertEqual(git_state.check(self.work, "opencode")["flags"], [])

    def test_lands_with_base_in_the_stated_order(self):
        self.add_base()
        run(self.work, "checkout", "-q", "-b", "opencode/x-1")
        commit(self.work, "b.txt")
        commit(self.work, "opencode-spec.md", "spec v2")
        tip = run(self.work, "rev-parse", "--short=4", "HEAD")
        gh = self.land()
        self.assertEqual(list(gh.prs.values()),
                         [("opencode/x-1", "opencode/main"), ("opencode/x-1-trunk", "main"),
                          (f"sync/opencode-main-trunk-{tip}", "opencode/main")])
        run(self.work, "fetch", "-q", "--prune")
        self.assertEqual(self.remote_heads(), ["main", "opencode/main"])
        self.assertIn("b.txt", self.remote_files("origin/main"))
        self.assertEqual(git_land.spec_paths(self.remote_files("origin/main")), [])
        self.assertIn("opencode-spec.md", self.remote_files("origin/opencode/main"))
        run(self.work, "merge-base", "--is-ancestor", "origin/main", "origin/opencode/main")
        self.assertEqual(run(self.work, "branch", "--show-current"), "opencode/main")
        self.assertEqual(git_state.check(self.work, "opencode")["flags"], [])

    def test_a_pr_that_does_not_merge_keeps_its_branch(self):
        run(self.work, "checkout", "-q", "-b", "opencode/x-1")
        commit(self.work, "b.txt")
        with self.assertRaisesRegex(git_land.Stop, "did not reach MERGED"):
            self.land(gh=FakeGh(self.remote, os.path.join(self.tmp.name, "scratch"), state="OPEN"))
        self.assertIn("opencode/x-1", self.remote_heads())
        self.assertEqual(run(self.work, "branch", "--show-current"), "opencode/x-1")

    def test_cli_dry_run_prints_steps_and_touches_nothing(self):
        self.add_base()
        run(self.work, "checkout", "-q", "-b", "opencode/x-1")
        commit(self.work, "b.txt")
        before = run(self.work, "ls-remote", "origin")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = git_land.main(["--repo", self.work, "--agent", "opencode", "--title", "T", "--body", "B", "--dry-run"])
        self.assertEqual(code, 0)
        self.assertIn("opencode/x-1-trunk", buf.getvalue())
        self.assertEqual(run(self.work, "ls-remote", "origin"), before)


if __name__ == "__main__":
    unittest.main()
