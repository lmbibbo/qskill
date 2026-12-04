# Qubit encodings

Use this reference when a fermionic or spin Hamiltonian must be represented on
qubits before simulation or variational optimization.

## Method

1. **Identify the modes.** Label the fermionic modes or spin orbitals and their
   occupation convention.
2. **Choose the mapping.** Jordan-Wigner is direct and simple; Bravyi-Kitaev
   reduces the Pauli weight for some operators; Pauli strings are the native
   Hamiltonian form.
3. **Build the operator.** Apply the mapping term by term and keep the
   coefficients.
4. **Verify before simulating.** Check the Pauli strings and a known matrix
   element against the expected result. The encoding changes the operator, so
   this check is not optional.
5. **State the criterion.** The encoded operator reproduces the expected Pauli
   strings and matrix elements.

## Executable example

The Jordan-Wigner hopping term between modes 0 and 2 becomes the Pauli strings
`IXZX` and `IYZY` with coefficient `0.5`. The matrix element between the
one-particle states is `1.0`.

```python
from qiskit.quantum_info import SparsePauliOp

hopping = SparsePauliOp.from_list(
    [
        ("IXZX", 0.5),
        ("IYZY", 0.5),
    ]
)

labels = [label for label, _ in hopping.to_list()]
matrix = hopping.to_matrix()
element = abs(matrix[1, 4])
print(f"pauli strings = {labels}")
print(f"matrix element = {element:.6f}")
assert labels == ["IXZX", "IYZY"]
assert abs(element - 1.0) < 1e-9
```

Expected output:

```text
pauli strings = ['IXZX', 'IYZY']
matrix element = 1.000000
```

In Qiskit's label order the rightmost character is qubit 0, so `IXZX` means
`X0 Z1 X2 I3`.

## Pitfalls

- Reversing the qubit order in the Pauli labels.
- Dropping the Jordan-Wigner `Z` string between the two modes.
- Mixing fermionic and qubit indices.
- Comparing the Hamiltonian before and after the mapping with different
  coefficients.
- Simulating before the encoded Pauli strings are verified.
