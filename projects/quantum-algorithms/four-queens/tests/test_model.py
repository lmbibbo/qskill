"""Exact checks for the 4-queens permutation encoding."""

import unittest

import numpy as np

from four_queens.model import (
    PERMUTATIONS,
    board,
    cost_vector,
    diagonal_operator,
    diagonal_values,
    has_diagonal_conflict,
    valid_indices,
)


class ModelTests(unittest.TestCase):
    def test_two_valid_permutations(self):
        self.assertEqual(valid_indices(), [10, 13])
        self.assertEqual(PERMUTATIONS[10], (1, 3, 0, 2))
        self.assertEqual(PERMUTATIONS[13], (2, 0, 3, 1))

    def test_boards_are_valid(self):
        for index in valid_indices():
            perm = PERMUTATIONS[index]
            grid = board(perm)
            self.assertEqual(int(grid.sum()), 4)
            self.assertTrue(all(int(row.sum()) == 1 for row in grid))
            self.assertTrue(all(int(grid[:, column].sum()) == 1 for column in range(4)))
            self.assertFalse(has_diagonal_conflict(perm))

    def test_diagonal_reconstruction(self):
        values = cost_vector()
        operator = diagonal_operator(values)
        reconstructed = diagonal_values(operator)
        np.testing.assert_allclose(reconstructed, values, atol=1e-12)


if __name__ == "__main__":
    unittest.main()
