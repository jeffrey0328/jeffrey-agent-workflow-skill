import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import check_reply  # noqa: E402

GOOD = """## 改了什么
- 设置页多了一个返回图标，点它回到上一页。

## 实际的变化
- 好处：不用再从别处绕回来。
- 风险或要接受的：对话页的顶部少了设备图标。

[打开任务](https://example.test/projects/14?task=3)"""

# The report that was rejected on 2026-12-12: code names, commands, English terms, no shape.
BAD = """修了 `git_land.py`，让每次 gh 调用都带 -R；PR #29 已合并；BUN_PATH 记在 local.md 里，pre-push 钩子需要 PATH。"""


class CheckReply(unittest.TestCase):
    def test_a_clean_report_passes(self):
        self.assertEqual(check_reply.check(GOOD, report=True), [])

    def test_the_rejected_report_fails_on_every_rule(self):
        out = "\n".join(check_reply.check(BAD, report=True))
        for needle in ("English words", "backticks", "file names", "shape"):
            self.assertIn(needle, out)

    def test_link_urls_are_not_english_words(self):
        self.assertEqual(check_reply.check("见[任务](https://a.test/x)", report=False), [])

    def test_an_ordinary_reply_only_checks_the_words(self):
        self.assertEqual(check_reply.check("好的，已经改完。", report=False), [])
        self.assertTrue(check_reply.check("好的，done。", report=False))

    def test_allow_lets_a_named_word_through(self):
        self.assertEqual(check_reply.check("用 Inter 字体。", allow=("inter",)), [])

    def test_order_matters(self):
        text = "## 实际的变化\n好处：快。风险：无。\n## 改了什么\n加了一项。"
        self.assertTrue(any("shape" in f for f in check_reply.check(text, report=True)))


if __name__ == "__main__":
    unittest.main()
