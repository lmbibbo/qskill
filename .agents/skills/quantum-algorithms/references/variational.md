# Variational optimization

Use this reference for VQE, QAOA and any variational loop that minimizes the
expectation value of a Hamiltonian with a parameterized ansatz.

## Method

1. **Choose the ansatz.** Match its expressiveness to the hardware: a
   hardware-efficient ansatz for NISQ, a chemically inspired ansatz when the
   problem structure is known.
2. **Choose the optimizer.** State whether it uses gradients (parameter-shift or
   finite difference) or a derivative-free search, and how many evaluations the
   budget allows.
3. **Fix the measurement basis.** Each Hamiltonian term needs the basis that
   diagonalizes it; group commuting terms.
4. **State the criterion.** Report the target energy and tolerance before the
   run. For H2 near equilibrium the reference is about `-1.137` Ha; the example
   below uses a `0.05` Ha window.
5. **Check barren plateaus.** Deep hardware-efficient ansätze on many qubits can
   have exponentially small gradients; start small and report the gradient
   magnitude.

## Executable example

A one-parameter ansatz for H2 with a deterministic grid search. It avoids an
optimizer dependency, so it proves the pipeline rather than claiming a
production chemistry result.

```python
import numpy as np

from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.quantum_info import SparsePauliOp, Statevector

electronic = SparsePauliOp.from_list(
    [
        ("II", -1.052373245772859),
        ("IZ", 0.39793742484318045),
        ("ZI", -0.39793742484318045),
        ("ZZ", -0.01128010425623538),
        ("XX", 0.18093119978423156),
    ]
)
nuclear_repulsion = 0.719968

theta = Parameter("theta")
ansatz = QuantumCircuit(2)
ansatz.x(1)
ansatz.ry(theta, 0)
ansatz.cx(0, 1)


def energy_at(value):
    bound = ansatz.assign_parameters({theta: value})
    state = Statevector.from_instruction(bound)
    return float(np.real(state.expectation_value(electronic))) + nuclear_repulsion


grid = np.linspace(-np.pi, np.pi, 401)
best = min(grid, key=energy_at)
energy = energy_at(best)
print(f"energy = {energy:.6f}")
assert abs(energy - -1.137) < 0.05
```

Expected output:

```text
energy = -1.137302
```

`-1.137302` is within `0.05` Ha of the `-1.137` Ha reference. The grid is
deterministic, so the snippet is reproducible without a random seed.

## Pitfalls

- Reporting the electronic energy without the nuclear repulsion term.
- Comparing against a different geometry or basis than the reference.
- Using a deep ansatz on a simulator and calling the result hardware evidence.
- Omitting the optimizer, the shot count and the convergence tolerance.
- Ignoring the barren-plateau scaling when the qubit count grows.
