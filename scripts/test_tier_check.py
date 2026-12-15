"""Tests for tier_check.py: temp files only, no network. The script only validates; it never merges."""
import contextlib
import copy
import io
import json
import os
import tempfile
import unittest

import tier_check

GOOD = {
    "advanced": {"model": "prov/big", "run": "agent"},
    "pure": [{"model": "prov/small", "run": "agent"}, {"model": "gpt-x", "run": "cli", "cli": "codex"}],
    "design": {"model": "img-1", "run": "cli", "cli": "codex"},
    "fallback": {"model": "prov/other", "run": "agent"},
}
POOL = ["prov/big", "prov/small", "prov/other", "prov/new"]


class TierCheck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name
        self.glob = os.path.join(self.dir, "tier-models.json")
        self.project = os.path.join(self.dir, "proj")
        os.makedirs(os.path.join(self.project, ".opencode"))
        self.override = os.path.join(self.project, ".opencode", "tier-models.json")
        self.pool = os.path.join(self.dir, "pool.json")
        self.write(self.pool, POOL)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, data):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)

    def good(self, **changes):
        d = copy.deepcopy(GOOD)
        for k, v in changes.items():
            if v is None:
                d.pop(k)
            else:
                d[k] = v
        return d

    def run_check(self, glob=GOOD, override=None, pool=True, project=True, sep=None):
        if glob is not None:
            self.write(self.glob, glob)
        if override is not None:
            self.write(self.override, override)
        return tier_check.run_checks(self.glob, self.override if project else None, self.pool if pool else None, sep)

    def findings(self, report, severity=None, code=None):
        return [f for f in report["findings"] if (severity is None or f["severity"] == severity) and (code is None or f["code"] == code)]

    def must(self, report):
        return [f for f in report["findings"] if f["severity"] == "must-fix"]

    def test_clean_with_pool_and_no_override(self):
        r = self.run_check()
        self.assertEqual(self.must(r), [])
        self.assertEqual([(f["code"], f["severity"]) for f in r["findings"]], [("C3", "info")])
        self.assertEqual(r["override"]["exists"], False)
        self.assertTrue(r["global"]["exists"])

    def test_without_pool_one_review_finding(self):
        r = self.run_check(pool=False)
        review = self.findings(r, "review")
        self.assertEqual(len(review), 1)
        self.assertIn("--pool", review[0]["text"])
        self.assertEqual(self.must(r), [])

    def test_global_file_missing(self):
        r = self.run_check(glob=None)
        self.assertEqual(r["global"]["exists"], False)
        self.assertEqual([(f["code"], f["severity"]) for f in self.must(r)], [("C1", "must-fix")])
        self.assertIn("global tier file missing", self.must(r)[0]["text"])

    def test_global_file_that_is_not_json(self):
        with open(self.glob, "w") as f:
            f.write("{nope")
        r = self.run_check(glob=None)
        self.assertEqual(self.must(r)[0]["code"], "C1")

    def test_missing_key(self):
        r = self.run_check(glob=self.good(fallback=None))
        m = self.findings(r, "must-fix", "C1")
        self.assertEqual(len(m), 1)
        self.assertIn("'fallback'", m[0]["text"])

    def test_unknown_keys_including_the_old_ones(self):
        d = self.good()
        d["host"] = {"model": "prov/big", "run": "agent"}
        d["decompose"] = {"model": "prov/big", "run": "agent"}
        r = self.run_check(glob=d)
        texts = [f["text"] for f in self.findings(r, "must-fix", "C1")]
        self.assertEqual(len(texts), 2)
        self.assertTrue(any("'host'" in t and "delete or rename" in t for t in texts))
        self.assertTrue(any("'decompose'" in t for t in texts))

    def test_comment_and_version_keys(self):
        d = self.good()
        d["_comment"] = "x"
        d["version"] = 1
        r = self.run_check(glob=d)
        self.assertEqual(len(self.findings(r, "must-fix", "C2")), 2)
        self.assertEqual(self.findings(r, "must-fix", "C1"), [])

    def test_invalid_values(self):
        bad = {
            "advanced": {"model": "prov/big", "run": "cli", "cli": "codex"},
            "pure": [],
            "design": [{"model": "img", "run": "agent"}],
            "fallback": {"model": " ", "run": "agent"},
        }
        r = self.run_check(glob=bad)
        text = " | ".join(f["text"] for f in self.findings(r, "must-fix", "C2"))
        self.assertIn("advanced must have run: agent", text)
        self.assertIn("list is empty", text)
        self.assertIn("a list is only allowed for pure, not for design", text)
        self.assertIn("no model name", text)

    def test_cli_field_rules(self):
        cases = [
            {"model": "m", "run": "cli"},
            {"model": "m", "run": "cli", "cli": "gemini"},
            {"model": "m", "run": "agent", "cli": "codex"},
            {"model": "m", "run": "shell"},
            "just-a-name",
        ]
        for c in cases:
            r = self.run_check(glob=self.good(fallback=c), pool=False)
            self.assertTrue(self.findings(r, "must-fix", "C2"), c)

    def test_pure_may_be_a_list_of_valid_objects(self):
        r = self.run_check()
        self.assertEqual(self.findings(r, "must-fix", "C2"), [])

    def test_override_absent_is_info_not_error(self):
        r = self.run_check()
        info = self.findings(r, "info", "C3")
        self.assertEqual(len(info), 1)
        self.assertIn("project follows the global file", info[0]["text"])
        self.assertFalse(r["override"]["exists"])

    def test_override_without_project_is_not_checked(self):
        r = self.run_check(project=False)
        self.assertEqual(r["findings"], [])
        self.assertIsNone(r["override"]["path"])

    def test_override_with_a_difference_is_clean(self):
        r = self.run_check(override={"pure": {"model": "prov/new", "run": "agent"}})
        self.assertEqual(self.must(r), [])
        self.assertTrue(r["override"]["exists"])

    def test_override_unknown_key(self):
        r = self.run_check(override={"host": {"model": "prov/new", "run": "agent"}})
        m = self.findings(r, "must-fix", "C3")
        self.assertEqual(len(m), 1)
        self.assertIn("'host'", m[0]["text"])

    def test_override_value_equal_to_global(self):
        r = self.run_check(override={"advanced": GOOD["advanced"], "pure": {"model": "prov/new", "run": "agent"}})
        m = self.findings(r, "must-fix", "C3")
        self.assertEqual(len(m), 1)
        self.assertIn("equals the global value", m[0]["text"])

    def test_override_invalid_value(self):
        r = self.run_check(override={"advanced": {"model": "prov/new", "run": "cli", "cli": "agent"}})
        self.assertTrue(self.findings(r, "must-fix", "C3"))

    def test_forbidden_model_shapes(self):
        for name in ["byok:abc", "123e4567-e89b-12d3-a456-426614174000", "sk-abc123", "my-token-model"]:
            r = self.run_check(glob=self.good(fallback={"model": name, "run": "agent"}), pool=False)
            self.assertTrue(self.findings(r, "must-fix", "C4"), name)

    def test_forbidden_shape_in_the_override(self):
        r = self.run_check(override={"pure": {"model": "byok:x", "run": "agent"}}, pool=False)
        self.assertTrue(self.findings(r, "must-fix", "C4"))

    def test_provider_name_carrying_token_is_not_a_secret_with_sep(self):
        r = self.run_check(glob=self.good(advanced={"model": "token-plan-prov/big", "run": "agent"}), pool=False, sep="/")
        self.assertEqual(self.findings(r, "must-fix", "C4"), [])

    def test_secret_word_in_the_model_part_is_still_flagged_with_sep(self):
        for name in ["prov/my-token-model", "prov/sk-abc123"]:
            r = self.run_check(glob=self.good(fallback={"model": name, "run": "agent"}), pool=False, sep="/")
            self.assertTrue(self.findings(r, "must-fix", "C4"), name)

    def test_secret_word_without_sep_still_scans_the_whole_value(self):
        r = self.run_check(glob=self.good(advanced={"model": "token-plan-prov/big", "run": "agent"}), pool=False)
        self.assertTrue(self.findings(r, "must-fix", "C4"))

    def test_byok_prefix_is_flagged_even_with_sep(self):
        r = self.run_check(glob=self.good(fallback={"model": "byok:abc/x", "run": "agent"}), pool=False, sep="/")
        self.assertTrue(self.findings(r, "must-fix", "C4"))

    def test_pool_rejects_unknown_agent_model_even_for_advanced(self):
        r = self.run_check(glob=self.good(advanced={"model": "prov/ghost", "run": "agent"}))
        m = self.findings(r, "must-fix", "C4")
        self.assertEqual(len(m), 1)
        self.assertIn("prov/ghost", m[0]["text"])

    def test_pool_ignores_cli_models_and_checks_the_override(self):
        r = self.run_check(override={"fallback": {"model": "prov/ghost", "run": "agent"}})
        self.assertEqual(len(self.findings(r, "must-fix", "C4")), 1)
        r = self.run_check(override={"design": {"model": "other-img", "run": "cli", "cli": "codex"}})
        self.assertEqual(self.findings(r, "must-fix", "C4"), [])

    def test_unreadable_pool_file(self):
        with open(self.pool, "w") as f:
            f.write("not json")
        r = self.run_check()
        self.assertTrue(self.findings(r, "must-fix", "C4"))

    def test_c5_reports_a_model_offered_by_several_providers(self):
        self.write(self.pool, POOL + ["other/small"])
        r = self.run_check(sep="/")
        c5 = self.findings(r, "review", "C5")
        self.assertEqual(len(c5), 1)
        self.assertIn("prov/small", c5[0]["text"])
        self.assertIn("other, prov", c5[0]["text"])
        self.assertIn("every dispatch", c5[0]["text"])
        self.assertEqual(self.must(r), [])

    def test_c5_silent_when_one_provider_offers_the_model(self):
        r = self.run_check(sep="/")
        self.assertEqual(self.findings(r, code="C5"), [])

    def test_c5_silent_without_the_separator(self):
        self.write(self.pool, POOL + ["other/small"])
        r = self.run_check()
        self.assertEqual(self.findings(r, code="C5"), [])

    def test_c5_uses_the_effective_override_value(self):
        self.write(self.pool, POOL + ["other/new"])
        r = self.run_check(override={"pure": {"model": "prov/new", "run": "agent"}}, sep="/")
        c5 = self.findings(r, "review", "C5")
        self.assertEqual(len(c5), 1)
        self.assertIn("prov/new", c5[0]["text"])

    def test_c5_skips_advanced_and_cli_values(self):
        self.write(self.pool, POOL + ["other/big"])
        r = self.run_check(sep="/")
        self.assertEqual(self.findings(r, code="C5"), [])

    def test_c5_checks_fallback(self):
        self.write(self.pool, POOL + ["other/other"])
        r = self.run_check(sep="/")
        c5 = self.findings(r, "review", "C5")
        self.assertEqual(len(c5), 1)
        self.assertIn("'fallback'", c5[0]["text"])

    def test_c5_review_keeps_exit_code_zero(self):
        self.write(self.glob, GOOD)
        self.write(self.pool, POOL + ["other/small"])
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = tier_check.main(["--agent", "opencode", "--global", self.glob,
                                    "--pool", self.pool, "--provider-sep", "/"])
        self.assertEqual(code, 0)
        self.assertIn("[review] C5", buf.getvalue())

    def test_cli_json_output_and_exit_codes(self):
        self.write(self.glob, GOOD)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = tier_check.main(["--agent", "opencode", "--project", self.project, "--global", self.glob,
                                    "--pool", self.pool, "--json"])
        self.assertEqual(code, 0)
        out = json.loads(buf.getvalue())
        self.assertEqual(set(out), {"global", "override", "findings"})
        self.assertEqual(out["override"]["path"], self.override)
        self.assertEqual(out["override"]["exists"], False)
        self.write(self.glob, self.good(pure=None))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = tier_check.main(["--agent", "opencode", "--global", self.glob, "--pool", self.pool])
        self.assertEqual(code, 1)
        self.assertIn("[must-fix] C1", buf.getvalue())

    def test_override_rel_default_follows_the_agent(self):
        os.makedirs(os.path.join(self.project, ".claude"))
        self.write(self.glob, GOOD)
        self.write(os.path.join(self.project, ".claude", "tier-models.json"), {"pure": {"model": "prov/new", "run": "agent"}})
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            tier_check.main(["--agent", "claude", "--project", self.project, "--global", self.glob, "--pool", self.pool, "--json"])
        self.assertTrue(json.loads(buf.getvalue())["override"]["exists"])


if __name__ == "__main__":
    unittest.main()
