# Abstraction levels

Every quantum project is worked along one stack, from the problem down to the
hardware. A request is understood and routed by its **primary level**: the level
where the answer is produced. The level above supplies the goal the answer must
serve.

## The stack

| Level | Name | Question it answers | Examples | Owner |
|---|---|---|---|---|
| 5 | Domain application | Which problem, for whom, and what end result does the user need? | chemistry, optimization, finance, logistics | `quantum-problem-framing` (stage 2); the hub frames it now |
| 4 | Algorithms | Which classical and quantum components make up the procedure? | Grover, Shor, VQE, QAOA, phase estimation | `quantum-algorithms` (stage 2) |
| 3 | Syntax and languages | How is the algorithm written? | Qiskit (Python), Braket, Cirq, PennyLane | `qiskit-workflow`; one skill per SDK from stage 3 |
| 2 | Circuits | How is the program represented? | gates, custom gates, parameters, measurements | `qiskit-workflow` |
| 1 | Physical control | How are signals generated, calibrated and read? | OpenPulse, electronics, calibration | `quantum-hardware-execution` (stage 4) |

## How to use the stack

1. Read the request and name its primary level.
2. Name the level above it that supplies the goal.
3. Route to the owner of the primary level.
4. Work at the highest level that answers the question; descend only when the
   level below is required.

Never claim to implement a level that stage 1 does not cover. Levels 5–4 and 1
are named, routed and deferred; levels 3 and 2 are owned by `qiskit-workflow`.

## Placing a request

| Request | Primary level | Goal level | Route |
|---|---|---|---|
| "Apply quantum computing to portfolio optimization" | 5 | — | frame the problem; algorithms and framing are stage 2 |
| "Which algorithm fits this scheduling problem?" | 4 | 5 | defer to stage 2, keep the problem statement |
| "Write this search in Qiskit" | 3 | 4 | `qiskit-workflow` |
| "Why does my circuit have this depth after transpiling?" | 2 | 3 | `qiskit-workflow` |
| "Tune the pulses on this backend" | 1 | 2 | defer to stage 4; offer simulation |

## Cross-cutting validation

Validation does not own a level of the stack. It checks that an artefact at one
level matches the intent expressed one level above: a circuit's statevector
against the algorithm's specification, or sampled counts against the circuit's
expected distribution. The owner is `quantum-validation`.
