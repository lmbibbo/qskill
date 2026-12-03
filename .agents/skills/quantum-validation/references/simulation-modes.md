# Simulation modes

Choose the mode from the question being asked, and say why. The mode determines
what claims the result can support.

## Comparison

| Mode | Represents | Use when | Cannot show |
|---|---|---|---|
| Statevector | pure state amplitudes | exact check of a small circuit | noise, measurement statistics |
| Unitary | the circuit as an operator | the circuit must implement a known operator | measurement effects |
| Shots | sampled measurement outcomes | distributions, shot noise, protocols | exact amplitudes |
| Density matrix | mixed state | noise, decoherence, error channels | efficient scaling beyond small widths |

## Selection rules

1. **Pure state, small circuit, exact question** → statevector.
2. **Reversible operator, algebraic question** → unitary.
3. **Distribution, protocol success probability, measurement** → shots.
4. **Noise, hardware comparison, mixed state** → density matrix.

A run that is meant to model hardware must use a noise model; an ideal
statevector run is a reference, not a hardware prediction.

## Ideal versus noisy comparison

For an ideal-versus-noisy comparison:

- use the statevector mode for the ideal reference and state its exact
  amplitudes;
- use the density-matrix mode for the noisy side and state the noise model;
- compare summary quantities (fidelity, total variation distance, expectation
  value), not raw counts, unless the shot budget is the point.

Report both the mode and the reason. "I used shots because the claim is about
the measured distribution" is part of the result.

## Measurement

- Measurement collapses a pure state; a statevector taken after measurement is
  not the state the circuit prepared.
- Sampling requires measurement; exact-state checks usually do not.
- Keep an unmeasured copy of the circuit for the state check and a measured copy
  for the distribution check.
