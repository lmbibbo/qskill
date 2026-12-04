# Resource estimation

Estimate the cost before committing to a run. Every number needs its assumption.

## Qubits

```
qubits = data register + ancillas + phase or readout register
```

- Data register: one qubit per encoded mode or variable.
- Ancillas: oracle workspace, LCU selection, or error-correction overhead.
- Phase register: enough bits for the target precision in QPE.

State the encoding and whether the count includes ancillas.

## Depth

```
depth = layers per step * number of steps
```

- Variational: ansatz layers times optimizer iterations.
- Search: oracle plus diffusion, times the iteration count.
- QPE: controlled powers plus the inverse QFT.
- Simulation: Trotter steps times the terms per step, or the LCU circuit depth.

State the order and the step size; both change the depth.

## Shots

From the target precision `epsilon` for a probability near `p`:

```
shots = p * (1 - p) / epsilon**2
```

For a energy estimate, use the estimator's standard error and the target
tolerance. State the confidence and whether the metric needs one shot per
circuit or many.

## Runtime

```
runtime = shots * depth * cost per shot
```

- Simulator: statevector cost grows exponentially with qubit count; use the
  measured cost of a smaller instance and state the extrapolation.
- Hardware: use the published gate and readout times, plus queue and
  compilation overhead.

## Reporting the estimate

Write a table with the resource, the value, the formula or source, and the
assumption. Flag any value that exceeds the simulator or hardware budget and
turn the verdict conditional. A number without an assumption is not an estimate.
