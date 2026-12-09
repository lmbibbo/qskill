---
case: quantum-algorithms/four-queens
skill: quantum-algorithms
prompt: Use QAOA on a 4-queens instance and show that the valid placements are the most likely outcomes. Report the success probability.
levels: [4, 3, 2]
framework: qiskit 2.4.2, scipy 1.18.1, numpy 2.5.5
date: 2026-12-06
status: green
---

# 4-queens with QAOA

## Goal

Encode 4-queens as a diagonal Ising Hamiltonian, run QAOA on it, and check that
the valid placements are the most likely measured states. Rows and columns are
built into the encoding: each 5-bit basis state indexes one of the `4! = 24`
permutations of `[0, 1, 2, 3]`, where the permutation lists the column of the
queen in each row. The cost is `0` for a permutation with no diagonal conflict
and `1` otherwise, so the two valid boards are the unique ground states.

The success criterion is that both valid placements are the top outcomes and
their combined probability is above `0.5` at the stated reps. The stricter
"valid probability ≥ 0.9" target from the algorithm skill is not reached at two
reps; see the notes.

This directory is evidence for the `quantum-algorithms/four-queens` eval case.
It is not a supported application and carries no maintenance promise.

## Layout

```text
four-queens/
  pyproject.toml
  README.md
  src/four_queens/__init__.py
  src/four_queens/model.py      # permutation encoding and Ising diagonal
  src/four_queens/full_qubo.py  # 16-variable QUBO and exact Ising mapping
  src/four_queens/qaoa.py       # seeded QAOA optimization
  src/four_queens/runner.py     # writes results/metadata.json
  tests/test_model.py           # exact encoding checks
  tests/test_full_qubo.py       # full QUBO and Ising equivalence checks
  tests/test_qaoa.py            # seeded QAOA outcome checks
  notebooks/exploration.ipynb
  results/metadata.json         # generated; not hand-edited
```

## Reproduce

Run these from this project directory with the repository environment:

```powershell
$env:PYTHONPATH = "src"
& "..\..\..\.venv\Scripts\python.exe" -m unittest discover -s tests -v
& "..\..\..\.venv\Scripts\python.exe" -m four_queens.runner --out results/metadata.json
```

The tests use the standard library `unittest` runner, so no extra test
dependency is needed beyond Qiskit and SciPy.

## Observed result

Seed `7`, QAOA `p = 2`, five COBYLA restarts, Python `3.12.10`:

| Field | Value |
|---|---|
| Valid placements | `2` |
| Permutations | `(1, 3, 0, 2)` and `(2, 0, 3, 1)` |
| Ising terms | `16` |
| Best energy | `0.4969` |
| Valid-state probability | `0.5031` |
| Top indices | `[10, 13]` (both valid) |

The two valid boards are:

```text
Solution 1 (perm 1,3,0,2)     Solution 2 (perm 2,0,3,1)
. Q . .                       . . Q .
. . . Q                       Q . . .
Q . . .                       . . . Q
. . Q .                       . Q . .
```

The exact checks confirm that the permutation cost and its Ising diagonal agree
to `0` over all 32 basis states, and that only indices `10` and `13` have no
diagonal conflict.

## Notes

- The encoding is exact and cheap: rows and columns are handled by construction,
  so the Hamiltonian only penalizes diagonal conflicts.
- A full 16-variable QUBO (one variable per cell) is implemented in
  `src/four_queens/full_qubo.py` and checked in `tests/test_full_qubo.py`: its
  minimum is `0`, it has the same two ground states, and the QUBO-to-Ising
  mapping agrees over all 65536 states. Its 93-term QAOA is too heavy for an
  interactive demo, which is why the executable hand-off uses the 5-qubit
  permutation encoding.
- `valid_probability = 0.5031` is below the `0.9` target for a single QAOA run at
  two reps. Both valid states are still the most likely outcomes. Raising reps,
  adding shots or using a warm start is the next step if the `0.9` target is
  required.
- Simulation is ideal; these probabilities say nothing about hardware noise.
- The exploratory notebook is scratch work and does not write results.
