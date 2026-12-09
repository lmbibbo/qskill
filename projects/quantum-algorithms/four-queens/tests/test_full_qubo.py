"""Exact checks for the full 16-variable QUBO and its Ising mapping."""

import itertools
import unittest

from four_queens.full_qubo import (
    INDEX,
    VARIABLES,
    ground_states,
    ising_energy,
    ising_terms,
    qubo_coefficients,
    qubo_energy,
)


class FullQuboTest(unittest.TestCase):
    def test_two_ground_states_match_valid_boards(self):
        grounds = ground_states()
        self.assertEqual(len(grounds), 2)

        boards = []
        for bits in grounds:
            boards.append(
                tuple(
                    tuple(bits[INDEX[(row, column)]] for column in range(4))
                    for row in range(4)
                )
            )
        self.assertEqual(
            set(boards),
            {
                ((0, 1, 0, 0), (0, 0, 0, 1), (1, 0, 0, 0), (0, 0, 1, 0)),
                ((0, 0, 1, 0), (1, 0, 0, 0), (0, 0, 0, 1), (0, 1, 0, 0)),
            },
        )

    def test_ising_matches_qubo_on_every_state(self):
        constant, linear, quadratic = qubo_coefficients()
        c0, h, couplings = ising_terms(constant, linear, quadratic)
        mismatch = max(
            abs(
                qubo_energy(bits, constant, linear, quadratic)
                - ising_energy(bits, c0, h, couplings)
            )
            for bits in itertools.product([0, 1], repeat=VARIABLES)
        )
        self.assertLess(mismatch, 1e-9)


if __name__ == "__main__":
    unittest.main()
