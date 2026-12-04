# Spec Delta

## MODIFIED Requirements

### Requirement: Algorithm family selection

The skill SHALL classify the problem into one supported family — variational
optimization, search and amplitude amplification, phase estimation, or
Hamiltonian simulation — or state that no family fits, and SHALL justify the
choice from the problem's structure and classical baseline. It SHALL delegate
framework syntax to the framework skill named by the user; canonical Qiskit
examples in `references/` are allowed but SHALL NOT be repeated as guidance.

#### Scenario: Optimization request
- **WHEN** the user asks which algorithm to use for an n-queens optimization
  project
- **THEN** the skill selects a variational/QAOA family or states that a
  constraint-preserving encoding is required, names the classical baseline to
  beat, and delegates circuit syntax to `qiskit-workflow` (eval
  `algorithm-task`)

#### Scenario: Unstructured search request
- **WHEN** the user asks how to find one marked item in an unsorted list
- **THEN** the skill selects Grover/amplitude amplification, states the
  `O(sqrt(N))` iteration count and the oracle assumption (eval
  `grover-3-qubit`)

#### Scenario: PennyLane translation request
- **WHEN** the user asks how to implement the H2 VQE example in PennyLane
- **THEN** the skill keeps the numerical criterion, points to
  `pennylane-workflow` for QNode and gradient syntax, and writes no PennyLane
  API code itself (eval `pennylane-vqe-gradient`)

#### Scenario: Cirq translation request
- **WHEN** the user asks how to implement the Grover example in Cirq
- **THEN** the skill keeps the algorithm and success probability, points to
  `cirq-workflow` for circuit syntax, and writes no Cirq API code itself
  (eval `cirq-bell-state`)

### Requirement: Executable references and ownership

Every algorithm reference SHALL contain at least one executable Qiskit snippet
as a canonical reference implementation. The skill SHALL keep its `SKILL.md`
SDK-neutral, point translation requests to `pennylane-workflow` and
`cirq-workflow`, and delegate statistical acceptance to `quantum-validation`
instead of duplicating their guidance.

#### Scenario: Reference regression
- **WHEN** a contributor runs `scripts/run_snippets.py` on the skill
- **THEN** every Python block in the `SKILL.md` executes, every linked reference
  exists, and the reference snippets used by `vqe-h2`, `grover-3-qubit`,
  `qft-inverse` and `encoding-jw` pass their cases

#### Scenario: Stage reference example
- **WHEN** a stage-skill reference contains a canonical Qiskit snippet
- **THEN** the `SKILL.md` remains SDK-neutral, names `qiskit-workflow` for
  syntax guidance, and the reference is treated as an executable example
  (eval `vqe-h2`)

#### Scenario: Translation note
- **WHEN** a contributor adds a PennyLane or Cirq translation note to an
  algorithm reference
- **THEN** the note links to the owning framework skill and does not reproduce
  its API guidance (eval `equivalent-bell`)
