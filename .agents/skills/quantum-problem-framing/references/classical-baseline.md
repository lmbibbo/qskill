# Classical baseline

A quantum result is only meaningful against a classical result on the same
instance with the same metric.

## Choosing the baseline

- Pick the method a practitioner would use today, not the weakest one.
- Match the instance: same size, same constraints, same input data.
- Record the implementation and the hardware it ran on.
- Include the classical cost of preprocessing and postprocessing.

## Measuring it

Report at least:

| Field | Example |
|---|---|
| Method | backtracking search |
| Instance | 4-queens, one solution required |
| Runtime | median of 100 runs |
| Quality | valid-solution rate |
| Hardware | one CPU core, model and clock |

## Choosing the metric

- **Optimization:** valid-solution rate and time-to-solution. A single objective
  value hides infeasible answers.
- **Chemistry:** energy and its tolerance, at a stated geometry and basis.
- **Search:** success probability at a stated shot count.
- **Dynamics:** observable value and its error at a stated time.

## Comparison rule

State what counts as equal, better or worse before running the quantum side. A
result that is better on one instance is not an advantage; state the size and
the trend. If the crossover is above the resource budget, the verdict is
conditional, not go.

## Pitfalls

- Comparing against an unoptimized or trivial classical method.
- Changing the instance or metric between the two sides.
- Reporting a single run instead of a distribution.
- Ignoring classical preprocessing that makes the quantum input small.
- Claiming asymptotic advantage from a small-instance result.
