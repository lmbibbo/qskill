# Phase estimation and QFT

Use this reference for quantum phase estimation (QPE), the quantum Fourier
transform (QFT), the inverse QFT, and eigenvalue or period-finding problems.

## Method

1. **State the unitary and the eigenstate.** QPE estimates the phase `phi` in
   `U |psi> = exp(2 * pi * i * phi) |psi>`.
2. **Size the register.** The phase register needs enough bits for the target
   precision; the eigenstate register holds the state being analyzed.
3. **Build the controlled unitaries** with the powers of two required by QPE.
4. **Apply the inverse QFT** to the phase register and measure it.
5. **Verify the QFT itself.** Compose `QFT` with its inverse and check the
   result against the identity: fidelity `1.0` within `1e-6`.

## Executable example

A four-qubit QFT followed by its inverse. The combined operator is the identity,
so the fidelity is `1.0`.

```python
import numpy as np

from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator

n = 4
qft = QuantumCircuit(n)
for j in range(n):
    qft.h(j)
    for k in range(j + 1, n):
        qft.cp(np.pi / 2 ** (k - j), k, j)

combined = qft.compose(qft.inverse())
matrix = Operator(combined).data
fidelity = np.abs(np.trace(matrix)) / 2**n
print(f"fidelity = {fidelity:.6f}")
assert abs(fidelity - 1.0) < 1e-6
```

Expected output:

```text
fidelity = 1.000000
```

## Pitfalls

- Using the QFT when only the inverse QFT is needed, or the reverse.
- Getting the qubit order wrong: the QFT is not symmetric across registers.
- Forgetting that QPE needs the inverse QFT, not the forward QFT.
- Claiming a phase precision that the register width cannot represent.
- Comparing floating-point matrices with exact equality instead of a tolerance.
