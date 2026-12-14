import json
import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from phishing import (  # noqa: E402
    grade_verdict, grade_controls, public, REQUIRED_CONTROLS,
    _ground_phishing, _ground_indicators,
)


class Safety(unittest.TestCase):
    def test_public_hides_labels_and_indicators(self):
        blob = json.dumps(public())
        self.assertNotIn("_phishing", blob)
        self.assertNotIn("_indicators", blob)


class Verdict(unittest.TestCase):
    def test_correct_verdict_and_indicators_pass(self):
        ok, _ = grade_verdict({"phishing": sorted(_ground_phishing()),
                               "indicators": sorted(_ground_indicators())})
        self.assertTrue(ok)

    def test_calling_legit_email_phishing_fails(self):
        ok, _ = grade_verdict({"phishing": ["e1", "e2", "e3"],
                               "indicators": sorted(_ground_indicators())})
        self.assertFalse(ok)

    def test_missing_an_indicator_fails(self):
        inds = sorted(_ground_indicators())[1:]
        ok, lines = grade_verdict({"phishing": sorted(_ground_phishing()), "indicators": inds})
        self.assertFalse(ok)
        self.assertTrue(any("missed" in line for line in lines))


class Controls(unittest.TestCase):
    def test_full_control_set_passes(self):
        self.assertTrue(grade_controls({"controls": sorted(REQUIRED_CONTROLS)})[0])

    def test_missing_control_fails(self):
        partial = sorted(REQUIRED_CONTROLS)[:-1]
        self.assertFalse(grade_controls({"controls": partial})[0])


if __name__ == "__main__":
    unittest.main()
