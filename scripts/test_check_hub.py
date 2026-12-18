"""Tests for check_hub.py on small synthetic skills."""
import pathlib
import tempfile
import unittest

import check_hub

GOOD = """---
name: demo
description: Load before acting; sync the checkout first. Covers work.
---

# Demo

| Situation | Read |
| --- | --- |
| any work | `references/a.md` · `references/cross-reference.md` |

## Spec
Text.
"""


class CheckHub(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name) / "demo-skill"
        (self.root / "references").mkdir(parents=True)
        (self.root / "references" / "a.md").write_text("# A\n\nSee `SKILL.md` § Spec.\n", encoding="utf-8")
        (self.root / "references" / "cross-reference.md").write_text("# Map\n", encoding="utf-8")
        (self.root / "SKILL.md").write_text(GOOD, encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_clean_skill_passes(self):
        self.assertEqual(check_hub.check(self.root), [])

    def test_missing_cited_path_is_flagged(self):
        (self.root / "SKILL.md").write_text(GOOD.replace("references/a.md", "references/nope.md"), encoding="utf-8")
        self.assertTrue(any("cited path missing: references/nope.md" in f for f in check_hub.check(self.root)))

    def test_orphan_reference_is_flagged(self):
        (self.root / "references" / "b.md").write_text("# B\n", encoding="utf-8")
        self.assertTrue(any("orphan reference" in f and "b.md" in f for f in check_hub.check(self.root)))

    def test_hub_only_citation_is_flagged(self):
        (self.root / "references" / "a.md").write_text("See hub § Spec.\n", encoding="utf-8")
        self.assertTrue(any("hub §" in f for f in check_hub.check(self.root)))

    def test_description_without_sync_is_flagged(self):
        (self.root / "SKILL.md").write_text(GOOD.replace("sync the checkout first. ", ""), encoding="utf-8")
        self.assertTrue(any("sync precondition" in f for f in check_hub.check(self.root)))

    def test_unknown_skill_section_is_flagged(self):
        (self.root / "references" / "a.md").write_text("See `SKILL.md` § Gone.\n", encoding="utf-8")
        self.assertTrue(any("SKILL.md § Gone" in f for f in check_hub.check(self.root)))


if __name__ == "__main__":
    unittest.main()
