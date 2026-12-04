---
name: Quantum Project
description: >
  Use when a quantum task needs orientation: frame the project, choose the next
  lifecycle step, or route the request to the right Qiskit, PennyLane, Cirq or
  correctness specialist. Triggers include project setup, what to do next,
  framework choice and delegating a task.
license: MIT
---

# Quantum Project

Hub skill for a quantum programming project. It places the work on five
abstraction levels and on the project lifecycle, then routes to exactly one
specialist skill, or to a later stage when the request is outside the
implemented stages.

This skill never writes framework API code. It states the goal, the level and
the constraints, then hands off.

## When to use

- A quantum request has no obvious owner: "I want to build a quantum project",
  "where do I start", "which framework should I use".
- A request mixes planning and implementation.
- The user asks what to do next, how to report results, or who should handle a
  task.
- A request is too vague to route: neither a goal nor an SDK is named.

## Five abstraction levels

Work every quantum project along one stack, from the problem down to the
hardware. State the request's primary level and the level above it that supplies
the goal. Start at the highest level the question needs and descend only when
the level below is required.

| Level | Name | Answers | Owner |
|---|---|---|---|
| 5 | Domain application | Which problem, for whom, what end result | `quantum-problem-framing` |
| 4 | Algorithms | Which classical and quantum components solve it | `quantum-algorithms` |
| 3 | Syntax and languages | How the algorithm is written | `qiskit-workflow`, `pennylane-workflow` or `cirq-workflow` by SDK |
| 2 | Circuits | How the program is represented | the framework skill for the named SDK |
| 1 | Physical control | How signals are generated and calibrated | `quantum-hardware-execution` (stage 4) |

Levels 5 and 4 are owned by `quantum-problem-framing` and
`quantum-algorithms`. Level 1 is named and routed to a later stage; do not
invent pulse detail. Validation is cross-cutting: it checks that an artefact at
one level matches the intent expressed one level above.

See [abstraction levels](references/abstraction-levels.md) for the full table
with examples.

## Lifecycle phases

1. **Frame the problem** (level 5): goal, classical baseline, success metric.
   Owner `quantum-problem-framing`.
2. **Choose the algorithm** (level 4): family and numerical criterion. Owner
   `quantum-algorithms`.
3. **Choose a framework** (level 3): Qiskit, PennyLane or Cirq, with the tested
   range. Owner `quantum-project`.
4. **Build the circuit** (levels 3–2): owner the framework skill for the named
   SDK.
5. **Validate** (cross-cutting): owner `quantum-validation`, including
   cross-framework comparison.
6. **Execute on hardware** (level 1): later stage; simulator by default.
7. **Report** results, uncertainty and limitations.

Name the current phase in every answer. See [lifecycle](references/lifecycle.md)
for exit criteria per phase.

## Routing rules

1. The request names Qiskit, PennyLane or Cirq, or asks for circuit code,
   transpilation, primitives or sampling: route to the matching framework
   skill.
2. The request asks whether a circuit, state or sampled result is correct, or
   asks for a cross-framework comparison: route to `quantum-validation`.
3. The request needs both implementation and correctness: answer the planning
   part, route the code to the framework skill named by the SDK, and name
   `quantum-validation` as the follow-up owner.
4. The request targets level 5: route to `quantum-problem-framing` for the
   goal, baseline, metric and resource budget. The request targets level 4:
   route to `quantum-algorithms` for the family and numerical criterion. Do not
   write circuit code here.
5. The request targets level 1: state that hardware execution arrives in stage 4,
   and offer simulation as the offline alternative.
6. The request names neither a goal nor an SDK: ask one question and stop.

## Delegation table

| Request | Owner | Hand-off must carry |
|---|---|---|
| Qiskit circuit code, transpile, primitives, shots | `qiskit-workflow` | goal, width, depth, shots, target constraints |
| PennyLane QNode, device, gradients, autodiff | `pennylane-workflow` | goal, interface, shots or analytic mode, gradient target |
| Cirq Circuit, moments, simulators, sampling | `cirq-workflow` | goal, qubit layout, shots, target gateset |
| Correctness of a state or counts | `quantum-validation` | circuit or counts, expected state, shots, tolerance |
| Cross-framework Bell or GHZ comparison | `quantum-validation` | the three implementations, shots, tolerance |
| Domain framing, go/no-go, baseline, resources | `quantum-problem-framing` | goal, instance, baseline evidence, metric, resource budget |
| Algorithm family and numerical criterion | `quantum-algorithms` | goal, baseline, metric, budget, target simulator or hardware |
| Pulses, calibration, electronics | later stage | backend or pulse goal, simulator fallback |

## Ambiguity policy

Ask exactly one targeted question about the missing dimension: the goal, the SDK
or the level. Do not load a specialist skill in the same turn. Once the answer
arrives, route with the rules above.

## Hand-off contract

Every hand-off states:

- the goal, in one sentence;
- the primary level and the level that supplies the goal;
- the constraints: shots, width or depth, framework, hardware availability;
- the current lifecycle phase;
- the expected output.

The hand-off contains no API syntax. The specialist owns its own examples.

## Pitfalls

- Do not write framework API code or SDK imports from this skill; route instead.
- Do not route a named SDK to a different framework skill.
- Do not skip framing and jump straight to code when the goal is unclear.
- Do not route a vague request "somewhere"; ask one question first.
- Do not teach levels 5–4 here; `quantum-problem-framing` and
  `quantum-algorithms` own them. Level 1 points to a later stage.
- Do not present a simulator result as hardware evidence.

## References

- [Abstraction levels](references/abstraction-levels.md)
- [Lifecycle](references/lifecycle.md)
- [Framework choice](references/framework-choice.md)
- [Project layout](references/project-layout.md)
