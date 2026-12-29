import datetime
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import update_readme as u


def repo(name, pushed="2026-12-01T00:00:00Z", **extra):
    base = {"name": name, "html_url": f"https://github.com/kadeep47/{name}", "pushed_at": pushed,
            "private": False, "fork": False, "archived": False}
    return base | extra


class ReplaceBlock(unittest.TestCase):
    def test_only_the_block_changes_and_rerunning_is_stable(self):
        text = "a\n<!-- live:start -->\nold\n<!-- live:end -->\nb"
        once = u.replace_block(text, "live", r"new \1")
        self.assertEqual(once, "a\n<!-- live:start -->\nnew \\1\n<!-- live:end -->\nb")
        self.assertEqual(u.replace_block(once, "live", r"new \1"), once)

    def test_missing_block_fails(self):
        with self.assertRaises(ValueError):
            u.replace_block("nothing here", "live", "x")


class RenderRecent(unittest.TestCase):
    def test_private_fork_archived_and_skipped_repos_never_show(self):
        out = u.render_recent([repo("secret", private=True), repo("forked", fork=True),
                               repo("old", archived=True), repo("kadeep47"),
                               repo("empty", pushed=None), repo("good")])
        self.assertEqual(out, "- [good](https://github.com/kadeep47/good) - 01 Dec 2026")

    def test_newest_first_and_limited(self):
        out = u.render_recent([repo(f"r{i}", f"2026-12-{i:02}T00:00:00Z") for i in range(1, 9)])
        self.assertEqual(len(out.splitlines()), u.RECENT)
        self.assertIn("[r8]", out.splitlines()[0])


class Live(unittest.TestCase):
    def test_status_line(self):
        out = u.render_live([("A", "https://a", True), ("B", "https://b", False)], datetime.date(2026, 12, 24))
        self.assertEqual(out, "**Status on 24 Dec 2026:** 🟢 [A](https://a) · 🟠 [B](https://b) (not responding)")

    def test_retries_once_while_a_service_wakes(self):
        ok = mock.MagicMock()
        ok.__enter__.return_value.status = 200
        with mock.patch("urllib.request.urlopen", side_effect=[TimeoutError(), ok]):
            self.assertTrue(u.is_up("https://a"))
        with mock.patch("urllib.request.urlopen", side_effect=TimeoutError()):
            self.assertFalse(u.is_up("https://a"))


class Readme(unittest.TestCase):
    text = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_has_both_blocks_and_the_portfolio_link(self):
        u.replace_block(self.text, "live", "")
        u.replace_block(self.text, "recent", "")
        self.assertIn("https://kumar-akashdeep.vercel.app", self.text)

    def test_no_third_party_widgets(self):
        self.assertNotRegex(self.text, r"<img|!\[")


if __name__ == "__main__":
    unittest.main()
