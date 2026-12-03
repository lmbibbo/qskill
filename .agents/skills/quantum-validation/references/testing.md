# Testing strategy

Validation tests are deterministic first and statistical second. The order
matters: a statistical test cannot rescue a wrong state.

## Test layers

| Layer | Assertion | Determinism |
|---|---|---|
| State | exact amplitudes or probabilities | exact within floating-point tolerance |
| Unitary | operator equality up to global phase | exact within tolerance |
| Distribution | frequencies inside a shot-derived window | statistical, seeded |
| Reproducibility | two runs with the same seed match | exact |

## Seeds

- Fix the seed on the sampler or simulator before the run.
- Run the experiment twice with the same seed and assert identical counts.
- Run with a different seed and assert the distributions are statistically
  compatible, not identical.
- Record the seed next to the expected result.

## Tolerances

- Exact states: a small absolute tolerance such as `1e-9` for zero amplitudes,
  and a relative tolerance for non-zero ones.
- Distributions: derive the window from the standard error and state the
  multiple used.
- Never widen a tolerance to make a failing test pass; investigate the state
  first.

## Snapshot tests

A snapshot stores the expected statevector, unitary or counts for a fixed seed.
The snapshot is a regression guard, not a correctness proof:

- regenerate it only after the state check passes;
- keep the seed in the snapshot file;
- review a snapshot change as a behaviour change.

## What not to test

- Exact counts across different seeds.
- A hardware job inside an automated test; use a simulator or mock.
- Wall-clock time or queue position.
- Numerical equality of floating-point values without a tolerance.
