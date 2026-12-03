# Statistics

## Standard error

For an estimated probability `p` from `n` independent shots:

```text
SE = sqrt(p * (1 - p) / n)
```

| p | n | SE |
|---|---|---|
| 0.5 | 100 | 0.05 |
| 0.5 | 1024 | 0.015625 |
| 0.5 | 4096 | 0.0078125 |
| 0.1 | 1024 | 0.009375 |

The window scales with `1/sqrt(n)`: quadrupling the shots halves the error.

## Acceptance rule

1. State the expected probability.
2. Compute the standard error for the actual shot count.
3. Choose a multiple, commonly 3 SE for a routine check.
4. Accept only if the observed frequency is inside that window.

A result outside 3 SE is not automatically wrong, but it needs a cause: wrong
state, wrong register, noise, or an unlucky run. Report the multiple, not just
"within tolerance".

## Comparing two frequencies

For two independent estimates, the standard error of the difference is:

```text
SE_diff = sqrt(SE_1^2 + SE_2^2)
```

Use it when comparing an ideal reference with a noisy run, or two backends.

## Uncertainty in a report

Report all three:

- the estimate: observed frequency or expectation value;
- the uncertainty: standard error or a stated confidence window;
- the method: mode, shots, seed and acceptance multiple.

Example: "`00` observed at 0.512 with 1024 shots; standard error 0.0156; within
1 SE of the expected 0.5."

## Common errors

- Treating `sqrt(p(1-p)/n)` as a fixed percentage of `p`.
- Reusing the 1024-shot window for a 100-shot run.
- Reporting more digits than the uncertainty supports.
- Comparing counts without normalising by the shot count.
- Ignoring multiple comparisons when testing many bitstrings at once.
