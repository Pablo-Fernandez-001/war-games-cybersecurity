import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from triage import grade, FAMILY, CAPABILITIES  # noqa: E402


class Triage(unittest.TestCase):
    def test_correct_triage_passes(self):
        self.assertTrue(grade({"family": FAMILY, "capabilities": sorted(CAPABILITIES)})[0])

    def test_family_case_insensitive(self):
        self.assertTrue(grade({"family": "Ransomware", "capabilities": sorted(CAPABILITIES)})[0])

    def test_wrong_family_fails(self):
        self.assertFalse(grade({"family": "trojan", "capabilities": sorted(CAPABILITIES)})[0])

    def test_overclaiming_propagation_fails(self):
        ok, lines = grade({"family": FAMILY,
                           "capabilities": sorted(CAPABILITIES | {"self_propagation"})})
        self.assertFalse(ok)
        self.assertTrue(any("over-claimed" in line and "self_propagation" in line for line in lines))

    def test_missing_capability_fails(self):
        ok, lines = grade({"family": FAMILY, "capabilities": sorted(CAPABILITIES - {"ransom_note"})})
        self.assertFalse(ok)
        self.assertTrue(any("missed" in line for line in lines))


if __name__ == "__main__":
    unittest.main()
