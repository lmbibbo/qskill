# quantum-algorithms Specification

## Purpose

Selects the quantum algorithm family for a problem, states a numerical success
criterion before code is written, and keeps an executable Qiskit reference for
each family, so implementation starts from a justified method rather than from
syntax.

## Requirements

### Requirement: Algorithm family selection

The skill SHALL classify the problem into one supported family — variational
optimization, search and amplitude amplification, phase estimation, or
Hamiltonian simulation — or state that no family fits, and SHALL justify the
choice from the problem's structure and the classical baseline. It SHALL delegate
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

### Requirement: Numerical success criterion before code

The skill SHALL state a measurable success criterion and the check that proves
it — statevector/unitary, sampled probability, or energy within tolerance —
before presenting an implementation.

#### Scenario: Variational ground state
- **WHEN** the user asks for the H2 ground-state energy
- **THEN** the skill states the target energy near -1.137 Ha with a 0.05 Ha
  tolerance and the statevector or expectation-value check that proves it
  (eval `vqe-h2`)

#### Scenario: Search success probability
- **WHEN** the user asks for a three-qubit Grover search
- **THEN** the skill states that the marked item must be measured with
  probability above 0.9 and names the shot count that supports the claim
  (eval `grover-3-qubit`)

#### Scenario: Unitary identity
- **WHEN** the user asks to verify a QFT implementation
- **THEN** the skill states that `QFT` followed by its inverse must equal the
  identity up to a stated tolerance (eval `qft-inverse`)

#### Scenario: Encoding correctness
- **WHEN** the user asks for the Jordan-Wigner encoding of a four-qubit
  Hamiltonian
- **THEN** the skill states the expected Pauli-string Hamiltonian and checks it
  before any simulation (eval `encoding-jw`)

### Requirement: Variational family guidance

The skill SHALL cover ansatz choice, optimizer, parameter-shift or gradient
evaluation, and barren-plateau risk for VQE and QAOA.

#### Scenario: VQE for a small molecule
- **WHEN** the user asks how to set up a VQE for H2
- **THEN** the guidance names the ansatz, the optimizer, the measurement basis
  and the barren-plateau caveat, and points to the executable reference
  (eval `vqe-h2`)

### Requirement: Search family guidance

The skill SHALL cover Grover's oracle, the optimal iteration count and
amplitude amplification for search problems.

#### Scenario: Three-qubit Grover
- **WHEN** the user asks for a Grover circuit over three qubits
- **THEN** the guidance gives the oracle construction, the iteration count and
  the expected marked-item probability (eval `grover-3-qubit`)

### Requirement: Phase estimation and QFT guidance

The skill SHALL cover QPE, the QFT, the inverse QFT and their use in eigenvalue
and period-finding problems.

#### Scenario: QFT inverse check
- **WHEN** the user asks whether a QFT implementation is correct
- **THEN** the guidance composes the QFT with its inverse and checks the
  statevector against the identity (eval `qft-inverse`)

### Requirement: Simulation and encoding guidance

The skill SHALL cover Hamiltonian simulation methods (Trotter, LCU) and the
Jordan-Wigner, Bravyi-Kitaev and Pauli-string encodings.

#### Scenario: Four-qubit encoding
- **WHEN** the user asks for the Jordan-Wigner encoding of a four-qubit
  Hamiltonian
- **THEN** the guidance lists the Pauli strings and the qubit count, and
  verifies the encoded Hamiltonian (eval `encoding-jw`)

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
