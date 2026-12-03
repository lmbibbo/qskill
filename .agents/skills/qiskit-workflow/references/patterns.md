# Circuit patterns

Ready-made patterns for the Qiskit workflow. Each pattern states what to check;
the correctness method itself belongs to `quantum-validation`.

## Bell state

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure_all()

counts = StatevectorSampler(seed=7).run([circuit], shots=1024).result()[0].data.meas.get_counts()
```

Expected: only `00` and `11`, each near 50 %. Check the statevector before
reading the counts.

## GHZ state

```python
from qiskit import QuantumCircuit

circuit = QuantumCircuit(3)
circuit.h(0)
circuit.cx(0, 1)
circuit.cx(1, 2)
```

Expected statevector: amplitude `1/sqrt(2)` on `000` and `111`, zero elsewhere.

## Measurement

- `measure_all()` adds a classical register named `meas` and measures every
  qubit.
- `measure(qubit, clbit)` maps qubits to an existing register.
- Sampling requires measurement; estimation usually does not.
- A measured circuit cannot be reused as a pure-state reference; rebuild it or
  use `remove_final_measurements(inplace=False)`.

## Parameters

```python
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta = Parameter("theta")
circuit = QuantumCircuit(1)
circuit.ry(theta, 0)
bound = circuit.assign_parameters({theta: 0.5})
```

Bind parameters before transpiling to a fixed target; bind before sampling.
`ParameterVector` is the multi-parameter form.

## Transpile recipes

| Goal | Arguments |
|---|---|
| Line topology | `coupling_map=CouplingMap.from_line(n)` |
| Native gates only | `basis_gates=["rz", "sx", "x", "cx"]` |
| Light optimization | `optimization_level=1` |
| Reproducible mapping | `seed_transpiler=<fixed int>` |
| Backend target | `backend=<backend>` (replaces coupling map and basis gates) |

Report depth, width and `count_ops()` before and after; a deeper circuit after
transpilation is normal when the target topology forces swaps.

## Common mistakes

- Reading `result[0].data.counts` instead of the named register
  (`result[0].data.meas.get_counts()`).
- Forgetting `measure_all()` and then asking for counts.
- Reusing one sampler instance with a different seed and expecting identical
  counts.
- Transpiling to a coupling map without basis gates, then assuming the result is
  native.
