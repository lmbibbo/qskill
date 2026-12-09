# Project evidence

`projects/` holds the living projects produced when an executable eval case is
run by a real agent. A project is evidence that the skills can build something
runnable; it is not a supported application and it is not part of the automated
suite.

## Path convention

`projects/<skill-or-capability-id>/<case-id>/` mirrors
`evals/cases/<skill-or-capability-id>/<case-id>.yaml`. Grouping by skill or
capability keeps case ids unique. Running the same case again overwrites the same
folder, so `git diff` shows what changed between runs and `git log` is the
history of runs.

Only cases with `snippet_runs` or `numeric_close` get a project. Routing cases
and `reject-old-api` grade wording, not a runnable artefact, so they have no
directory.

## Evidence contract

Each project follows the
[project layout](../.agents/skills/quantum-project/references/project-layout.md):
`src/`, `tests/`, `notebooks/`, `results/`.

Its `README.md` starts with the evidence frontmatter:

```yaml
---
case: qiskit-workflow/bell-state
skill: qiskit-workflow
prompt: Build a Bell state with Qiskit and sample 1024 shots.
levels: [3, 2]
framework: qiskit 2.4.2
date: 2026-12-03
status: green
---
```

- `results/metadata.json` records the seed, shot count and resolved SDK version.
- Dependencies are pinned exactly in the project's `pyproject.toml`.
- Do not commit a `uv.lock`, a virtualenv or caches inside a project.
- Review a project before committing it; write throwaway output to the ignored
  `.qskill-tmp/` instead.

A case becomes `green` when it has been run live, the project reproduces its
recorded result, and the diff has been reviewed. Until then it stays `pending`
and no directory exists.

## Index

| Case | Skill | Path | Status | Date |
|---|---|---|---|---|
| `bell-state` | `qiskit-workflow` | `projects/qiskit-workflow/bell-state/` | green | 2026-12-03 |
| `sampler-v2` | `qiskit-workflow` | `projects/qiskit-workflow/sampler-v2/` | pending | - |
| `transpile-line` | `qiskit-workflow` | `projects/qiskit-workflow/transpile-line/` | pending | - |
| `bell-distribution` | `quantum-validation` | `projects/quantum-validation/bell-distribution/` | pending | - |
| `ghz-state` | `quantum-validation` | `projects/quantum-validation/ghz-state/` | pending | - |
| `seed-reproducibility` | `quantum-validation` | `projects/quantum-validation/seed-reproducibility/` | pending | - |
| `vqe-h2` | `quantum-algorithms` | `projects/quantum-algorithms/vqe-h2/` | pending | - |
| `grover-3-qubit` | `quantum-algorithms` | `projects/quantum-algorithms/grover-3-qubit/` | pending | - |
| `qft-inverse` | `quantum-algorithms` | `projects/quantum-algorithms/qft-inverse/` | pending | - |
| `encoding-jw` | `quantum-algorithms` | `projects/quantum-algorithms/encoding-jw/` | pending | - |
| `four-queens` | `quantum-algorithms` | `projects/quantum-algorithms/four-queens/` | green | 2026-12-06 |
| `pennylane-bell-state` | `pennylane-workflow` | `projects/pennylane-workflow/pennylane-bell-state/` | pending | - |
| `pennylane-vqe-gradient` | `pennylane-workflow` | `projects/pennylane-workflow/pennylane-vqe-gradient/` | pending | - |
| `pennylane-device-shots` | `pennylane-workflow` | `projects/pennylane-workflow/pennylane-device-shots/` | pending | - |
| `cirq-bell-state` | `cirq-workflow` | `projects/cirq-workflow/cirq-bell-state/` | pending | - |
| `cirq-moments-optimize` | `cirq-workflow` | `projects/cirq-workflow/cirq-moments-optimize/` | pending | - |
| `cirq-simulator-sampling` | `cirq-workflow` | `projects/cirq-workflow/cirq-simulator-sampling/` | pending | - |
| `equivalent-bell` | `cross-framework` | `projects/cross-framework/equivalent-bell/` | green | 2026-12-06 |
| `equivalent-ghz` | `cross-framework` | `projects/cross-framework/equivalent-ghz/` | pending | - |
