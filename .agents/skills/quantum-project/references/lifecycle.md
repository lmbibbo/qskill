# Project lifecycle

The lifecycle is ordered. Every answer names the current phase. A phase is not
skipped because a later one looks easier; a request that belongs to a later phase
is placed there and routed.

| # | Phase | Purpose | Exit criteria | Owner |
|---|---|---|---|---|
| 1 | Frame the problem | Turn a wish into a measurable goal at level 5 | goal, classical baseline, success metric and resource budget written down | `quantum-problem-framing` |
| 2 | Choose the algorithm | Pick the family and criterion for level 4 | family, numerical success criterion and check stated | `quantum-algorithms` |
| 3 | Choose a framework | Pick the SDK for level 3 | framework named with a reason and a tested version range | `quantum-project` (Qiskit, PennyLane or Cirq) |
| 4 | Build | Implement levels 3–2 | circuit built, transpiled to target constraints, sampled | the framework skill for the named SDK |
| 5 | Validate | Prove the artefact matches the level above | statevector or counts checked against an expected state or distribution | `quantum-validation` |
| 6 | Execute on hardware | Run on a real backend | job completed and results retrieved; later stage | `quantum-hardware-execution` (stage 4) |
| 7 | Report | Communicate result, uncertainty and limits | result, uncertainty and limitations stated | `quantum-validation` for the numbers |

## Rules

- A phase's exit criteria are met before the next phase starts.
- Framework choice names one of the tested ranges: Qiskit 2.4–2.5, PennyLane
  0.45 or Cirq 1.7.
- Hardware is optional. Simulation is the default until credentials and a
  backend are explicitly available.
- A framing gap stops the project at phase 1. Do not compensate with code.
- An algorithm gap stops the project at phase 2. Do not compensate with syntax.
- Reporting reuses the validation numbers; it does not invent new ones.

## Where a request usually lands

| Request | Phase |
|---|---|
| "What should I do first?" | 1 |
| "Is this problem a good quantum fit?" | 1 |
| "Which algorithm should I use?" | 2 |
| "Qiskit or Cirq?" | 3 |
| "PennyLane or Qiskit for this VQE?" | 3 |
| "Build this circuit" | 4 |
| "Do the frameworks agree?" | 5 |
| "Are these counts right?" | 5 |
| "Send it to a backend" | 6 |
| "How do I present this?" | 7 |
