# framework-pennylane Specification

## Purpose

Owns PennyLane syntax and differentiable-circuit idioms so QNodes, devices,
gradients and finite-shot sampling run on the pinned SDK and hand statistical
acceptance to `quantum-validation`.

## Requirements

### Requirement: PennyLane 0.45–0.46 code path

The skill SHALL answer with executable PennyLane code targeting
`pennylane>=0.45,<0.46`, built from `qml.QNode`, `qml.device`, quantum gates and
a measurement process. It SHALL use `default.qubit` unless the user names
another device.

#### Scenario: Bell state with 1024 shots
- **WHEN** the user asks "build a Bell state in PennyLane and sample 1024 shots"
- **THEN** the answer constructs a QNode with a Hadamard and CNOT, samples it
  with `shots=1024`, prints counts whose values sum to 1024, and the code block
  executes without error (eval `pennylane-bell-state`)

#### Scenario: Analytic versus finite-shot execution
- **WHEN** the user asks whether to use analytic expectation values or shots
- **THEN** the answer explains the trade-off, sets the shot count with the
  device or the `qml.set_shots` transform, and states that a finite-shot result
  needs an uncertainty estimate (eval `pennylane-device-shots`)

### Requirement: Gradients and autodiff integration

The skill SHALL demonstrate a parameterized QNode and a gradient computed with
PennyLane's autodiff interfaces, and SHALL state which interface (NumPy,
PyTorch, JAX or autograd) the example uses.

#### Scenario: VQE gradient is finite and descending
- **WHEN** the user asks for the gradient of a small VQE ansatz in PennyLane
- **THEN** the answer builds a parameterized QNode, computes the gradient with
  `qml.grad` or the named interface, prints a finite value, and shows a step
  that lowers the energy (eval `pennylane-vqe-gradient`)

### Requirement: PennyLane hand-offs

The skill SHALL delegate algorithm-family selection to `quantum-algorithms` and
statistical acceptance to `quantum-validation`, and SHALL NOT restate their
criteria.

#### Scenario: Cross-framework Bell request
- **WHEN** the user asks for the same Bell state in Qiskit, PennyLane and Cirq
- **THEN** the PennyLane answer supplies only the PennyLane implementation and
  hands the equivalence check to `quantum-validation` (eval `equivalent-bell`)
