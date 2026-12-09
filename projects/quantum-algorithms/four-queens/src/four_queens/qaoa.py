"""Level 3: run QAOA on the 4-queens cost and report the valid-state probability."""

from __future__ import annotations

import numpy as np
from qiskit.circuit.library.n_local import qaoa_ansatz
from qiskit.quantum_info import Statevector
from scipy.optimize import minimize

from .model import cost_vector, diagonal_operator, valid_indices

SEED = 7
REPS = 2
RESTARTS = 5
MAXITER = 120


def run(
    reps: int = REPS,
    seed: int = SEED,
    restarts: int = RESTARTS,
    maxiter: int = MAXITER,
) -> dict:
    values = cost_vector()
    valid = valid_indices()
    operator = diagonal_operator(values)
    ansatz = qaoa_ansatz(cost_operator=operator, reps=reps)
    rng = np.random.default_rng(seed)
    best = None

    for _ in range(restarts):
        x0 = rng.uniform(0, np.pi, 2 * reps)

        def objective(params):
            state = Statevector.from_instruction(ansatz.assign_parameters(params))
            return float(np.dot(values, np.abs(state.data) ** 2))

        result = minimize(objective, x0, method="COBYLA", options={"maxiter": maxiter})
        if best is None or result.fun < best.fun:
            best = result

    state = Statevector.from_instruction(ansatz.assign_parameters(best.x))
    probs = np.abs(state.data) ** 2
    top = [int(index) for index in np.argsort(probs)[::-1][: len(valid)]]

    return {
        "reps": reps,
        "seed": seed,
        "energy": float(best.fun),
        "valid_indices": valid,
        "valid_probability": float(sum(probs[index] for index in valid)),
        "top_indices": top,
    }
