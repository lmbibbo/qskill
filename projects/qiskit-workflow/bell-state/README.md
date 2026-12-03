---
case: qiskit-workflow/bell-state
skill: qiskit-workflow
prompt: Build a Bell state with Qiskit and sample 1024 shots.
levels: [3, 2]
framework: qiskit 2.4.2
date: 2026-12-03
status: green
---

# Bell state

## Goal

Build the two-qubit Bell circuit `H(0)`, `CX(0, 1)`, measure both qubits, and
sample it for 1024 shots with the Qiskit 2.x `StatevectorSampler`. The recorded
run must be reproducible and the sampled distribution must agree with the
exact state.

This directory is evidence for the `qiskit-workflow` eval case. It is not a
supported application and carries no maintenance promise.

## Layout

```text
bell-state/
  pyproject.toml
  README.md
  src/bell_state/__init__.py
  src/bell_state/circuits.py     # bell_circuit()
  src/bell_state/runner.py       # run() and the JSON CLI
  tests/test_circuits.py         # exact statevector check
  tests/test_statistics.py       # sampled counts and reproducibility
  notebooks/exploration.ipynb
  results/metadata.json          # generated; not hand-edited
```

## Reproduce

Run these from this project directory.

Install the runtime and the test extra (a local virtualenv is expected; this
repository does not create one for you):

```powershell
uv sync --extra dev
```

Run the tests:

```powershell
.venv\Scripts\python.exe -m pytest -q
```

Regenerate the evidence file:

```powershell
$env:PYTHONPATH = "src"
.venv\Scripts\python.exe -m bell_state.runner --shots 1024 --seed 7 --out results/metadata.json
```

The runner writes `results/metadata.json` with two-space indentation and a
trailing newline, including the counts, shot count, seed, Qiskit version,
Python version and the evidence date.

## Observed result

Seed `7`, 1024 shots, `qiskit 2.4.2` on Python `3.12.10`:

| Bitstring | Counts | Frequency |
|---|---|---|
| `00` | 517 | 0.5049 |
| `11` | 507 | 0.4951 |

Only `00` and `11` occur, as expected for the Bell state. Both frequencies lie
within 1 standard error of 0.5: at 1024 shots `SE = sqrt(0.25 / 1024) =
0.015625`, and the largest observed deviation is `0.0049`, about `0.31 SE`.
The statevector test confirms the exact amplitudes, `1/sqrt(2)` on `|00>` and
`|11>` and zero elsewhere, before the sampled counts are interpreted.

## Notes

- Simulation is ideal; these counts say nothing about hardware noise.
- The seed is fixed on a fresh sampler instance per run, so repeated runs with
  seed `7` reproduce the counts exactly.
- The exploratory notebook draws the circuit and does not write results.
