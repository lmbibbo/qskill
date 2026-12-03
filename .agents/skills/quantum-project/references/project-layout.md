# Project layout

A quantum project that uses this suite keeps code, notebooks and recorded results
separate. The layout is a recommendation, not a linter rule.

```text
my-quantum-project/
├── pyproject.toml          # pinned SDK versions, one extra per framework
├── README.md               # goal, level, framework, how to reproduce
├── src/
│   └── my_project/
│       ├── circuits.py     # level 2: circuit construction
│       ├── algorithms.py   # level 4: procedure and parameters
│       └── runner.py       # level 3: transpile, sample, result access
├── tests/
│   ├── test_circuits.py    # deterministic statevector/unitary checks
│   └── test_statistics.py  # shot-based checks with fixed seeds
├── notebooks/
│   └── exploration.ipynb   # scratch work; not the source of truth
└── results/
    └── <run-id>/           # counts, metadata, seeds, versions
```

## Rules

- `src/` is importable; notebooks import from it rather than redefining circuits.
- Tests are deterministic: fix seeds and assert exact statevectors where
  possible.
- `results/` records the seed, shot count and SDK version with every run, so a
  report can be reproduced.
- Keep hardware jobs out of `tests/`. Use a simulator or a mock provider.
- Put the abstraction level in the module docstring when it is not obvious.
