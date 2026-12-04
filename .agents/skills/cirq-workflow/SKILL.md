---
name: Cirq Workflow
description: >
  Use for Cirq or Google Quantum AI: Circuit and Moment construction,
  simulators, optimizers, and bitstring sampling. Covers cirq.Circuit,
  cirq.Simulator, cirq.optimize_for_target_gateset and reproducible seeds.
license: MIT
---

# Cirq Workflow

Owns Cirq 1.7 syntax and the circuit model: level 3 (how the algorithm is
written) and level 2 (how the program is represented). The target is
`cirq>=1.7,<1.8`.

## When to use

- The user asks for Cirq code, a `Circuit`, a `Moment` or a qubit layout.
- The request names `cirq.Circuit`, `cirq.LineQubit`, `cirq.GridQubit`,
  `cirq.Simulator`, `cirq.Sampler`, `optimize_for_target_gateset` or Google
  Quantum AI.
- Existing Cirq code must be sampled, optimized or debugged on a pinned version.
- A circuit must be checked for correctness: build it here, then hand the check
  to `quantum-validation`.

## Workflow

### 1. Build the circuit

Cirq composes operations into `Moment` objects; a `Circuit` is an ordered
sequence of moments. Gates that act on disjoint qubits share a moment.

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.measure(q0, q1, key="m"),
)
print(circuit)
print("moments", len(circuit), "depth", len(circuit))
```

### 2. Simulate and sample

`cirq.Simulator` provides both the final statevector and sampled results. Use
`simulate` for the state, `run` for measurement results, and `sample` for raw
bitstrings.

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(cirq.H(q0), cirq.CNOT(q0, q1))

simulator = cirq.Simulator(seed=7)
state = simulator.simulate(circuit).final_state_vector
print(state)

measured = circuit + cirq.Circuit(cirq.measure(q0, q1, key="m"))
result = simulator.run(measured, repetitions=1024)
counts = result.histogram(key="m")
assert sum(counts.values()) == 1024
print(counts)
```

Set a seed for reproducible sampling. `run` returns a `ResultDict`;
`histogram(key=...)` maps integer bitstrings to counts. `sample` returns a NumPy
record array with one row per shot.

### 3. Optimize or transform the circuit

Report the moment count and depth before and after a transformation. A
gate-set transformation can increase depth because it rewrites gates into the
target set.

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(cirq.X(q0), cirq.X(q0), cirq.H(q0), cirq.CNOT(q0, q1))

transformed = cirq.optimize_for_target_gateset(
    circuit, gateset=cirq.CZTargetGateset()
)
print("before", len(circuit), "after", len(transformed))

measured = transformed + cirq.Circuit(cirq.measure(q0, q1, key="m"))
result = cirq.Simulator(seed=7).run(measured, repetitions=64)
print(result.histogram(key="m"))
```

The transformed circuit still samples; the measurement key is preserved.

### 4. Validate before reporting

Hand correctness to `quantum-validation`: statevector for exact states, samples
for distributions, density matrix for noise. Check the statevector before
reading sampled counts, and report the shot count with any sampled result. See
[testing](../quantum-validation/references/testing.md) and
[statistics](../quantum-validation/references/statistics.md).

## Hand-offs

| Need | Owner |
|---|---|
| Algorithm family and numerical criterion | `quantum-algorithms` |
| Shot statistics, standard error, acceptance | `quantum-validation` |
| Qiskit syntax | `qiskit-workflow` |
| PennyLane syntax | `pennylane-workflow` |
| Cross-framework comparison | `quantum-validation` |

## Pitfalls

- **Measurement is explicit.** `run` needs measurement gates; add
  `cirq.measure(..., key="m")` and read the same key.
- **Moments are not gates.** `len(circuit)` is the moment count; two gates on
  disjoint qubits can share one moment.
- **Qubit order matters.** `histogram` keys are integers whose bit order follows
  the measured qubits; state the convention when comparing frameworks.
- **Seeds are per sampler.** Reusing a sampler with a new seed changes the
  samples; pass a fixed seed for reproducible cases.
- **Optimizers can grow the circuit.** Report depth and moment count rather than
  assuming the transformed circuit is shorter.
- **Version drift.** The skill targets 1.7. Run `scripts/check_env.py` before
  debugging an import error.

## References

- [API map](references/api-map.md)
- [Circuit patterns](references/patterns.md)
- [Cirq on Google hardware](references/cirq-google.md)
