# circuit-validation Specification

## Purpose

Defines how to prove a circuit or its sampled results are correct: which
simulation mode to check, which assertions are deterministic, and how to report
shot noise and uncertainty.

## Requirements

### Requirement: Correctness before sampling

Validation guidance SHALL check the statevector or unitary of a small circuit
before interpreting sampled counts, and SHALL state the expected amplitudes or
basis states.

#### Scenario: Three-qubit GHZ state
- **WHEN** the user asks whether a three-qubit GHZ circuit is correct
- **THEN** the guidance checks the statevector for amplitude `1/sqrt(2)` on
  `|000>` and `|111>` with zero elsewhere, and only then compares sampled counts
  (eval `ghz-state`)

### Requirement: Tolerance derived from shots

The skill SHALL derive the acceptance window from the shot count using the
standard error `sqrt(p(1-p)/n)` rather than a fixed percentage of the target
probability.

#### Scenario: Bell distribution at 1024 shots
- **WHEN** the user asks whether 1024-shot Bell results are close enough to
  50/50
- **THEN** the answer reports the observed frequency, the standard error for
  `p=0.5` and `n=1024`, and accepts the result only within a stated multiple of
  that error (eval `bell-distribution`)

#### Scenario: Small shot count is called out
- **WHEN** the user validates a 100-shot run against a 50/50 expectation
- **THEN** the answer states that the wider standard error makes the same
  deviation acceptable or not, instead of reusing the 1024-shot window
  (eval `bell-distribution`)

### Requirement: Reproducible validation

Validation guidance SHALL fix a seed, repeat the run twice and assert identical
results, and SHALL state that different seeds are not expected to produce
identical counts.

#### Scenario: Seeded rerun
- **WHEN** the user asks how to make a sampled validation reproducible
- **THEN** the answer runs the seeded experiment twice, shows identical counts,
  and warns against asserting equality across different seeds
  (eval `seed-reproducibility`)

### Requirement: Simulation mode is justified

The skill SHALL select the simulation mode from the question being asked —
statevector for exact pure states, shots for sampling behavior, density matrix
for noise or mixed states — and SHALL state the reason for the choice.

#### Scenario: Ideal versus noisy comparison
- **WHEN** the user asks which simulation mode to use before comparing an ideal
  circuit with a noisy run
- **THEN** the answer recommends statevector for the ideal reference and density
  matrix for the noisy side, stating why each mode fits
  (eval `ghz-state`)
