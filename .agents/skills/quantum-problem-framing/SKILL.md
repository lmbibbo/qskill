---
name: Quantum Problem Framing
description: >
  Use when deciding whether a problem is worth a quantum attempt: go/no-go
  readiness, classical baseline and target metric, and a resource budget
  covering width, depth, shots and runtime.
license: MIT
---

# Quantum Problem Framing

Stage skill for level 5: deciding whether a problem is worth a quantum attempt
and fixing the goal before any implementation. The output is a framing record
with a verdict, a classical baseline, a success metric and a resource budget.
It does not choose the algorithm and does not write API code.

## When to use

- The user asks whether a problem is a good fit for a quantum attempt.
- A project starts without a measurable target.
- A claim of quantum advantage needs a classical comparison.
- A resource estimate is needed before committing to a simulator or hardware.
- A request mixes an ambitious goal with no baseline or metric.

## Workflow

1. **State the goal as an observable outcome.** "Solve n-queens" is not a goal;
   "find a valid placement for 4 queens on a simulator" is.
2. **Apply the readiness checklist.** Return go, conditional or no-go, and name
   the missing evidence.
3. **Name the classical baseline and its measured performance.** Without it the
   quantum result has nothing to compare against.
4. **Define the success metric** and the comparison rule: what counts as equal,
   better or worse.
5. **Estimate resources.** Report qubits, depth, shots and runtime with the
   assumption behind each number.
6. **Hand off to `quantum-algorithms`** with the goal, baseline, metric and
   budget. Do not choose the family here.
7. **Report the framing record** and keep it with the project.

## Readiness checklist

| Dimension | Question | Evidence | Verdict effect |
|---|---|---|---|
| Problem size and structure | Is the instance small enough for the target device, and does it have the structure the method needs? | instance size, encoding, circuit estimate | no-go when the instance exceeds the budget |
| Classical baseline | Is there a named classical method and a measured result? | solver, input, runtime, quality | conditional when the method is named but unmeasured; no-go when no method exists |
| Expected advantage | What advantage is claimed, and at what size? | asymptotic argument and crossover estimate | conditional when the crossover is above the budget |
| Data and simulator | Are the inputs available and is a simulator sufficient? | data source, simulator or hardware target | conditional when access is missing |
| Success metric | Can the outcome be measured and compared? | metric, unit, acceptance rule | no-go when the metric is undefined |
| Resource budget | Are qubits, depth, shots and runtime bounded? | estimate from `resource-estimation.md` | conditional when the estimate exceeds the budget |

Verdicts:

- **Go:** every dimension has evidence and the estimate fits the budget.
- **Conditional:** one or more dimensions lack evidence but are fixable; name
  the evidence required.
- **No-go:** the instance exceeds the budget, no baseline exists, or the metric
  cannot be measured.

## Classical baseline and metric

The baseline is a named classical method run on the same instance, with its
runtime and solution quality recorded. The metric must be measurable and
comparable. For optimization, valid-solution rate and time-to-solution are
usually better than a single objective value. For chemistry, the energy and its
tolerance are the metric. See
[classical-baseline.md](references/classical-baseline.md).

## Resource estimate

Estimate from the proposed encoding and algorithm, and state the assumption
behind each number:

| Resource | How to estimate | Assumption to state |
|---|---|---|
| Qubits | encoding width plus ancillas | encoding and data register |
| Depth | layers per step times the number of steps | ansatz or algorithm and its order |
| Shots | from the target precision and the standard error | confidence and metric |
| Runtime | shots times depth times the per-shot cost | simulator or hardware rate |

See [resource-estimation.md](references/resource-estimation.md).

## Hand-off to algorithms

Pass the framing record to `quantum-algorithms`:

- the goal and the instance;
- the classical baseline and its result;
- the success metric and comparison rule;
- the resource budget and its assumptions.

If no algorithm family fits the record, `quantum-algorithms` returns it; update
the verdict instead of forcing a circuit.

## Pitfalls

- Starting from a circuit instead of a measurable goal.
- Comparing a quantum result with no classical baseline.
- Choosing a metric that cannot be measured on the target device.
- Ignoring the classical cost when claiming an advantage.
- Reporting a resource estimate without its assumptions.
- Treating a simulator run as hardware evidence.
- Letting the framing step choose the algorithm or write API code.

## References

- [Readiness checklist](references/readiness-checklist.md)
- [Classical baseline](references/classical-baseline.md)
- [Resource estimation](references/resource-estimation.md)
- [Algorithm selection](../quantum-algorithms/SKILL.md)
- [Qiskit syntax](../qiskit-workflow/SKILL.md)
