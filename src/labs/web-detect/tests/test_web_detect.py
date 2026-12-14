import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from web_log import grade, LOG  # noqa: E402


class WebDetect(unittest.TestCase):
    def test_specific_rules_catch_all_attacks_without_false_positives(self):
        passed, _ = grade(["union select", "' or '", "../", "<script"])
        self.assertTrue(passed)

    def test_naive_union_rule_false_positives_on_union_station(self):
        passed, lines = grade(["union", "../", "<script"])
        self.assertFalse(passed)
        self.assertTrue(any("union+station" in line.lower() for line in lines))

    def test_naive_script_rule_false_positives_on_script_js(self):
        passed, lines = grade(["union select", "' or '", "../", "script"])
        self.assertFalse(passed)
        self.assertTrue(any("script.js" in line for line in lines))

    def test_missing_traversal_rule_lowers_recall(self):
        # No traversal pattern: the two traversal attack lines are missed.
        passed, lines = grade(["union select", "' or '", "<script"])
        self.assertFalse(passed)
        self.assertTrue(any("MISSED" in line for line in lines))

    def test_log_has_both_classes(self):
        self.assertTrue(any(a for _, a in LOG))
        self.assertTrue(any(not a for _, a in LOG))


if __name__ == "__main__":
    unittest.main()
