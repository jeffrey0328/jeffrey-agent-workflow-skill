"""Tests for preflight.py: a remote and clones in a temp folder; one command syncs or reports."""
import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest

import preflight


def run(cwd, *args):
    subprocess.run(["git", "-C", cwd, "-c", "user.name=t", "-c", "user.email=t@t", *args],
                   check=True, capture_output=True, text=True)


def commit(cwd, name, text="x"):
    with open(os.path.join(cwd, name), "w", encoding="utf-8") as f:
        f.write(text)
    run(cwd, "add", "-A")
    run(cwd, "commit", "-q", "-m", name)


class Preflight(unittest.TestCase):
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

    def push_from_other(self, name):
        if not os.path.isdir(self.other):
            subprocess.run(["git", "clone", "-q", self.remote, self.other], check=True, capture_output=True)
        commit(self.other, name)
        run(self.other, "push", "-q", "origin", "HEAD:main")

    def call(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = preflight.main(["--agent", "opencode", *args])
        return code, out.getvalue()

    def test_clean_checkout_is_zero(self):
        code, out = self.call("--skill", self.work)
        self.assertEqual(code, 0)
        self.assertIn("OK", out)

    def test_behind_remote_fast_forwards(self):
        self.push_from_other("b.txt")
        self.assertFalse(os.path.exists(os.path.join(self.work, "b.txt")))
        code, out = self.call("--skill", self.work)
        self.assertEqual(code, 0)
        self.assertIn("synced", out)
        self.assertTrue(os.path.exists(os.path.join(self.work, "b.txt")))

    def test_behind_remote_json_reports_synced(self):
        self.push_from_other("b.txt")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = preflight.main(["--agent", "opencode", "--skill", self.work, "--json"])
        data = json.loads(out.getvalue())
        self.assertEqual(code, 0)
        self.assertTrue(data["results"][0]["synced"])
        self.assertEqual(data["results"][0]["flags"], [])

    def test_dirty_checkout_is_left_alone(self):
        self.push_from_other("b.txt")
        with open(os.path.join(self.work, "local.txt"), "w", encoding="utf-8") as f:
            f.write("mine")
        code, out = self.call("--skill", self.work)
        self.assertEqual(code, 1)
        self.assertIn("needs attention", out)
        self.assertIn("EDITING_PROTECTED", out)
        self.assertFalse(os.path.exists(os.path.join(self.work, "b.txt")))
        self.assertTrue(os.path.exists(os.path.join(self.work, "local.txt")))

    def test_behind_trunk_is_reported_not_merged(self):
        run(self.work, "checkout", "-q", "-b", "opencode/main")
        commit(self.work, "opencode-spec.md")
        run(self.work, "push", "-q", "-u", "origin", "opencode/main")
        run(self.work, "checkout", "-q", "main")
        self.push_from_other("trunk.txt")
        run(self.work, "checkout", "-q", "opencode/main")
        code, out = self.call("--skill", self.work)
        self.assertEqual(code, 1)
        self.assertIn("BEHIND_TRUNK", out)
        self.assertNotIn("synced", out)
        self.assertFalse(os.path.exists(os.path.join(self.work, "trunk.txt")))

    def test_unpushed_commit_is_not_touched(self):
        commit(self.work, "mine.txt")
        code, out = self.call("--skill", self.work)
        self.assertEqual(code, 1)
        self.assertIn("UNPUSHED", out)

    def test_multiple_checkouts_and_no_target_is_an_error(self):
        second = os.path.join(self.tmp.name, "second")
        subprocess.run(["git", "clone", "-q", self.remote, second], check=True, capture_output=True)
        code, out = self.call("--skill", self.work, "--skill", second)
        self.assertEqual(code, 0)
        self.assertEqual(out.count("OK"), 2)
        with self.assertRaises(SystemExit):
            self.call()


if __name__ == "__main__":
    unittest.main()
