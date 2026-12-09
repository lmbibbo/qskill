"""Seeded QAOA checks: the valid placements are the most likely states."""

import unittest

from four_queens.model import valid_indices
from four_queens.qaoa import run


class QAOATests(unittest.TestCase):
    def test_valid_states_are_most_likely(self):
        result = run()
        self.assertEqual(set(result["top_indices"]), set(valid_indices()))
        self.assertGreater(result["valid_probability"], 0.5)
        self.assertLess(result["energy"], 1.0)


if __name__ == "__main__":
    unittest.main()
