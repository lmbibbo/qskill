# skill-authoring Specification

## Purpose

Defines the repository contract for authoring agent skills: where a skill lives,
what its frontmatter and size must satisfy, how its code samples are proven to
execute, and how eval cases are declared and run. It exists so that every skill
in the suite is created and validated the same way.

## Requirements

### Requirement: Skill layout

Every skill SHALL be a directory under `.agents/skills/<skill-id>/` containing a
`SKILL.md`, and MAY contain `references/`, `scripts/` and `assets/`
subdirectories. The skill ID SHALL be the directory name in kebab-case and SHALL
be unique across the repository.

#### Scenario: A well-formed skill is accepted
- **WHEN** a contributor runs `python scripts/skill_lint.py .agents/skills`
- **THEN** every discovered skill directory with a `SKILL.md` is checked and the
  command exits 0 if all of them satisfy the layout

#### Scenario: A misfiled skill is reported
- **WHEN** a `SKILL.md` exists outside a skill directory, or a skill directory
  name is not kebab-case
- **THEN** the linter reports the offending path with the violated layout rule
  and exits non-zero

### Requirement: Frontmatter contract

The linter SHALL require `name` and `description` in each `SKILL.md`
frontmatter, SHALL require the display name to match the skill directory, SHALL
require the description to be between 60 and 500 characters, and SHALL flag
descriptions that collide with another skill.

#### Scenario: Missing or malformed frontmatter
- **WHEN** a `SKILL.md` has no `description`, or a `name` that differs from its
  directory, or a description outside the allowed length
- **THEN** the linter reports the file, the rule and the observed value, and the
  run fails

#### Scenario: Overlapping triggers are surfaced
- **WHEN** two skills declare descriptions that share four or more significant
  keywords
- **THEN** the linter reports both skill IDs as a possible routing collision
  without failing the run

### Requirement: Skill size limit

A `SKILL.md` SHALL NOT exceed 500 lines, so that detail lives in `references/`
files loaded on demand.

#### Scenario: Oversized skill is rejected
- **WHEN** a `SKILL.md` has 501 lines or more
- **THEN** the linter reports the line count and the file, and the run fails

### Requirement: Local references resolve

Every relative link in a `SKILL.md` that points to a file inside the skill
directory SHALL resolve to an existing file.

#### Scenario: Broken reference
- **WHEN** a `SKILL.md` links to `references/api-map.md` but that file does not
  exist
- **THEN** the linter reports the broken target and exits non-zero

### Requirement: Executable snippets

`scripts/run_snippets.py` SHALL extract every fenced `python` block from a skill
and execute each block in an isolated subprocess with a timeout, reporting the
result per block. A block annotated with `# qskill: skip` SHALL be reported as
skipped and SHALL NOT fail the run.

#### Scenario: A snippet that raises fails the run
- **WHEN** a skill contains a Python block that raises an exception, or exceeds
  the timeout
- **THEN** the runner reports the file, the block order and the captured error,
  and exits non-zero

#### Scenario: A required-credentials snippet is skipped
- **WHEN** a block is annotated with `# qskill: skip`
- **THEN** the runner lists it as skipped and the run can still exit 0

#### Scenario: All snippets execute
- **WHEN** every Python block in a skill runs successfully
- **THEN** the runner exits 0 and prints how many blocks passed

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

### Requirement: Skill scaffolding

`scripts/new_skill.py <skill-id>` SHALL create `.agents/skills/<skill-id>/` from
the canonical template with a `SKILL.md`, a `references/api-map.md` stub and a
`scripts/check_env.py` stub, and SHALL refuse to overwrite an existing skill.

#### Scenario: Scaffolding a new skill
- **WHEN** a contributor runs `python scripts/new_skill.py demo` and no `demo`
  skill exists
- **THEN** the template files are created and the generated skill passes the
  linter

#### Scenario: Existing skill is protected
- **WHEN** the target skill directory already exists
- **THEN** the script reports the conflict, makes no change and exits non-zero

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

### Requirement: Reproducible environment

The repository SHALL declare Python 3.12 and pinned dependency extras for Qiskit,
PennyLane, Cirq and development tooling, and the linter SHALL run using only the
development tooling, without requiring any quantum SDK to be installed.

#### Scenario: Linting without quantum SDKs
- **WHEN** only the development tooling is installed
- **THEN** `scripts/skill_lint.py` completes and reports its result

#### Scenario: Pinned versions are discoverable
- **WHEN** a contributor reads `pyproject.toml`
- **THEN** each supported SDK is available as a named extra with an explicit
  version constraint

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
