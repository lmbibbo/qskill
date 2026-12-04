# Readiness checklist

Use this checklist before any implementation. Each dimension produces evidence,
and the evidence determines the verdict.

## Dimensions

### 1. Problem size and structure

- How many variables, modes or candidates does the instance have?
- Does the structure match a known family (search, eigenvalue, ground state,
  dynamics, optimization)?
- What encoding width does the instance need, including ancillas?
- Does the instance fit the simulator or device budget?

### 2. Classical baseline

- Which classical method solves the instance today?
- What are its input, runtime and solution quality?
- Is the baseline run on the same instance and the same metric?

### 3. Expected advantage

- What advantage is claimed: asymptotic, constant factor, or none yet?
- At what problem size is the crossover expected?
- Is that size inside the resource budget?

### 4. Data and simulator availability

- Are the inputs available and licensed for use?
- Is a statevector simulator sufficient for the claim?
- If hardware is required, is access confirmed?

### 5. Success metric

- What is measured: energy, probability, valid-solution rate, time-to-solution?
- What is the acceptance rule and the tolerance?
- Can the metric be measured on the target device?

### 6. Resource budget

- Qubits, depth, shots and runtime estimates, each with its assumption.
- Does the estimate fit the simulator or hardware budget?

## Verdicts

| Verdict | When |
|---|---|
| Go | Every dimension has evidence and the estimate fits the budget. |
| Conditional | Evidence is missing but fixable; name what is required. |
| No-go | The instance exceeds the budget, no baseline exists, or the metric cannot be measured. |

## Recording the verdict

Write one line per dimension: the evidence, the source and whether it passes.
Then write the verdict and the evidence that would change it. A conditional
verdict without a named missing item is not a verdict.
