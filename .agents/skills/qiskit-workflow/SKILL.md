---
name: Qiskit Workflow
description: >
  Use when writing, transpiling or sampling Qiskit 2.x circuits. Covers
  QuantumCircuit, transpile, StatevectorSampler, SamplerV2, EstimatorV2 and
  qiskit-aer, plus the 2.0 migration traps that break old execute() and
  BasicAer code.
license: MIT
---

# Qiskit Workflow

Owns Qiskit 2.4–2.5 syntax and the circuit model: level 3 (how the algorithm is
written) and level 2 (how the program is represented). The target is
`qiskit>=2.4,<2.5` with `qiskit-aer>=0.17`.

## When to use

- The user asks for Qiskit code, a circuit, transpilation or sampling.
- The request names `QuantumCircuit`, `transpile`, `StatevectorSampler`,
  `SamplerV2`, `EstimatorV2`, `qiskit-aer` or IBM Quantum.
- Existing code uses a pre-2.0 Qiskit API and must be migrated.
- A circuit must be checked for correctness: build it here, then hand the check
  to `quantum-validation`.

## Workflow

### 1. Build the circuit

Use `QuantumCircuit` with explicit gates and measurement. Keep the circuit in a
function so it can be imported by tests.

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure_all()

result = StatevectorSampler(seed=7).run([circuit], shots=1024).result()[0]
counts = result.data.meas.get_counts()
assert sum(counts.values()) == 1024
print(counts)
```

Parameterised circuits use `Parameter` and `assign_parameters`; the bound
circuit is what runs.

```python
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter

theta = Parameter("theta")
circuit = QuantumCircuit(1)
circuit.ry(theta, 0)
bound = circuit.assign_parameters({theta: 0.5})
print(bound.depth())
```

### 2. Transpile to the target

Pass the target constraints explicitly: coupling map, basis gates, optimization
level and a fixed transpiler seed. Print depth and width before and after.

```python
from qiskit import QuantumCircuit, transpile
from qiskit.transpiler import CouplingMap

circuit = QuantumCircuit(3)
circuit.h(0)
circuit.cx(0, 1)
circuit.cx(1, 2)

print("before", circuit.depth(), circuit.width())
transpiled = transpile(
    circuit,
    coupling_map=CouplingMap.from_line(3),
    basis_gates=["rz", "sx", "x", "cx"],
    optimization_level=1,
    seed_transpiler=7,
)
print("after", transpiled.depth(), transpiled.width())
```

### 3. Execute with primitives

Use the V2 primitives. `StatevectorSampler` implements `SamplerV2` and returns
counts; `StatevectorEstimator` implements `EstimatorV2` and returns expectation
values. Do not use the removed 1.x execution helper.

```python
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorEstimator, StatevectorSampler
from qiskit.quantum_info import SparsePauliOp

measured = QuantumCircuit(1)
measured.h(0)
measured.measure_all()
counts = (
    StatevectorSampler(seed=7)
    .run([measured], shots=1024)
    .result()[0]
    .data.meas.get_counts()
)
print("counts", counts)

pure = QuantumCircuit(1)
pure.h(0)
observable = SparsePauliOp("Z")
estimate = StatevectorEstimator(seed=7).run([(pure, observable)]).result()[0]
print("expectation", estimate.data.evs)
```

### 4. Read the result

| Primitive | Result accessor | Returns |
|---|---|---|
| `SamplerV2` (`StatevectorSampler`) | `result[0].data.meas.get_counts()` | counts per measured bitstring |
| `EstimatorV2` (`StatevectorEstimator`) | `result[0].data.evs` | expectation value per observable |
| `EstimatorV2` | `result[0].data.stds` | standard error per observable |

For Aer, install `qiskit-aer` and use its sampler and estimator classes rather
than a deprecated provider lookup. Keep ideal statevector runs for executable
examples; use Aer only when noise is the point.

### 5. Validate before reporting

Build and sample here, then hand the correctness question to
`quantum-validation`: statevector for exact states, shots for distributions,
density matrix for noise. See
[patterns](references/patterns.md) for ready-made circuits.

## Pitfalls

- **2.0 removed the legacy execution helper.** Use `SamplerV2` or
  `StatevectorSampler`; see [migration](references/migration-1x-2x.md).
- **The old Aer provider import is gone.** Import the `qiskit_aer` package and
  use its primitives instead.
- **`BasicAer` is gone.** The supported ideal simulator is the statevector
  primitive.
- **Measurements change the circuit.** Sampling needs `measure_all()` or an
  explicit `measure`; estimation usually does not.
- **Transpilation without constraints is not portable.** Always pass the target
  coupling map and basis gates when the result must run on hardware.
- **Seeds are per primitive instance.** Reuse the same seed to reproduce counts.
- **Version drift.** The skill targets 2.4–2.5. Run
  `scripts/check_env.py` before debugging an import error.

## References

- [API map](references/api-map.md)
- [Circuit patterns](references/patterns.md)
- [Migration from 1.x](references/migration-1x-2x.md)
