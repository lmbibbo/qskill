---
name: PennyLane Workflow
description: >
  Use for PennyLane work: differentiable programs, QNodes, devices, finite-shot
  execution, gradients and autodiff with NumPy, PyTorch or JAX. Covers
  qml.QNode, qml.device, parameter-shift and backpropagation.
license: MIT
---

# PennyLane Workflow

Owns PennyLane 0.45–0.46 syntax and the differentiable-program model: level 3
(how the algorithm is written) and level 2 (how the program is represented).
The target is `pennylane>=0.45,<0.46`.

## When to use

- The user asks for PennyLane code, a QNode, a device or a differentiable
  circuit.
- The request names `qml.QNode`, `qml.device`, `qml.grad`, `default.qubit`,
  parameter-shift, backpropagation, NumPy, PyTorch or JAX.
- Existing PennyLane code uses an interface or measurement that must be
  migrated.
- A circuit must be checked for correctness: build it here, then hand the check
  to `quantum-validation`.

## Workflow

### 1. Choose the device and interface

Use `default.qubit` for ideal simulation unless the user names another device.
Name the autodiff interface before writing the QNode: NumPy, PyTorch, JAX or
autograd. The interface changes how parameters are created and how gradients
are obtained.

```python
import pennylane as qml

dev = qml.device("default.qubit", wires=2, seed=7)

@qml.set_shots(shots=1024)
@qml.qnode(dev)
def bell():
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0, 1])
    return qml.counts()

counts = bell()
assert sum(counts.values()) == 1024
print(counts)
```

### 2. Build the QNode

Keep the quantum function separate from the device and from the optimizer. Use
`qml.QNode` on the function, then call the QNode like a normal Python function.
A measurement is required; `qml.counts()` for sampled bitstrings,
`qml.probs()` for probabilities, and `qml.expval()` for expectation values.

### 3. Choose analytic or finite-shot execution

An analytic device returns exact expectation values. The `qml.set_shots`
transform with `shots=N` samples the circuit and adds sampling uncertainty.
State which mode the answer uses and, for finite shots, report the shot count
and an uncertainty estimate.

```python
import pennylane as qml

analytic = qml.device("default.qubit", wires=1)
sampled = qml.device("default.qubit", wires=1, seed=7)

@qml.qnode(analytic)
def exact():
    qml.Hadamard(wires=0)
    return qml.expval(qml.PauliZ(0))

@qml.set_shots(shots=4096)
@qml.qnode(sampled)
def finite():
    qml.Hadamard(wires=0)
    return qml.expval(qml.PauliZ(0))

print("analytic", exact())
print("finite-shot", finite())
```

### 4. Compute gradients

Use the interface named by the user. With NumPy parameters, `qml.grad` and
`qml.jacobian` are the direct route. With PyTorch or JAX, keep the QNode
interface set to that framework and use its native gradient API. State whether
the gradient uses parameter-shift or backpropagation.

```python
import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev)
def energy(theta):
    qml.RY(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

theta = np.array(0.4, requires_grad=True)
gradient = qml.grad(energy)(theta)
print("gradient", float(gradient))
```

### 5. Validate before reporting

Hand the correctness question to `quantum-validation`: statevector for exact
states, shots for distributions, density matrix for noise. For a gradient,
check that it is finite and that a small step in the negative direction lowers
the energy. See [testing](../quantum-validation/references/testing.md) and
[statistics](../quantum-validation/references/statistics.md).

## Hand-offs

| Need | Owner |
|---|---|
| Algorithm family and numerical criterion | `quantum-algorithms` |
| Shot statistics, standard error, acceptance | `quantum-validation` |
| Qiskit syntax | `qiskit-workflow` |
| Cirq syntax | `cirq-workflow` |
| Cross-framework comparison | `quantum-validation` |

## Pitfalls

- **Interface mismatch.** A NumPy array passed to a Torch QNode, or a Torch
  tensor passed to a NumPy QNode, fails at execution time. Set the interface
  explicitly.
- **Missing measurement.** A QNode must return a measurement; a bare gate
  sequence is not a result.
- **Shots change the answer.** Analytic and finite-shot results are not
  interchangeable. Report which one was used.
- **Device state is not the circuit.** A QNode returns measurements, not the
  device object; read the returned value.
- **Gradients need differentiable parameters.** Plain Python floats are not
  differentiable in the NumPy interface; use `pennylane.numpy` or the named
  framework tensor.
- **Version drift.** The skill targets 0.45–0.46. Run `scripts/check_env.py`
  before debugging an import error.

## References

- [API map](references/api-map.md)
- [Circuit patterns](references/patterns.md)
- [Autodiff and gradients](references/autodiff.md)
