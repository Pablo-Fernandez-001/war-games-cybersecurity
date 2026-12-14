import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

from puzzle import FLAG, first_layer, solve, caesar  # noqa: E402


class Puzzle(unittest.TestCase):
    def test_chain_is_solvable_back_to_the_flag(self):
        self.assertEqual(solve(first_layer()), FLAG)

    def test_rot13_is_self_inverse(self):
        for s in ("Hello, World 123", "HEX:4a3b key cicada"):
            self.assertEqual(caesar(caesar(s, 13), 13), s)

    def test_first_layer_does_not_leak_the_flag(self):
        self.assertNotIn("SYNTHETIC{", first_layer())
        self.assertNotIn("the_patient", first_layer())


if __name__ == "__main__":
    unittest.main()
