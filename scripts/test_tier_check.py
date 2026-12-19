"""Tests for lightweight model-pool checks; temp files only, no network."""
import contextlib
import io
import json
import os
import tempfile
import unittest

import tier_check

POOL = ["prov/big", "prov/small", "prov/other", "prov/new"]


class TierCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name
        self.project = os.path.join(self.dir, "proj")
        os.makedirs(os.path.join(self.project, ".opencode"))
        self.pool = os.path.join(self.dir, "pool.json")
        self.write(self.pool, POOL)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, data):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def findings(self, report, severity=None, code=None):
        return [f for f in report["findings"] if (severity is None or f["severity"] == severity) and (code is None or f["code"] == code)]

    def test_missing_global_file_and_project_override_are_irrelevant(self):
        old_global = os.path.join(self.dir, "tier-models.json")
        report = tier_check.run_checks(self.pool)
        self.assertFalse(os.path.exists(old_global))
        self.assertFalse(os.path.exists(os.path.join(self.project, ".opencode", "tier-models.json")))
        self.assertEqual(report["findings"], [])

    def test_valid_pool_passes(self):
        self.assertEqual(tier_check.run_checks(self.pool)["findings"], [])

    def test_without_pool_is_a_review_not_an_error(self):
        report = tier_check.run_checks(None)
        self.assertEqual([(f["severity"], f["code"]) for f in report["findings"]], [("review", "C4")])

    def test_malformed_pool_is_must_fix(self):
        for value in ({"model": "prov/a"}, ["", "prov/a"], [1, "prov/a"]):
            self.write(self.pool, value)
            report = tier_check.run_checks(self.pool)
            self.assertEqual([(f["severity"], f["code"]) for f in report["findings"]], [("must-fix", "C4")])

    def test_unreadable_pool_is_must_fix(self):
        with open(self.pool, "w", encoding="utf-8") as f:
            f.write("not json")
        self.assertEqual(tier_check.run_checks(self.pool)["findings"][0]["severity"], "must-fix")

    def test_provider_ambiguity_is_reported(self):
        self.write(self.pool, POOL + ["other/small"])
        report = tier_check.run_checks(self.pool, "/")
        ambiguity = self.findings(report, "review", "C5")
        self.assertEqual(len(ambiguity), 1)
        self.assertIn("small", ambiguity[0]["text"])
        self.assertIn("other, prov", ambiguity[0]["text"])
        self.assertEqual(self.findings(report, "must-fix"), [])

    def test_provider_ambiguity_is_silent_without_separator(self):
        self.write(self.pool, POOL + ["other/small"])
        self.assertEqual(self.findings(tier_check.run_checks(self.pool)), [])

    def test_cli_json_and_exit_codes(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = tier_check.main(["--agent", "opencode", "--project", self.project,
                                    "--pool", self.pool, "--json"])
        self.assertEqual(code, 0)
        out = json.loads(buf.getvalue())
        self.assertEqual(set(out), {"pool", "findings"})

        with contextlib.redirect_stdout(io.StringIO()):
            code = tier_check.main(["--agent", "opencode", "--pool", self.pool])
        self.assertEqual(code, 0)

        self.write(self.pool, {"model": "prov/a"})
        with contextlib.redirect_stdout(io.StringIO()):
            code = tier_check.main(["--agent", "opencode", "--pool", self.pool])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
