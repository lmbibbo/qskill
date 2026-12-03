# Tasks

## 1. Scaffolding and environment

- [x] 1.1 Create the three skill directories with
  `uv run python scripts/new_skill.py quantum-project`,
  `... qiskit-workflow` and `... quantum-validation`; verify each directory
  contains `SKILL.md`, `references/api-map.md` and `scripts/check_env.py`, and
  that `uv run python scripts/skill_lint.py .agents/skills/<id>` exits 0 for
  each.
- [x] 1.2 Replace the `name` and `description` frontmatter of the three
  `SKILL.md` files with the exact blocks in `design.md`; verify
  `uv run python scripts/skill_lint.py .agents/skills/quantum-project
  .agents/skills/qiskit-workflow .agents/skills/quantum-validation` reports no
  errors and no `trigger-collision` warnings between these three skills.
- [x] 1.3 Install the Qiskit runtime surface with `uv sync --extra qiskit` and
  verify `uv run python -c "import qiskit, qiskit_aer; print(qiskit.__version__)"`
  prints a `2.4.x` version. (First sync needs network; this is environment
  setup, never part of an eval run.)

## 2. Hub skill: quantum-project

- [x] 2.1 Write `.agents/skills/quantum-project/SKILL.md` with when-to-use, the
  five-level abstraction map, lifecycle phases, routing rules, delegation table,
  ambiguity policy and hand-off contract, linking to the four references; verify
  the file is at most 500 lines and the linter passes on the skill directory.
- [x] 2.2 Write `references/abstraction-levels.md`, `references/lifecycle.md`,
  `references/framework-choice.md` and `references/project-layout.md`; verify
  every relative link resolves, that the level table lists 5→1 with name,
  question, examples and owner per level, and that the hub body contains no
  framework API code (search for `QuantumCircuit` and `import qiskit`, expect no
  matches).
- [x] 2.3 Implement `scripts/check_env.py` for the hub: report the Python version
  and whether the `qiskit` extra is importable, without failing when it is
  absent; verify it exits 0 in the project venv and exits 1 with the
  `uv sync --extra qiskit` hint when run from a temporary venv without Qiskit.
- [x] 2.4 Add the routing eval cases `qiskit-task`, `validation-task` and
  `ambiguous-task` under `evals/cases/quantum-project/` with inline recorded
  responses and pattern checks from `design.md`, including the five-level map in
  `ambiguous-task`; verify
  `uv run python evals/run.py --skill quantum-project` passes 3/3 and that each
  forbidden pattern is absent from its recorded response.
- [x] 2.5 Validate the hub: run
  `uv run python scripts/skill_lint.py .agents/skills/quantum-project`,
  `uv run python scripts/run_snippets.py .agents/skills/quantum-project` and
  `uv run python evals/run.py --skill quantum-project`; all three must exit 0.

## 3. Framework skill: qiskit-workflow

- [x] 3.1 Write `.agents/skills/qiskit-workflow/SKILL.md` with the
  build → transpile → execute → measure workflow, primitive usage, 2.x pitfalls
  and reference links; verify the file is at most 500 lines and the linter
  passes on the directory.
- [x] 3.2 Write `references/api-map.md`, `references/patterns.md` and
  `references/migration-1x-2x.md`; verify links resolve, and that no reference
  or SKILL paragraph shows `execute(`, `BasicAer`, `qiskit.providers.aer` or
  `qiskit.IBMQ` as a supported call.
- [x] 3.3 Implement `scripts/check_env.py` for the framework skill: import
  `QuantumCircuit` and `StatevectorSampler`, report the installed Qiskit version
  and fail with `uv sync --extra qiskit` when the import or the 2.4–2.5 range
  does not hold; verify exit 0 in the project venv and that a missing import
  path produces exit 1 with the hint.
- [x] 3.4 Add the eval cases `bell-state`, `transpile-line`, `sampler-v2` and
  `reject-old-api` under `evals/cases/qiskit-workflow/` with inline recorded
  responses matching `design.md`; verify
  `uv run python evals/run.py --skill qiskit-workflow` passes 4/4.
- [x] 3.5 Validate the skill: lint the directory, run its snippets (every Python
  block in `SKILL.md` executes, counts sum to shots where the case asserts it),
  and re-run its 4 eval cases; all commands must exit 0.

## 4. Stage skill: quantum-validation

- [x] 4.1 Write `.agents/skills/quantum-validation/SKILL.md` with SDK-neutral
  validation strategy, mode selection, tolerance derivation, reproducibility,
  uncertainty reporting and reference links; verify ≤ 500 lines and a clean lint.
- [x] 4.2 Write `references/simulation-modes.md`, `references/testing.md` and
  `references/statistics.md`; verify links resolve and that the stage skill
  contains no framework import or API call example (it links to
  `qiskit-workflow` instead).
- [x] 4.3 Implement `scripts/check_env.py` for the validation skill: report the
  Python version and Qiskit availability needed by its snippets, with the
  `uv sync --extra qiskit` fix hint; verify exit 0 in the project venv and the
  hint on the failure path.
- [x] 4.4 Add the eval cases `bell-distribution`, `ghz-state` and
  `seed-reproducibility` under `evals/cases/quantum-validation/`, including the
  explicit `numeric_close` pattern for the observed frequency; verify
  `uv run python evals/run.py --skill quantum-validation` passes 3/3.
- [x] 4.5 Validate the skill: lint the directory, run its snippets, and re-run
  its 3 eval cases; all commands must exit 0 and the reported frequency must sit
  inside the stated tolerance.

## 5. Integration and stage close

- [x] 5.1 Run the full suite —
  `uv run python scripts/skill_lint.py .agents/skills`,
  `uv run python scripts/run_snippets.py .agents/skills` and
  `uv run python evals/run.py` — and record the pass rate; require ≥ 8/10 cases
  green, 100 % of snippets passing, and investigate any routing failure before
  accepting the numeric threshold.
- [x] 5.2 Confirm description exclusivity across the whole skills tree: no
  `trigger-collision` warning involves any of the three new skills, and the only
  remaining warnings are the documented `openspec-*` ones from
  `docs/conventions.md`.
- [x] 5.3 **Manual:** a human reads the three `SKILL.md` files in order, places a
  sample request on the five abstraction levels, and follows the lifecycle and
  hand-offs without asking a question; record the verdict in the change notes.
- [x] 5.4 Update the `README.md` status section to stage 1 implemented and add
  the stage status to `docs/roadmap.md`; verify the documented commands still
  match the repository (`uv run python scripts/skill_lint.py`,
  `scripts/run_snippets.py`, `evals/run.py --list`).
- [x] 5.5 Run `openspec validate core-quantum-skills --type change --strict`
  and confirm proposal, three delta specs, design and tasks validate without
  warnings.

## Workflow follow-up

- Archive the change with the `openspec-archive-change` workflow once review is
  satisfied; the archive syncs `skill-routing`, `framework-qiskit` and
  `circuit-validation` into `openspec/specs/`.
- After archiving, verify `openspec list` shows no active changes and
  `openspec list --specs` includes the three new capabilities.

## Change notes

- 2026-12-02 — Manual review (5.3): the three `SKILL.md` files were read in
  order; a sample request was placed on the five abstraction levels, and the
  lifecycle and hand-offs were followable without questions. Verdict: pass.
