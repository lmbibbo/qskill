"""Level 4/2: 4-queens as a permutation-indexed Ising diagonal.

Rows and columns are constraints built into the encoding: each 5-bit basis state
indexes one of the 24 permutations of [0, 1, 2, 3], where the permutation lists
the column of the queen in each row. The cost is 0 for a permutation with no
diagonal conflict and 1 otherwise, so the valid placements are the unique ground
states.
"""

from __future__ import annotations

import itertools

import numpy as np
from qiskit.quantum_info import SparsePauliOp

N = 4
NQ = 5
PERMUTATIONS = list(itertools.permutations(range(N)))


def has_diagonal_conflict(perm) -> bool:
    for r1 in range(N):
        for r2 in range(r1 + 1, N):
            if abs(perm[r1] - perm[r2]) == r2 - r1:
                return True
    return False


def valid_indices() -> list[int]:
    return [
        index
        for index, perm in enumerate(PERMUTATIONS)
        if not has_diagonal_conflict(perm)
    ]


def cost_vector() -> np.ndarray:
    values = np.ones(2**NQ)
    for index in valid_indices():
        values[index] = 0.0
    return values


def board(perm) -> np.ndarray:
    grid = np.zeros((N, N), dtype=int)
    for row, column in enumerate(perm):
        grid[row, column] = 1
    return grid


def diagonal_operator(values: np.ndarray) -> SparsePauliOp:
    """Build the diagonal Ising operator with the given eigenvalues."""
    terms = []
    for mask in range(2**NQ):
        coefficient = sum(
            value * (-1.0 if bin(index & mask).count("1") % 2 else 1.0)
            for index, value in enumerate(values)
        ) / 2**NQ
        if abs(coefficient) < 1e-12:
            continue
        label = "".join("Z" if (mask >> i) & 1 else "I" for i in reversed(range(NQ)))
        terms.append((label, coefficient))
    return SparsePauliOp.from_list(terms)


def diagonal_values(operator: SparsePauliOp) -> np.ndarray:
    """Recover the diagonal eigenvalues of a diagonal Ising operator."""
    values = np.zeros(2**NQ)
    for index in range(2**NQ):
        total = 0.0
        for label, coefficient in zip(operator.paulis, operator.coeffs):
            parity = 0
            for i, char in enumerate(reversed(label.to_label())):
                if char == "Z" and (index >> i) & 1:
                    parity ^= 1
            total += coefficient.real * (-1.0 if parity else 1.0)
        values[index] = total
    return values
