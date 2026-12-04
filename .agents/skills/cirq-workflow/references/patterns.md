# Circuit patterns

Ready-made Cirq patterns. Each pattern states what to check; the correctness
method itself belongs to `quantum-validation`.

## Bell state

```python
import cirq

q0, q1 = cirq.LineQubit.range(2)
circuit = cirq.Circuit(
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.measure(q0, q1, key="m"),
)

result = cirq.Simulator(seed=7).run(circuit, repetitions=1024)
counts = result.histogram(key="m")
assert set(counts) <= {0, 3}
assert sum(counts.values()) == 1024
print(counts)
```

With the measured qubits in order `(q0, q1)`, `00` maps to `0` and `11` maps to
`3`. Expected: only those two keys, each near 50 %.

## GHZ state

```python
import cirq

q0, q1, q2 = cirq.LineQubit.range(3)
circuit = cirq.Circuit(
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.CNOT(q1, q2),
    cirq.measure(q0, q1, q2, key="m"),
)

result = cirq.Simulator(seed=7).run(circuit, repetitions=1024)
counts = result.histogram(key="m")
assert set(counts) <= {0, 7}
print(counts)
```

Expected: only `000` (`0`) and `111` (`7`). For the exact state, call
`simulate` on the unmeasured circuit and inspect `final_state_vector`.

## Parameterized circuit

```python
import cirq
import sympy

q = cirq.LineQubit(0)
theta = sympy.Symbol("theta")
circuit = cirq.Circuit(cirq.rx(theta)(q))

resolved = cirq.resolve_parameters(circuit, {"theta": 0.4})
state = cirq.Simulator(seed=7).simulate(resolved).final_state_vector
print(state)
```

Use a `sympy.Symbol` for the parameter, then `cirq.resolve_parameters` with a
mapping before simulating or sampling. The resolved circuit is what runs.

## Moment layout

```python
import cirq

q0, q1, q2 = cirq.LineQubit.range(3)
circuit = cirq.Circuit(
    cirq.Moment(cirq.H(q0), cirq.H(q2)),
    cirq.Moment(cirq.CNOT(q0, q1)),
)
assert len(circuit) == 2
print(circuit)
```

`q1` is idle in the first moment because the CNOT needs it in the second. Report
the moment count when comparing schedules.

## Common mistakes

- Sampling a circuit with no measurement gates; add `cirq.measure`.
- Reading a measurement key that differs from the one used in `cirq.measure`.
- Confusing `len(circuit)` (moments) with the gate count.
- Assuming `optimize_for_target_gateset` always reduces depth.
- Forgetting to resolve symbolic parameters before simulation.
