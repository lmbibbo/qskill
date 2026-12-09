"""Full 16-variable QUBO for 4-queens, with its exact Ising mapping.

One binary variable per board cell, ``x[r, c]``. Penalties enforce one queen per
row, one per column, and at most one per diagonal. A valid board has energy 0;
every invalid board has energy >= 1. This is the reference encoding behind the
claim in the README; the executable QAOA hand-off uses the smaller permutation
encoding in ``model.py`` because its 93-term Hamiltonian is too heavy for an
interactive demo.
"""

from __future__ import annotations

import itertools

N = 4
ROW_COLUMN_PENALTY = 4.0
DIAGONAL_PENALTY = 1.0
CELLS = [(row, column) for row in range(N) for column in range(N)]
INDEX = {cell: position for position, cell in enumerate(CELLS)}
VARIABLES = len(CELLS)


def qubo_coefficients() -> tuple[float, dict[int, float], dict[tuple[int, int], float]]:
    constant = 0.0
    linear = {index: 0.0 for index in range(VARIABLES)}
    quadratic: dict[tuple[int, int], float] = {}

    def add_pair(i: int, j: int, value: float) -> None:
        key = (min(i, j), max(i, j))
        quadratic[key] = quadratic.get(key, 0.0) + value

    for row in range(N):
        constant += ROW_COLUMN_PENALTY
        for column in range(N):
            linear[INDEX[(row, column)]] -= ROW_COLUMN_PENALTY
        for c1, c2 in itertools.combinations(range(N), 2):
            add_pair(INDEX[(row, c1)], INDEX[(row, c2)], 2 * ROW_COLUMN_PENALTY)

    for column in range(N):
        constant += ROW_COLUMN_PENALTY
        for row in range(N):
            linear[INDEX[(row, column)]] -= ROW_COLUMN_PENALTY
        for r1, r2 in itertools.combinations(range(N), 2):
            add_pair(INDEX[(r1, column)], INDEX[(r2, column)], 2 * ROW_COLUMN_PENALTY)

    for offset in range(-(N - 1), N):
        cells = [(row, row - offset) for row in range(N) if 0 <= row - offset < N]
        for a, b in itertools.combinations(cells, 2):
            add_pair(INDEX[a], INDEX[b], DIAGONAL_PENALTY)

    for total in range(2 * N - 1):
        cells = [(row, total - row) for row in range(N) if 0 <= total - row < N]
        for a, b in itertools.combinations(cells, 2):
            add_pair(INDEX[a], INDEX[b], DIAGONAL_PENALTY)

    return constant, linear, quadratic


def qubo_energy(bits, constant, linear, quadratic) -> float:
    energy = constant
    for index, bit in enumerate(bits):
        if bit:
            energy += linear[index]
    for (i, j), coefficient in quadratic.items():
        if bits[i] and bits[j]:
            energy += coefficient
    return energy


def ising_terms(constant, linear, quadratic):
    """Map ``E = c + sum h_i s_i + sum J_ij s_i s_j`` to Pauli Z with s = 1 - 2x."""
    c0 = constant + sum(linear.values()) / 2 + sum(quadratic.values()) / 4
    h = {index: -linear[index] / 2 for index in range(VARIABLES)}
    for (i, j), coefficient in quadratic.items():
        h[i] -= coefficient / 4
        h[j] -= coefficient / 4
    couplings = {key: coefficient / 4 for key, coefficient in quadratic.items()}
    return c0, h, couplings


def ising_energy(bits, c0, h, couplings) -> float:
    z = [1 - 2 * bit for bit in bits]
    energy = c0 + sum(h[index] * z[index] for index in range(VARIABLES))
    for (i, j), coefficient in couplings.items():
        energy += coefficient * z[i] * z[j]
    return energy


def ground_states() -> list[tuple[int, ...]]:
    constant, linear, quadratic = qubo_coefficients()
    all_states = list(itertools.product([0, 1], repeat=VARIABLES))
    energies = [qubo_energy(bits, constant, linear, quadratic) for bits in all_states]
    minimum = min(energies)
    return [
        bits
        for bits, energy in zip(all_states, energies)
        if abs(energy - minimum) < 1e-9
    ]
