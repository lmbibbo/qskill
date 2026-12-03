---
name: Quantum Validation
description: >
  Use when checking whether a circuit or its sampled results are correct.
  Covers statevector and density-matrix checks, shot statistics, standard
  error, acceptance tolerances and reproducible seeded tests for Bell and GHZ
  experiments.
license: MIT
---

# Quantum Validation

Stage skill for proving that a circuit or its results are correct. It is
SDK-neutral: the method is stated here, and executable API examples live in the
`qiskit-workflow` skill.

Validation is cross-cutting. It checks that an artefact at one abstraction level
matches the intent expressed one level above: a circuit's state against the
protocol's specification, or sampled counts against the circuit's expected
distribution.

## When to use

- The user asks whether a circuit, statevector, unitary or set of counts is
  correct.
- A result must be reported with uncertainty, not just a number.
- A test must be made deterministic and reproducible.
- A simulator run must be compared with a noisy or hardware run.

## Method

1. **State the claim.** Write the expected state, distribution or value before
   looking at the result.
2. **Check the exact object first.** For a small circuit, compare the statevector
   or unitary. Only then interpret sampled counts.
3. **Choose the mode.** Statevector for exact pure states, shots for sampling
   behaviour, density matrix for noise or mixed states.
4. **Derive the tolerance.** Use the standard error for the shot count, not a
   fixed percentage.
5. **Repeat with a fixed seed.** Run twice and assert identical results.
6. **Report.** Give the estimate, the uncertainty and the method.

## Correctness before sampling

A sampled distribution is evidence about a stochastic process. It is not
evidence that the circuit prepares the intended state. Validate in this order:

| Check | Question | Failure it catches |
|---|---|---|
| Statevector | Are the amplitudes the expected ones? | wrong gates, wrong qubit order, missing entanglement |
| Unitary | Does the circuit implement the intended operator? | wrong decomposition, wrong parameter binding |
| Counts | Is the sampled distribution consistent with the state? | measurement errors, wrong register, shot noise |

For Bell and GHZ states, assert the non-zero basis states and their amplitudes
before comparing counts. A GHZ state has amplitude `1/sqrt(2)` on `000` and
`111`, and zero elsewhere.

## Simulation modes

| Mode | Use when | Gives |
|---|---|---|
| Statevector | pure state, small circuit, exact check | amplitudes and probabilities |
| Unitary | the circuit is a reversible operator | the full operator |
| Shots | sampling behaviour, measurement, statistics | counts with shot noise |
| Density matrix | noise, decoherence, mixed states | mixed-state description |

State the reason for the chosen mode. A noisy comparison uses statevector for
the ideal reference and density matrix for the noisy side.

## Tolerances from shots

For an estimated probability `p` and `n` shots, the standard error is:

```text
SE = sqrt(p * (1 - p) / n)
```

For `p = 0.5` and `n = 1024`, `SE = 0.015625`. A deviation of `0.03` is about
1.9 standard errors and is unremarkable; a deviation of `0.06` is about 3.8 and
deserves investigation. State the multiple used, for example "within 3 SE".

Never reuse a 1024-shot window for a 100-shot run. At `n = 100`, the same `p`
gives `SE = 0.05`: the same absolute deviation is far weaker evidence.

## Reproducibility

- Fix the seed on the sampler or simulator before the run.
- Run the seeded experiment twice and assert identical counts.
- Do not assert equality across different seeds; the distributions should agree
  statistically, not bit for bit.
- Record the seed, shot count and SDK version with every reported result.

Executable seeding examples are owned by
[qiskit-workflow](../qiskit-workflow/SKILL.md); this skill states what to assert.

## Reporting uncertainty

Report the observed frequency, the standard error and the acceptance rule. For
example: "observed 0.512 for `00` at 1024 shots; standard error 0.0156; within 1
SE of the expected 0.5". A bare "0.512" is not a validation result.

Also state the limits: simulation is ideal, a hardware run carries device noise,
and a single run is not a distribution.

## Pitfalls

- Comparing counts without accounting for shot noise.
- Using a fixed percentage tolerance instead of the standard error.
- Asserting exact equality across different seeds.
- Taking a statevector of a circuit that already contains measurement.
- Treating a simulator result as hardware evidence.
- Validating a histogram shape without first checking the state.

## References

- [Simulation modes](references/simulation-modes.md)
- [Testing strategy](references/testing.md)
- [Statistics](references/statistics.md)
- [Executable examples](../qiskit-workflow/SKILL.md)
