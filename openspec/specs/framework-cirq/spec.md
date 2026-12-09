# framework-cirq Specification

## Purpose

Owns Cirq syntax and circuit idioms so circuits, moments, simulators,
optimizers and sampling run on the pinned SDK while algorithm choice and
statistical acceptance stay with the stage skills.

## Requirements

### Requirement: Cirq 1.7 code path

The skill SHALL answer with executable Cirq code targeting `cirq>=1.7,<1.8`,
built from `cirq.Circuit`, `cirq.LineQubit` or `cirq.GridQubit`, and the Cirq
simulator interfaces.

#### Scenario: Bell state with 1024 shots
- **WHEN** the user asks "build a Bell state in Cirq and sample 1024 shots"
- **THEN** the answer constructs a circuit with a Hadamard and CNOT, samples it
  with `cirq.Simulator` or a sampler, prints counts whose values sum to 1024,
  and the code block executes without error (eval `cirq-bell-state`)

#### Scenario: Simulator sampling
- **WHEN** the user asks how to obtain bitstring samples from a Cirq circuit
- **THEN** the answer shows `run` or `sample` with a fixed seed and states the
  difference between the final state and sampled bitstrings
  (eval `cirq-simulator-sampling`)

### Requirement: Moments and circuit optimization

The skill SHALL explain Cirq's moment structure and SHALL demonstrate an
optimizer or gate-set transformation while reporting circuit depth before and
after.

#### Scenario: Optimize a moment-structured circuit
- **WHEN** the user asks to reduce the depth of a Cirq circuit
- **THEN** the answer prints the moments or depth before and after an optimizer
  or gate-set transformation, and the transformed circuit still samples
  (eval `cirq-moments-optimize`)

### Requirement: Cirq hand-offs

The skill SHALL delegate algorithm-family selection to `quantum-algorithms` and
statistical acceptance to `quantum-validation`, and SHALL NOT restate their
criteria.

#### Scenario: Cross-framework Bell request
- **WHEN** the user asks for the same Bell state in Qiskit, PennyLane and Cirq
- **THEN** the Cirq answer supplies only the Cirq implementation and hands the
  equivalence check to `quantum-validation` (eval `equivalent-bell`)
