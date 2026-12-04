# Cirq on Google hardware

Use this path only when the user explicitly targets Google Quantum AI hardware.
Ideal simulation belongs in `cirq.Simulator`; hardware adds calibration,
routing, queueing and credential requirements.

## When it applies

- The request names `cirq_google`, `Engine`, `ProcessorSampler`, a Google
  processor or a Google device.
- A simulated circuit has already been validated and the user wants to run it on
  hardware.
- The question is about device topology, native gates or job management.

Do not introduce hardware for a request that only asks for a circuit or a
simulation. The framework skill stays on `cirq.Simulator` unless the user names a
processor.

## Offline: native gate and topology

A Google device uses grid qubits and the `SYC` two-qubit gate. Building the
circuit offline needs no credentials.

```python
import cirq
import cirq_google

q0, q1 = cirq.GridQubit.rect(1, 2)
circuit = cirq.Circuit(cirq_google.SYC(q0, q1))
print(circuit)
```

Validate the circuit on a simulator first, then translate it to the target
gate set with `cirq.optimize_for_target_gateset` before submitting a job.

## Credentials: Engine job

The block below needs a Google Cloud project and application credentials. It is
marked `# qskill: skip` so the automated snippet run never touches the network.

```python
# qskill: skip
import cirq
import cirq_google

q0, q1 = cirq.GridQubit.rect(1, 2)
circuit = cirq.Circuit(
    cirq_google.SYC(q0, q1),
    cirq.measure(q0, q1, key="m"),
)

engine = cirq_google.Engine(project_id="my-project")
sampler = engine.get_sampler(processor_id="my-processor")
result = sampler.run(circuit, repetitions=1000)
print(result.histogram(key="m"))
```

Never hard-code a project id or credential in a reusable example. Read them from
the environment and state which variable is required.

## Pitfalls

- Submitting before simulating; always validate the ideal circuit first.
- Assuming arbitrary qubit pairs are connected; check the device topology.
- Mixing a generic gate set with a processor's native gates.
- Running a hardware example in CI or a snippet check; mark it `# qskill: skip`.
- Treating a queued job as an instant result; hardware is asynchronous.
