import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from detect import grade, SCENARIOS  # noqa: E402
from host import build_host  # noqa: E402
from ir import malicious_ids  # noqa: E402


def full_catalog():
    return {s: sorted(malicious_ids(build_host(s))) for s in SCENARIOS}


class Detect(unittest.TestCase):
    def test_complete_catalog_passes(self):
        self.assertTrue(grade(full_catalog())[0])

    def test_missing_one_ioc_fails(self):
        cat = full_catalog()
        cat["ransomware"] = cat["ransomware"][:-1]
        ok, lines = grade(cat)
        self.assertFalse(ok)
        self.assertTrue(any("missed" in line and "ransomware" in line for line in lines))

    def test_false_positive_fails(self):
        cat = full_catalog()
        cat["worm"] = cat["worm"] + ["pid:9999"]  # a benign/non-existent id over-alerted
        self.assertFalse(grade(cat)[0])

    def test_empty_catalog_fails(self):
        self.assertFalse(grade({})[0])


if __name__ == "__main__":
    unittest.main()
