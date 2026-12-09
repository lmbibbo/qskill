# Spec Delta

## ADDED Requirements

### Requirement: Stage reference examples

A stage skill MAY include canonical executable framework examples in
`references/` when they prove the stage's numerical or methodological claim.
Its `SKILL.md` SHALL remain SDK-neutral, and framework-specific syntax guidance
SHALL stay in the owning framework skill. `docs/conventions.md` SHALL record
this exception.

#### Scenario: Algorithm reference keeps a Qiskit example
- **WHEN** `quantum-algorithms/references/variational.md` contains a Qiskit
  snippet that proves the H2 energy
- **THEN** the `quantum-algorithms/SKILL.md` does not teach Qiskit syntax, names
  `qiskit-workflow` for it, and the example remains executable
  (eval `vqe-h2`)

#### Scenario: Translation note points to the framework skill
- **WHEN** a stage reference adds a PennyLane or Cirq translation note
- **THEN** the note links to `pennylane-workflow` or `cirq-workflow` and does
  not reproduce that skill's API guidance (eval `equivalent-bell`)

## MODIFIED Requirements

### Requirement: Eval case execution

`evals/run.py` SHALL discover YAML eval cases under
`evals/cases/<skill-or-capability-id>/`, SHALL support listing them without
executing anything, and SHALL report a pass or fail result per case. A
cross-cutting capability MAY use its capability id as the case group. Supported
checks SHALL include `required_patterns`, `forbidden_patterns`, `snippet_runs`
and `numeric_close`.

#### Scenario: Listing with no cases
- **WHEN** `evals/cases/` contains no case files and the runner is invoked with
  `--list`
- **THEN** it exits 0 and reports that zero cases were found

#### Scenario: A failing check fails the case
- **WHEN** a case's `forbidden_patterns` matches the produced answer, or a
  `numeric_close` check is outside its tolerance
- **THEN** the runner reports the case id and the failed check, and exits
  non-zero

#### Scenario: No network access required
- **WHEN** the eval suite runs on a machine without credentials or internet
- **THEN** every case still produces a deterministic result

#### Scenario: Cross-cutting capability group
- **WHEN** the cross-framework equivalence cases live under
  `evals/cases/cross-framework/`
- **THEN** the runner discovers and runs them like a skill-scoped group
  (eval `equivalent-bell`)
