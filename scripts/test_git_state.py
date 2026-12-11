"""Tests for git_state.py: build a remote and a clone in a temp folder and check each flag."""
import os
import subprocess
import tempfile
import unittest

import git_state


def run(cwd, *args):
    subprocess.run(["git", "-C", cwd, "-c", "user.name=t", "-c", "user.email=t@t", *args],
                   check=True, capture_output=True, text=True)


def commit(cwd, name, text="x"):
    with open(os.path.join(cwd, name), "w", encoding="utf-8") as f:
        f.write(text)
    run(cwd, "add", "-A")
    run(cwd, "commit", "-q", "-m", name)


class GitState(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.tmp.name
        self.remote = os.path.join(t, "remote.git")
        self.work = os.path.join(t, "work")
        self.other = os.path.join(t, "other")
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", self.remote], check=True)
        subprocess.run(["git", "clone", "-q", self.remote, self.work], check=True, capture_output=True)
        run(self.work, "checkout", "-q", "-b", "main")
        commit(self.work, "a.txt")
        run(self.work, "push", "-q", "-u", "origin", "main")
        run(self.work, "remote", "set-head", "origin", "main")

    def tearDown(self):
        self.tmp.cleanup()

    def flags(self, agent="opencode"):
        return git_state.check(self.work, agent)["flags"]

    def test_clean_on_trunk_without_base(self):
        self.assertEqual(self.flags(), [])

    def test_no_repo_and_no_remote(self):
        empty = os.path.join(self.tmp.name, "empty")
        os.makedirs(empty)
        self.assertEqual(git_state.check(empty, "opencode")["flags"], ["NO_REPO"])
        local = os.path.join(self.tmp.name, "local")
        subprocess.run(["git", "init", "-q", local], check=True)
        self.assertEqual(git_state.check(local, "opencode")["flags"], ["NO_REMOTE"])

    def test_dirty_and_unpushed(self):
        with open(os.path.join(self.work, "b.txt"), "w") as f:
            f.write("y")
        self.assertEqual(self.flags(), ["EDITING_PROTECTED"])
        run(self.work, "add", "-A")
        run(self.work, "commit", "-q", "-m", "b")
        self.assertEqual(self.flags(), ["UNPUSHED"])

    def test_behind_remote(self):
        subprocess.run(["git", "clone", "-q", self.remote, self.other], check=True, capture_output=True)
        commit(self.other, "c.txt")
        run(self.other, "push", "-q", "origin", "HEAD:main")
        self.assertEqual(self.flags(), ["BEHIND_REMOTE"])

    def test_base_branch_belongs_only_with_spec_file(self):
        run(self.work, "checkout", "-q", "-b", "opencode/main")
        run(self.work, "push", "-q", "-u", "origin", "opencode/main")
        run(self.work, "checkout", "-q", "main")
        self.assertEqual(self.flags(), [])  # no spec file: trunk is where it belongs
        run(self.work, "checkout", "-q", "opencode/main")
        commit(self.work, "opencode-spec.md")
        run(self.work, "push", "-q", "origin", "opencode/main")
        run(self.work, "checkout", "-q", "main")
        self.assertEqual(self.flags(), ["NOT_ON_EXPECTED"])

    def test_behind_trunk_on_base(self):
        run(self.work, "checkout", "-q", "-b", "opencode/main")
        commit(self.work, "opencode-spec.md")
        run(self.work, "push", "-q", "-u", "origin", "opencode/main")
        self.assertEqual(self.flags(), [])
        run(self.work, "checkout", "-q", "main")
        commit(self.work, "d.txt")
        run(self.work, "push", "-q", "origin", "main")
        run(self.work, "checkout", "-q", "opencode/main")
        self.assertEqual(self.flags(), ["BEHIND_TRUNK"])

    def test_dirty_on_a_work_branch_is_only_dirty(self):
        run(self.work, "checkout", "-q", "-b", "opencode/thing-abcd")
        with open(os.path.join(self.work, "b.txt"), "w") as f:
            f.write("y")
        flags = self.flags()
        self.assertIn("DIRTY", flags)
        self.assertNotIn("EDITING_PROTECTED", flags)

    def test_work_branch_and_name(self):
        run(self.work, "checkout", "-q", "-b", "opencode/thing-abcd")
        self.assertIn("ON_WORK_BRANCH", self.flags())
        name = git_state.branch_name(self.work, "opencode", "thing", "7")
        self.assertRegex(name, r"^opencode/task-7-thing-[0-9a-f]{4}$")


if __name__ == "__main__":
    unittest.main()
