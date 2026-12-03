# Qiskit 2.x API map

Target: `qiskit>=2.4,<2.5` and `qiskit-aer>=0.17`.

## Imports

| Need | Import |
|---|---|
| Circuit and transpiler | `from qiskit import QuantumCircuit, transpile` |
| Parameters | `from qiskit.circuit import Parameter, ParameterVector` |
| Coupling map and layout | `from qiskit.transpiler import CouplingMap` |
| Sampler and estimator (ideal) | `from qiskit.primitives import StatevectorSampler, StatevectorEstimator` |
| Primitive base classes | `from qiskit.primitives import SamplerV2, EstimatorV2` |
| Observables | `from qiskit.quantum_info import SparsePauliOp, Statevector, Operator` |
| Aer primitives | `from qiskit_aer.primitives import SamplerV2, EstimatorV2` |

## Build

```python
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

circuit = QuantumCircuit(2, 2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure([0, 1], [0, 1])

theta = Parameter("theta")
ansatz = QuantumCircuit(1)
ansatz.ry(theta, 0)
```

## Transpile

```python
from qiskit import transpile
from qiskit.transpiler import CouplingMap

transpiled = transpile(
    circuit,
    coupling_map=CouplingMap.from_line(3),
    basis_gates=["rz", "sx", "x", "cx"],
    optimization_level=1,
    seed_transpiler=7,
)
```

`depth()` and `width()` report the shape before and after. `count_ops()` reports
the gate counts.

## Primitives

```python
from qiskit.primitives import StatevectorEstimator, StatevectorSampler
from qiskit.quantum_info import SparsePauliOp

sampler = StatevectorSampler(seed=7)
counts = sampler.run([circuit], shots=1024).result()[0].data.meas.get_counts()

estimator = StatevectorEstimator(seed=7)
observable = SparsePauliOp("ZZ")
estimate = estimator.run([(circuit.remove_final_measurements(inplace=False), observable)])
print(estimate.result()[0].data.evs)
```

## Result accessors

| Primitive | Accessor | Value |
|---|---|---|
| `SamplerV2` | `result[0].data.meas.get_counts()` | counts |
| `SamplerV2` | `result[0].data.meas.get_bitstrings()` | raw bitstrings |
| `EstimatorV2` | `result[0].data.evs` | expectation values |
| `EstimatorV2` | `result[0].data.stds` | standard errors |

The register name is the classical register (`meas` for `measure_all()`); use
`result[0].data.<register>.get_counts()` when the circuit defines its own.

## Aer

```python
from qiskit_aer.primitives import EstimatorV2 as AerEstimator

estimator = AerEstimator()
```

Aer adds noise models and density-matrix simulation. Keep executable examples on
`StatevectorSampler` so they run with the core package alone.

## Versions

- `qiskit.__version__` is the runtime version.
- `qiskit.__version__` must satisfy 2.4–2.5; the upper bound stops an unreviewed
  2.5 API change from invalidating snippets.
- `qiskit_aer.__version__` must be at least 0.17.
