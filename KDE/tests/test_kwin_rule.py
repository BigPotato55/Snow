import contextlib
import io
from types import SimpleNamespace
import unittest

from kwin_rule import ensure_kwin_rule, RULE_ID


class KWinRuleTests(unittest.TestCase):
    def test_other_desktops_are_untouched(self):
        def forbidden(*args, **kwargs):
            self.fail("Unexpected command")
        self.assertFalse(ensure_kwin_rule({"XDG_CURRENT_DESKTOP": "GNOME"}, forbidden))

    def test_existing_rule_is_preserved(self):
        calls = []
        def run(args, **kwargs):
            calls.append(args)
            return SimpleNamespace(stdout=f"other,{RULE_ID}\n")
        self.assertFalse(ensure_kwin_rule({"XDG_CURRENT_DESKTOP": "KDE"}, run, lambda _: True))
        self.assertEqual(len(calls), 1)

    def test_adds_rule_without_dropping_existing_rules(self):
        calls = []
        def run(args, **kwargs):
            calls.append(args)
            return SimpleNamespace(stdout="existing\n" if args[0] == "kreadconfig6" else "")
        self.assertTrue(ensure_kwin_rule({"XDG_CURRENT_DESKTOP": "KDE"}, run, lambda _: True))
        self.assertIn(["kwriteconfig6", "--file", "kwinrulesrc", "--group", "General",
                       "--key", "rules", f"existing,{RULE_ID}"], calls)
        self.assertTrue(any(call[0] == "gdbus" for call in calls))

    def test_missing_tools_do_not_stop_snow(self):
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertFalse(ensure_kwin_rule({"XDG_CURRENT_DESKTOP": "KDE"},
                                             which=lambda _: None))


if __name__ == "__main__":
    unittest.main()
