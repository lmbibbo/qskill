# Search and amplitude amplification

Use this reference for unstructured search, marked-item problems and amplitude
amplification.

## Method

1. **Define the oracle.** State how the marked state is recognized and that the
   oracle costs one query.
2. **Count the candidates.** For `N` candidates the optimal iteration count is
   about `(pi / 4) * sqrt(N)`; round down when the count is not an integer.
3. **Build the diffusion operator.** Reflect about the uniform superposition.
4. **State the criterion.** The marked item must be measured with probability
   above `0.9` at the stated shot count.
5. **Check the exact state first.** Read the statevector probability, then use
   shots to show the sampling behavior.

## Executable example

A three-qubit Grover search for the marked state `101`. The exact statevector
probability is computed; the expected value is `0.945312`, above the `0.9`
threshold.

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

marked = "101"
n = 3
iterations = 2


def oracle(circuit):
    circuit.x(1)
    circuit.h(2)
    circuit.ccx(0, 1, 2)
    circuit.h(2)
    circuit.x(1)


def diffusion(circuit):
    for qubit in range(n):
        circuit.h(qubit)
        circuit.x(qubit)
    circuit.h(n - 1)
    circuit.ccx(0, 1, n - 1)
    circuit.h(n - 1)
    for qubit in range(n):
        circuit.x(qubit)
        circuit.h(qubit)


grover = QuantumCircuit(n)
for qubit in range(n):
    grover.h(qubit)
for _ in range(iterations):
    oracle(grover)
    diffusion(grover)

state = Statevector.from_instruction(grover)
probability = state.probabilities_dict().get(marked, 0.0)
print(f"probability = {probability:.6f}")
assert probability > 0.9
```

Expected output:

```text
probability = 0.945312
```

## Pitfalls

- Using too many iterations; the success probability falls after the optimum.
- Forgetting the phase kickback convention in the oracle.
- Claiming `O(sqrt(N))` speedup without stating the oracle and its cost.
- Reporting sampled counts for a small circuit when the exact probability is
  available.
- Measuring before the amplification step.
