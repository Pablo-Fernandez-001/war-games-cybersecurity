import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from starter import may_read_record


class AuthorizationPolicyTests(unittest.TestCase):
    def test_owner_can_read_own_record(self):
        self.assertTrue(may_read_record("alice", "alice"))

    def test_cross_owner_and_anonymous_reads_are_denied(self):
        self.assertFalse(may_read_record("alice", "bob"))
        self.assertFalse(may_read_record("", "alice"))

    def test_missing_owner_is_denied(self):
        self.assertFalse(may_read_record("alice", ""))
        self.assertFalse(may_read_record("alice", None))


if __name__ == "__main__":
    unittest.main()
