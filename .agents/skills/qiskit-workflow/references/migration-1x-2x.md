# Migration from Qiskit 1.x to 2.x

Qiskit 2.0 removed the 1.x execution stack. This table records what disappeared
and what replaces it. Anything in the left column is **removed**, never a
supported call.

## Removed and replaced

| Removed in 2.0 | Replacement |
|---|---|
| `execute(circuit, backend, shots=...)` | `SamplerV2.run([circuit], shots=...)` |
| `BasicAer` and `qiskit.providers.basicaer` | `StatevectorSampler` / `StatevectorEstimator` |
| `qiskit.providers.aer` provider lookup | `qiskit_aer.primitives` |
| `qiskit.IBMQ` | `qiskit_ibm_runtime` services and primitives |
| `Aer.get_backend("qasm_simulator")` | `qiskit_aer.primitives.SamplerV2` |
| `qiskit.execute` import path | the primitives module |

## Shape of the migration

1. Replace the backend-plus-shots call with a primitive instance.
2. Pass circuits as a list: `run([circuit], shots=1024)`.
3. Read the named classical register from `result[0].data`.
4. Replace the old provider import with the package-level primitive import.

## Before and after

```python
# 1.x shape (removed): backend execution helper
# result = execute(circuit, backend, shots=1024).result()
# counts = result.get_counts()

# 2.x shape: V2 sampler
from qiskit.primitives import StatevectorSampler

counts = StatevectorSampler(seed=7).run([circuit], shots=1024).result()[0].data.meas.get_counts()
```

The 2.x shape has no backend argument. A real backend is selected by the runtime
service, not by the simulator provider that 1.x exposed.

## Migration checklist

- [ ] No 1.x execution helper remains.
- [ ] No `BasicAer` import remains.
- [ ] No old Aer provider lookup remains.
- [ ] No legacy IBM Quantum global remains.
- [ ] Circuits are passed as a list to `run`.
- [ ] Results are read from the named register.
- [ ] A fixed seed makes the migration test reproducible.
