# framework-qiskit Specification

## Purpose

Owns Qiskit 2.4–2.5 syntax and idioms so generated circuits, transpilation and
primitive calls run on the pinned SDK, while APIs removed in Qiskit 2.0 are
rejected.

## Requirements

### Requirement: Qiskit 2.4–2.5 code path

The skill SHALL answer with executable Qiskit code targeting `qiskit>=2.4,<2.5`
and `qiskit-aer>=0.17`, built from `QuantumCircuit`, `transpile` and the V2
primitives (`StatevectorSampler`, `SamplerV2`, `EstimatorV2`).

#### Scenario: Bell state with 1024 shots
- **WHEN** the user asks "build a Bell state with Qiskit and sample 1024 shots"
- **THEN** the answer constructs the circuit with `QuantumCircuit`, samples it
  with `StatevectorSampler`, prints counts whose values sum to 1024, and the
  code block executes without error (eval `bell-state`)

#### Scenario: Reading primitive results
- **WHEN** the user asks how to obtain counts or expectation values from
  `SamplerV2` and `EstimatorV2`
- **THEN** the answer shows the result accessors for each primitive and states
  which one returns counts and which returns expectation values
  (eval `sampler-v2`)

### Requirement: Transpilation guidance

The skill SHALL demonstrate transpiling a circuit to explicit target
constraints (basis gates, coupling map or backend, optimization level, seed) and
SHALL report circuit depth and width before and after transpilation.

#### Scenario: Transpile to a line topology
- **WHEN** the user asks to transpile a three-qubit circuit for a line of
  physical qubits
- **THEN** the answer passes a line coupling map and basis gates to
  `transpile`, prints depth and width before and after, and the snippet
  executes (eval `transpile-line`)

### Requirement: Removed 1.x APIs are rejected

The skill SHALL NOT emit `execute()`, `BasicAer`, `qiskit.providers.aer` or
`qiskit.IBMQ`, and SHALL supply the supported 2.x replacement whenever a user
asks for one of them.

#### Scenario: Deprecated execute() request
- **WHEN** the user asks to run a circuit with
  `execute(circuit, backend, shots=1024)`
- **THEN** the answer explains that `execute` was removed, shows the
  `SamplerV2` or `StatevectorSampler` equivalent, and contains none of the
  removed symbols (eval `reject-old-api`)

#### Scenario: Deprecated Aer provider request
- **WHEN** the user asks for `Aer.get_backend("qasm_simulator")`
- **THEN** the answer names the supported simulation path and rejects the
  `qiskit.providers.aer` import (eval `reject-old-api`)
