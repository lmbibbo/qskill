# PennyLane 0.45 API map

Target: `pennylane>=0.45,<0.46`. The examples use `default.qubit` so they run
on the core package without plugins.

## Imports

| Need | Import |
|---|---|
| Package and QNode | `import pennylane as qml` |
| Differentiable NumPy | `from pennylane import numpy as np` |
| Devices | `qml.device("default.qubit", wires=n)` |
| Gates | `qml.Hadamard`, `qml.CNOT`, `qml.RX`, `qml.RY`, `qml.RZ` |
| Measurements | `qml.counts`, `qml.probs`, `qml.expval`, `qml.var` |
| Observables | `qml.PauliZ`, `qml.PauliX`, `qml.Hamiltonian` |
| Gradients | `qml.grad`, `qml.jacobian` |

## Build a QNode

A QNode wraps a quantum function and a device. The function applies gates and
returns exactly one or more measurements.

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

## Measurements and result access

| Measurement | Returns | Use |
|---|---|---|
| `qml.counts()` | dict of bitstring → count | sampled bitstrings |
| `qml.probs(wires=...)` | array of probabilities | distribution over basis states |
| `qml.expval(qml.PauliZ(0))` | scalar expectation | energy and observables |
| `qml.var(qml.PauliZ(0))` | scalar variance | spread of an observable |

`qml.counts()` needs the `qml.set_shots` transform; without it the same circuit
returns exact probabilities or expectation values instead.

```python
import pennylane as qml

analytic = qml.device("default.qubit", wires=1)

@qml.qnode(analytic)
def state():
    qml.Hadamard(wires=0)
    return qml.probs(wires=0)

probabilities = state()
print(probabilities)
assert abs(float(probabilities[0]) - 0.5) < 1e-9
```

## Devices

| Device | Purpose |
|---|---|
| `default.qubit` | ideal statevector simulation, analytic or finite-shot |
| `default.mixed` | density-matrix simulation for noise |
| `lightning.qubit` | faster statevector simulation from `pennylane-lightning` |

Pass `wires` and `seed` to `qml.device`. Wrap the QNode in
`@qml.set_shots(shots=N)` for sampling; omit it for analytic execution.

## Gradients

`qml.grad` differentiates a QNode that returns a scalar. The parameter must be a
`pennylane.numpy` array with `requires_grad=True`, or a tensor from the named
interface.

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
print(float(gradient))
assert abs(float(gradient) + float(np.sin(theta))) < 1e-6
```

## Versions

- `pennylane.__version__` is the runtime version and must satisfy 0.45–0.46.
- `default.qubit` and `qml.QNode` are stable across that range; check
  `scripts/check_env.py` before debugging an import error.
- Torch and JAX interfaces require their own packages; they are not installed by
  the `pennylane` extra.
