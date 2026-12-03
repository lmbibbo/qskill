# Project lifecycle

The lifecycle is ordered. Every answer names the current phase. A phase is not
skipped because a later one looks easier; a request that belongs to a later phase
is placed there and routed.

| # | Phase | Purpose | Exit criteria | Owner |
|---|---|---|---|---|
| 1 | Frame the problem | Turn a wish into a measurable goal at levels 5–4 | goal, classical baseline and success metric written down | `quantum-project` |
| 2 | Choose a framework | Pick the SDK for level 3 | framework named with a reason and a version | `quantum-project` (Qiskit in stage 1) |
| 3 | Build | Implement levels 3–2 | circuit built, transpiled to target constraints, sampled | `qiskit-workflow` |
| 4 | Validate | Prove the artefact matches the level above | statevector or counts checked against an expected state or distribution | `quantum-validation` |
| 5 | Execute on hardware | Run on a real backend | job completed and results retrieved; later stage | `quantum-hardware-execution` (stage 4) |
| 6 | Report | Communicate result, uncertainty and limits | result, uncertainty and limitations stated | `quantum-validation` for the numbers |

## Rules

- A phase's exit criteria are met before the next phase starts.
- Hardware is optional. Simulation is the default until credentials and a
  backend are explicitly available.
- A framing gap stops the project at phase 1. Do not compensate with code.
- Reporting reuses the validation numbers; it does not invent new ones.

## Where a request usually lands

| Request | Phase |
|---|---|
| "What should I do first?" | 1 |
| "Qiskit or Cirq?" | 2 |
| "Build this circuit" | 3 |
| "Are these counts right?" | 4 |
| "Send it to a backend" | 5 |
| "How do I present this?" | 6 |
