# Autodiff and gradients

PennyLane has one QNode and several autodiff interfaces. Choose the interface
first, then the differentiation method. The interface decides how parameters are
created; the method decides how the derivative is computed.

## Interface matrix

| Interface | Parameter type | Gradient API | Installed by the `pennylane` extra |
|---|---|---|---|
| `autograd` | `pennylane.numpy` array | `qml.grad`, `qml.jacobian` | yes |
| `numpy` | plain `numpy.ndarray` | `qml.grad` (no backprop through classical code) | yes |
| `torch` | `torch.tensor` | `loss.backward()`, `torch.autograd.grad` | no |
| `jax` | `jax.numpy` array | `jax.grad`, `jax.jit` | no |

Set the interface on the QNode with `interface="autograd"`, `"torch"` or
`"jax"`. A mismatch between the parameter type and the interface fails at
execution time.

## Differentiation methods

| Method | Works with | Notes |
|---|---|---|
| `parameter-shift` | any device and interface | two circuit evaluations per parameter, exact for gate parameters |
| `backprop` | simulators that support it, such as `default.qubit` | one pass, uses the interface's autodiff |
| `finite-diff` | any device | approximate; use only when nothing else applies |
| `adjoint` | statevector simulators | efficient for many parameters |

`diff_method="best"` lets PennyLane choose; state the resolved method when the
distinction matters.

## NumPy and autograd

```python
import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev, interface="autograd", diff_method="parameter-shift")
def energy(theta):
    qml.RY(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

theta = np.array(0.4, requires_grad=True)
gradient = qml.grad(energy)(theta)
print("gradient", float(gradient))
assert abs(float(gradient) + float(np.sin(theta))) < 1e-6
```

`qml.grad` returns the derivative of a scalar QNode. `qml.jacobian` returns the
Jacobian when the QNode returns a vector of measurements.

## PyTorch

```python
# qskill: skip
import pennylane as qml
import torch

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev, interface="torch", diff_method="backprop")
def energy(theta):
    qml.RY(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

theta = torch.tensor(0.4, requires_grad=True)
loss = energy(theta)
loss.backward()
print(theta.grad)
```

Keep the QNode's interface set to `"torch"` and pass `torch` tensors. Do not mix
a Torch QNode with a `pennylane.numpy` parameter.

## JAX

```python
# qskill: skip
import pennylane as qml
import jax
import jax.numpy as jnp

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev, interface="jax", diff_method="backprop")
def energy(theta):
    qml.RY(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

gradient = jax.grad(energy)(jnp.array(0.4))
print(gradient)
```

JAX parameters must be JAX arrays, and the QNode can be wrapped in `jax.jit`
when the circuit is static.

## Finite shots and gradients

Gradients on a finite-shot device are themselves sampled. Report the shot count
and the resulting uncertainty; do not compare two sampled gradients as if they
were exact. Prefer an analytic device for the derivative check and a finite-shot
device for the distribution check.

## Common mistakes

- Creating a parameter with the wrong framework for the QNode interface.
- Calling `.backward()` on a QNode that returns a `pennylane.numpy` scalar.
- Using `finite-diff` when `parameter-shift` is available.
- Differentiating a QNode that returns counts; return an expectation value.
- Forgetting that a Torch or JAX example needs its package installed.
