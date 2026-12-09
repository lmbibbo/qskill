# cross-framework-equivalence Specification

## Purpose

Proves that the same circuit produces the same distribution in Qiskit,
PennyLane and Cirq under comparable simulator conditions, so portability is a
measured result rather than a claim. The comparison is owned by
`quantum-validation`; the framework skills supply the implementations.

## Requirements

### Requirement: Equivalent Bell distribution

The skill SHALL build the same Bell circuit in Qiskit, PennyLane and Cirq,
sample each implementation with the same shot count, and compare the resulting
distributions with a stated tolerance.

#### Scenario: Three-framework Bell comparison
- **WHEN** the user asks for equivalent Bell results across Qiskit, PennyLane
  and Cirq
- **THEN** the answer supplies all three implementations, samples 4096 shots
  per framework on an ideal simulator, reports the total variation distance
  from the ideal 50/50 distribution, and requires it to be at most 0.05
  (eval `equivalent-bell`)

### Requirement: Equivalent GHZ distribution

The skill SHALL repeat the cross-framework comparison for a three-qubit GHZ
state and SHALL report the metric, shot count and tolerance instead of claiming
equivalence without evidence.

#### Scenario: Three-framework GHZ comparison
- **WHEN** the user asks whether a three-qubit GHZ state behaves the same in
  the three SDKs
- **THEN** the answer samples 4096 shots per framework, compares each result
  with the ideal GHZ distribution using total variation distance at most 0.05,
  and reports the per-framework values (eval `equivalent-ghz`)

### Requirement: Comparable execution conditions

The comparison SHALL use ideal simulators, the same shot count and a declared
seed policy, and SHALL state that the result is simulator evidence, not hardware
evidence.

#### Scenario: Simulator-only equivalence
- **WHEN** the user asks for cross-framework equivalence without naming a
  backend
- **THEN** the answer uses ideal simulators, declares the seed or sampling
  policy, and explicitly labels the result as simulator evidence
  (eval `equivalent-bell`)
