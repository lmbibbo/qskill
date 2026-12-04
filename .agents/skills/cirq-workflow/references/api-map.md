# Cirq 1.7 API map

Target: `cirq>=1.7,<1.8`. The examples use `cirq.Simulator` so they run on
`cirq-core` without provider packages.

## Imports

| Need | Import |
|---|---|
| Package | `import cirq` |
| Circuit and moments | `cirq.Circuit`, `cirq.Moment` |
| Qubits | `cirq.LineQubit`, `cirq.GridQubit`, `cirq.NamedQubit` |
| Gates | `cirq.H`, `cirq.X`, `cirq.Y`, `cirq.Z`, `cirq.CNOT`, `cirq.CZ` |
| Rotation gates | `cirq.rx`, `cirq.ry`, `cirq.rz` |
| Simulator and sampler | `cirq.Simulator` (implements `cirq.Sampler`) |
| Measurement | `cirq.measure` |
| Transformations | `cirq.optimize_for_target_gateset`, `cirq.CZTargetGateset` |

## Qubits and circuit

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
    cirq.H(q0),
    cirq.CNOT(q0, q1),
)
print(circuit)
print("moments", len(circuit))
```

`LineQubit.range(n)` creates `n` qubits. `GridQubit(row, col)` is the
two-dimensional form used by Google devices. `Circuit.append` adds operations
and packs disjoint operations into the same moment.

## Moments

A `Moment` is one layer of operations. Inspect and manipulate layers directly
when the schedule matters.

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
    cirq.Moment(cirq.H(q0), cirq.H(q1)),
    cirq.Moment(cirq.CNOT(q0, q1)),
)
assert len(circuit) == 2
for index, moment in enumerate(circuit):
    print(index, moment)
```

Operations in the same moment must act on disjoint qubits.

## Simulate and sample

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(cirq.H(q0), cirq.CNOT(q0, q1))

simulator = cirq.Simulator(seed=7)
state = simulator.simulate(circuit).final_state_vector
print(state)

measured = circuit + cirq.Circuit(cirq.measure(q0, q1, key="m"))
result = simulator.run(measured, repetitions=1024)
print(result.histogram(key="m"))
print(result.measurements["m"].shape)
```

## Result accessors

| Call | Returns |
|---|---|
| `result.final_state_vector` | statevector from `simulate` |
| `result.measurements["m"]` | array of shape `(repetitions, qubits)` |
| `result.histogram(key="m")` | `Counter` of integer bitstrings |
| `result.data` | measurement records for the run |
| `simulator.sample(circuit, repetitions=n)` | NumPy record array |

Measurement keys must match between `cirq.measure` and the accessor.

## Samplers

`cirq.Simulator` is the ideal sampler. Provider samplers implement the same
`cirq.Sampler` interface, so sampling code can stay unchanged when a backend is
introduced.

```python
import cirq

q = cirq.LineQubit.range(1)
circuit = cirq.Circuit(cirq.H(q[0]), cirq.measure(q[0], key="m"))
sampler: cirq.Sampler = cirq.Simulator(seed=7)
result = sampler.run(circuit, repetitions=16)
print(result.histogram(key="m"))
```

## Transformations

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(cirq.X(q0), cirq.X(q0), cirq.H(q0), cirq.CNOT(q0, q1))
transformed = cirq.optimize_for_target_gateset(
    circuit, gateset=cirq.CZTargetGateset()
)
print("before", len(circuit), "after", len(transformed))
```

`optimize_for_target_gateset` rewrites gates into the target set. Compare moment
counts before and after; a target rewrite can change the depth.

## Versions

- `cirq.__version__` is the runtime version and must satisfy 1.7–1.8.
- `cirq.Simulator`, `cirq.Circuit` and `cirq.optimize_for_target_gateset` are
  stable across that range.
- Provider packages such as `cirq-google` are separate installs; see
  [cirq-google.md](cirq-google.md).
