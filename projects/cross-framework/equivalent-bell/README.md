---
case: cross-framework/equivalent-bell
skill: cross-framework
prompt: Build the same Bell state in Qiskit, PennyLane and Cirq, sample 4096 shots in each, and show that the distributions agree.
levels: [3, 2]
framework: qiskit 2.4.2, pennylane 0.45.1, cirq 1.7.0
date: 2026-12-06
status: green
---

# Equivalent Bell state across three frameworks

## Goal

Build the two-qubit Bell circuit (`H(0)`, `CX(0, 1)`) in Qiskit, PennyLane and
Cirq, sample 4096 shots from an ideal simulator in each, and show that every
sampled distribution agrees with the ideal `00`/`11` 50/50 split. The metric is
the total variation distance (TVD) from the ideal distribution, with an
acceptance threshold of 0.05.

This directory is evidence for the `cross-framework/equivalent-bell` eval case.
It is not a supported application and carries no maintenance promise.

## Layout

```text
equivalent-bell/
  pyproject.toml
  README.md
  src/equiv_bell/__init__.py
  src/equiv_bell/circuits.py     # Bell circuit in each framework
  src/equiv_bell/runner.py       # sampling, normalization, TVD, JSON CLI
  tests/test_circuits.py         # exact statevector checks
  tests/test_statistics.py       # seeded counts and TVD checks
  notebooks/exploration.ipynb
  results/metadata.json          # generated; not hand-edited
```

## Reproduce

Run these from this project directory with the repository environment (the
pinned versions below match the repository `.venv`):

```powershell
$env:PYTHONPATH = "src"
& "..\..\..\.venv\Scripts\python.exe" -m unittest discover -s tests -v
& "..\..\..\.venv\Scripts\python.exe" -m equiv_bell.runner --out results/metadata.json
```

The tests use the standard library `unittest` runner, so no extra test
dependency is needed beyond the three SDKs.

## Observed result

Seed `7`, 4096 shots, ideal simulators, Python `3.12.10`:

| Framework | `00` | `11` | TVD vs ideal |
|---|---|---|---|
| Qiskit 2.4.2 | 2066 (0.5044) | 2030 (0.4956) | 0.0044 |
| PennyLane 0.45.1 | 2066 (0.5044) | 2030 (0.4956) | 0.0044 |
| Cirq 1.7.0 | 2071 (0.5056) | 2025 (0.4944) | 0.0056 |

Only `00` and `11` occur, as expected for the Bell state. At 4096 shots the
standard error for `p = 0.5` is `SE = sqrt(0.25 / 4096) = 0.0078`; the largest
TVD is `0.0056`, about `0.7 SE`. All three distances are far below the `0.05`
acceptance threshold.

Qiskit and PennyLane produced identical counts; both seed a NumPy-based sampler
with `7`, and with this circuit and draw order the sampled result coincides.
Cirq uses a different generator and therefore differs. Equivalence is asserted
on the distribution, not on identical counts.

## Notes

- Simulation is ideal; these counts say nothing about hardware noise.
- The same seed is applied per framework, but cross-framework equality of counts
  is not expected or asserted.
- The statevector tests confirm the exact amplitudes, `1/sqrt(2)` on `|00>` and
  `|11>` and zero elsewhere, before the sampled counts are interpreted.
- The exploratory notebook is scratch work and does not write results.
