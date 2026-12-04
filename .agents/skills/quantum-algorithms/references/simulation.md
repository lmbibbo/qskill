# Hamiltonian simulation

Use this reference for time evolution, dynamics and materials problems that need
a simulated Hamiltonian.

## Method

1. **Write the Hamiltonian** as a sum of Pauli terms.
2. **Choose the method.** Trotterization splits the sum into short evolutions;
   LCU combines unitaries with ancillary qubits. State the order and the step
   size.
3. **Bound the error.** For non-commuting terms the error grows with the step
   size; for commuting terms a single step is exact.
4. **State the criterion.** Compare the simulated operator with the exact
   evolution and report the operator fidelity and its tolerance.
5. **Check the small case first.** A two-qubit commuting Hamiltonian gives an
   exact reference for the code path.

## Executable example

One Trotter step for `H = Z0 Z1 + 0.5 Z0 + 0.25 Z1`. The terms commute, so the
step matches the exact evolution and the fidelity is `1.0`.

```python
import numpy as np

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

dt = 0.1
trotter = QuantumCircuit(2)
trotter.rzz(2 * dt, 0, 1)
trotter.rz(2 * 0.5 * dt, 0)
trotter.rz(2 * 0.25 * dt, 1)

energies = []
for basis in range(4):
    b0 = (basis >> 0) & 1
    b1 = (basis >> 1) & 1
    z0 = 1 - 2 * b0
    z1 = 1 - 2 * b1
    energies.append(z0 * z1 + 0.5 * z0 + 0.25 * z1)

exact = np.diag(np.exp(-1j * dt * np.array(energies)))
trotter_matrix = Operator(trotter).data
fidelity = np.abs(np.trace(trotter_matrix.conj().T @ exact)) / 4
print(f"fidelity = {fidelity:.6f}")
assert fidelity > 0.999
```

Expected output:

```text
fidelity = 1.000000
```

## Pitfalls

- Treating one Trotter step as exact for non-commuting terms.
- Reporting the step size without the time interval or the order.
- Comparing only a single initial state instead of the operator.
- Ignoring the cost of the controlled evolutions in LCU.
- Forgetting that a larger step size lowers the fidelity.
