# Circuit patterns

Ready-made PennyLane patterns. Each pattern states what to check; the
correctness method itself belongs to `quantum-validation`.

## Bell state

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
assert set(counts) <= {"00", "11"}
assert sum(counts.values()) == 1024
print(counts)
```

Expected: only `00` and `11`, each near 50 %. Check the statevector before
reading the counts when the distribution looks wrong.

## GHZ state

```python
import pennylane as qml

dev = qml.device("default.qubit", wires=3, seed=7)

@qml.set_shots(shots=1024)
@qml.qnode(dev)
def ghz():
    qml.Hadamard(wires=0)
    qml.CNOT(wires=[0, 1])
    qml.CNOT(wires=[1, 2])
    return qml.counts()

counts = ghz()
assert set(counts) <= {"000", "111"}
print(counts)
```

Expected: only `000` and `111`. For the exact state use an analytic device and
`qml.probs(wires=[0, 1, 2])`.

## Parameterized ansatz

```python
import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=2)

@qml.qnode(dev)
def ansatz(params):
    qml.RY(params[0], wires=0)
    qml.RY(params[1], wires=1)
    qml.CNOT(wires=[0, 1])
    qml.RY(params[2], wires=1)
    return qml.expval(qml.PauliZ(0) @ qml.PauliZ(1))

params = np.array([0.3, 0.5, 0.7], requires_grad=True)
value = ansatz(params)
print("value", float(value))
```

The same QNode can be differentiated with `qml.grad` and driven by an optimizer.
State which parameters are variational and which are fixed.

## Gradient descent step

```python
import pennylane as qml
from pennylane import numpy as np

dev = qml.device("default.qubit", wires=1)

@qml.qnode(dev)
def energy(theta):
    qml.RY(theta, wires=0)
    return qml.expval(qml.PauliZ(0))

theta = np.array(0.4, requires_grad=True)
grad = qml.grad(energy)(theta)
step = 0.1
before = float(energy(theta))
after = float(energy(theta - step * grad))
assert after < before
print("before", before, "after", after)
```

A negative-gradient step must lower the energy for a small enough step. If it
does not, check the sign, the step size and whether the parameter is
differentiable.

## Common mistakes

- Calling the quantum function directly instead of the `QNode` object.
- Returning no measurement from the quantum function.
- Passing plain Python floats where the interface needs a differentiable array.
- Expecting counts without the `qml.set_shots` transform.
- Comparing finite-shot counts exactly instead of within a tolerance.
