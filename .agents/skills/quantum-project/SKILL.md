---
name: Quantum Project
description: >
  Use when a quantum task needs orientation: frame the project, choose the next
  lifecycle step, or route the request to the right Qiskit or correctness
  specialist. Triggers include project setup, what to do next, framework choice
  and delegating a task.
license: MIT
---

# Quantum Project

Hub skill for a quantum programming project. It frames the problem, places the
work on five abstraction levels and on the project lifecycle, then routes to
exactly one specialist skill (or to a later stage, when the request is outside
stage 1).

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
| 5 | Domain application | Which problem, for whom, what end result | `quantum-problem-framing` (stage 2); frame it now |
| 4 | Algorithms | Which classical and quantum components solve it | `quantum-algorithms` (stage 2) |
| 3 | Syntax and languages | How the algorithm is written | `qiskit-workflow` now; one skill per SDK later |
| 2 | Circuits | How the program is represented | `qiskit-workflow` |
| 1 | Physical control | How signals are generated and calibrated | `quantum-hardware-execution` (stage 4) |

Levels 5–4 and 1 are named and routed, not taught, in stage 1. Point to the
later stage instead of inventing algorithm, framing or pulse detail. Validation
is cross-cutting: it checks that an artefact at one level matches the intent
expressed one level above.

See [abstraction levels](references/abstraction-levels.md) for the full table
with examples.

## Lifecycle phases

1. **Frame the problem** (levels 5–4): goal, classical baseline, success metric.
   This skill owns the framing conversation.
2. **Choose a framework** (level 3): Qiskit is the stage 1 target.
3. **Build the circuit** (levels 3–2): owner `qiskit-workflow`.
4. **Validate** (cross-cutting): owner `quantum-validation`.
5. **Execute on hardware** (level 1): later stage; simulator by default.
6. **Report** results, uncertainty and limitations.

Name the current phase in every answer. See [lifecycle](references/lifecycle.md)
for exit criteria per phase.

## Routing rules

1. The request names Qiskit, or asks for circuit code, transpilation, primitives
   or sampling: route to `qiskit-workflow`.
2. The request asks whether a circuit, state or sampled result is correct:
   route to `quantum-validation`.
3. The request needs both implementation and correctness: answer the planning
   part, route the code to `qiskit-workflow`, and name `quantum-validation` as
   the follow-up owner.
4. The request targets levels 5–4: frame the problem, and record that algorithm
   and framing skills arrive in stage 2. Do not fabricate them.
5. The request targets level 1: state that hardware execution arrives in stage 4,
   and offer simulation as the offline alternative.
6. The request names neither a goal nor an SDK: ask one question and stop.

## Delegation table

| Request | Owner | Hand-off must carry |
|---|---|---|
| Circuit code, transpile, primitives, shots | `qiskit-workflow` | goal, width, depth, shots, target constraints |
| Correctness of a state or counts | `quantum-validation` | circuit or counts, expected state, shots, tolerance |
| Domain framing or algorithm choice | later stage | problem, classical baseline, success metric |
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
- Do not skip framing and jump straight to code when the goal is unclear.
- Do not route a vague request "somewhere"; ask one question first.
- Do not teach levels 5–4 or 1 in stage 1. Name them and point to the later
  stage.
- Do not present a simulator result as hardware evidence.

## References

- [Abstraction levels](references/abstraction-levels.md)
- [Lifecycle](references/lifecycle.md)
- [Framework choice](references/framework-choice.md)
- [Project layout](references/project-layout.md)
