# Abstraction levels

Every quantum project is worked along one stack, from the problem down to the
hardware. A request is understood and routed by its **primary level**: the level
where the answer is produced. The level above supplies the goal the answer must
serve.

## The stack

| Level | Name | Question it answers | Examples | Owner |
|---|---|---|---|---|
| 5 | Domain application | Which problem, for whom, and what end result does the user need? | chemistry, optimization, finance, logistics | `quantum-problem-framing` |
| 4 | Algorithms | Which classical and quantum components make up the procedure? | Grover, Shor, VQE, QAOA, phase estimation | `quantum-algorithms` |
| 3 | Syntax and languages | How is the algorithm written? | Qiskit, PennyLane, Cirq (Python) | the framework skill for the SDK: `qiskit-workflow`, `pennylane-workflow` or `cirq-workflow` |
| 2 | Circuits | How is the program represented? | gates, custom gates, parameters, measurements | the framework skill for the named SDK |
| 1 | Physical control | How are signals generated, calibrated and read? | OpenPulse, electronics, calibration | `quantum-hardware-execution` (stage 4) |

## How to use the stack

1. Read the request and name its primary level.
2. Name the level above it that supplies the goal.
3. Route to the owner of the primary level.
4. Work at the highest level that answers the question; descend only when the
   level below is required.

Never claim to implement a level the suite does not cover. Levels 5 and 4 are
owned by `quantum-problem-framing` and `quantum-algorithms`; levels 3 and 2 by
the framework skill for the named SDK (`qiskit-workflow`, `pennylane-workflow`
or `cirq-workflow`); level 1 is named and deferred to stage 4.

## Placing a request

| Request | Primary level | Goal level | Route |
|---|---|---|---|
| "Apply quantum computing to portfolio optimization" | 5 | — | `quantum-problem-framing`, then `quantum-algorithms` |
| "Which algorithm fits this scheduling problem?" | 4 | 5 | `quantum-algorithms`; use the framing record |
| "Write this search in Qiskit" | 3 | 4 | `qiskit-workflow`; name `quantum-algorithms` for the family |
| "Write this VQE in PennyLane" | 3 | 4 | `pennylane-workflow`; name `quantum-algorithms` for the family |
| "Write this circuit in Cirq" | 3 | 4 | `cirq-workflow`; name `quantum-algorithms` for the family |
| "Why does my circuit have this depth after transpiling?" | 2 | 3 | the framework skill for the named SDK |
| "Do Qiskit and Cirq agree on this Bell state?" | cross-cutting | 3 | `quantum-validation` for the comparison |
| "Tune the pulses on this backend" | 1 | 2 | defer to stage 4; offer simulation |

## Cross-cutting validation

Validation does not own a level of the stack. It checks that an artefact at one
level matches the intent expressed one level above: a circuit's statevector
against the algorithm's specification, or sampled counts against the circuit's
expected distribution. The owner is `quantum-validation`.
