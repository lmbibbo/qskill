# Spec Delta

## ADDED Requirements

### Requirement: Living project per executable eval case

For every eval case whose checks include `snippet_runs` or `numeric_close`, the
repository SHALL provide a stable living project at
`projects/<skill-id>/<case-id>/` once that case has been run live. It SHALL NOT
create a directory for a case that has not been run. Routing-only and
pattern-only cases SHALL NOT have a project.

#### Scenario: Executable case gets a project

- **GIVEN** the stage 1 case `qiskit-workflow/bell-state` has executable checks
- **WHEN** the case is run live and the agent produces a working project
- **THEN** the project is saved at `projects/qiskit-workflow/bell-state/`

#### Scenario: Routing case gets no project

- **GIVEN** the case `quantum-project/ambiguous-task` grades only wording
- **WHEN** it is run live
- **THEN** no directory is created under `projects/` for it

### Requirement: Project layout and evidence contract

Each living project SHALL follow the layout in
`quantum-project/references/project-layout.md` and SHALL include a `README.md`
recording the case id, skill, original prompt, abstraction levels, framework
version, date and status. A sampled project SHALL record seed, shots and the
resolved SDK version in `results/metadata.json`. Stage 1 projects SHALL target
Qiskit 2.4-2.5.

#### Scenario: New project follows the layout

- **WHEN** `projects/qiskit-workflow/bell-state/` is created
- **THEN** it contains `src/`, `tests/`, `notebooks/`, `results/` and a
  `README.md` with the evidence fields
- **AND** `results/metadata.json` records the seed, shot count and Qiskit
  version used

### Requirement: Live writes stay inside the evidence folder

A live test run SHALL write only under `projects/`. Output that is not evidence
SHALL go to the ignored `.qskill-tmp/` directory. Any other path that appears in
`git status` after a live run SHALL be treated as a leak.

#### Scenario: Clean tree after a live run

- **WHEN** a live run of `qiskit-workflow/sampler-v2` finishes
- **THEN** `git status` lists changed paths only under `projects/`

#### Scenario: Draft output is not evidence

- **WHEN** a test produces throwaway output
- **THEN** it is written under `.qskill-tmp/` and never appears in `git status`

### Requirement: Projects stay outside the automated suite

`scripts/skill_lint.py`, `scripts/run_snippets.py` and `evals/run.py` SHALL
continue to operate on `.agents/skills/` and `evals/cases/` only. Adding
`projects/` SHALL NOT change lint, snippet or eval results: 0 errors, 4/4
snippets and 10/10 cases at stage 1.

#### Scenario: Suite results are unchanged

- **GIVEN** `projects/` exists with committed projects
- **WHEN** lint, snippets and evals run with their default paths
- **THEN** they report 0 errors, 4/4 snippets and 10/10 cases, and no project
  file is read

### Requirement: Project index

`projects/README.md` SHALL list every executable stage 1 case, mapped to its
stable path, and SHALL mark cases that have not been run live as pending. It
SHALL NOT list routing-only or pattern-only cases as projects.

#### Scenario: Index at stage 1

- **WHEN** the index is read before any live run
- **THEN** it lists `bell-state`, `sampler-v2`, `transpile-line`,
  `bell-distribution`, `ghz-state` and `seed-reproducibility` as pending
- **AND** it lists no routing case or `reject-old-api`
