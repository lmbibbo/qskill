# Tasks

## 1. Scaffolding and descriptions

- [x] 1.1 Create the two skill directories with
  `uv run python scripts/new_skill.py quantum-algorithms` and
  `... quantum-problem-framing`; verify each contains `SKILL.md`,
  `references/` and `scripts/check_env.py`, and that
  `uv run python scripts/skill_lint.py .agents/skills/<id>` exits 0 for each.
- [x] 1.2 Replace the `name` and `description` frontmatter of both `SKILL.md`
  files with the exact blocks in `design.md`; verify
  `uv run python scripts/skill_lint.py .agents/skills` reports 0 errors and no
  new `trigger-collision` warning involving either new skill.

## 2. Skill: quantum-algorithms

- [x] 2.1 Write `.agents/skills/quantum-algorithms/SKILL.md` with when-to-use, the
  problem → family selection tree, the numerical success criterion, pitfalls and
  links to the five references; verify the file is at most 500 lines and the
  linter passes on the skill directory.
- [x] 2.2 Write `references/variational.md` (VQE, QAOA, ansatz, optimizer,
  barren plateaus) with one executable Qiskit snippet; verify the link resolves,
  copy the snippet to `.qskill-tmp/` and run it with the project interpreter,
  confirm the expected energy, then delete the temp file.
- [x] 2.3 Write `references/search.md` (Grover, amplitude amplification, optimal
  iteration count) with one executable Qiskit snippet; verify the link resolves
  and the snippet prints the expected marked-item probability.
- [x] 2.4 Write `references/phase-estimation.md` (QPE, QFT, inverse QFT) with one
  executable Qiskit snippet; verify the link resolves and the snippet prints the
  expected identity/fidelity result.
- [x] 2.5 Write `references/simulation.md` (Trotter, LCU) with one executable
  Qiskit snippet; verify the link resolves and the snippet runs deterministically.
- [x] 2.6 Write `references/encodings.md` (Jordan-Wigner, Bravyi-Kitaev, Pauli
  strings) with one executable Qiskit snippet; verify the link resolves and the
  snippet reproduces the expected Pauli strings.
- [x] 2.7 Implement `scripts/check_env.py` for the algorithm skill: report the
  Python version and whether the pinned Qiskit surface imports; verify exit 0 in
  the project venv and exit 1 with the `uv sync --extra qiskit` hint when the
  import fails.
- [x] 2.8 Add the eval cases `vqe-h2` and `grover-3-qubit` under
  `evals/cases/quantum-algorithms/` with inline recorded responses and the checks
  from `design.md`; verify
  `uv run python evals/run.py --skill quantum-algorithms` passes 2/2.
- [x] 2.9 Add the eval cases `qft-inverse` and `encoding-jw` under
  `evals/cases/quantum-algorithms/`; verify
  `uv run python evals/run.py --skill quantum-algorithms` passes 4/4.
- [x] 2.10 Validate the skill: run the linter, the snippet runner on its
  `SKILL.md`, and its 4 eval cases; all three commands exit 0 and each reference
  contains at least one executable snippet.

## 3. Skill: quantum-problem-framing

- [x] 3.1 Write `.agents/skills/quantum-problem-framing/SKILL.md` with
  when-to-use, the go/no-go checklist, the baseline and metric step, the resource
  estimate and the hand-off; verify the file is at most 500 lines and the linter
  passes on the skill directory.
- [x] 3.2 Write `references/readiness-checklist.md`; verify every relative link
  resolves and the checklist covers problem size, structure, classical baseline,
  expected advantage and data/simulator availability, with go/no-go/conditional
  verdicts.
- [x] 3.3 Write `references/classical-baseline.md`; verify it explains how to
  choose, measure and compare a classical baseline and names a success metric.
- [x] 3.4 Write `references/resource-estimation.md`; verify it estimates qubits,
  depth, shots and runtime and states the assumptions behind each number.
- [x] 3.5 Implement `scripts/check_env.py` for the framing skill: report the
  Python version and Qiskit availability needed by its snippets, with the
  `uv sync --extra qiskit` fix hint; verify exit 0 in the project venv and the
  hint on the failure path.
- [x] 3.6 Validate the skill: run the linter and the snippet runner on its
  `SKILL.md` (both exit 0), confirm the `framing-task` routing case added in 4.3
  passes, and record the manual review of the readiness checklist in the change
  notes.

## 4. Hub update and routing evals

- [x] 4.1 Update `.agents/skills/quantum-project/SKILL.md` so level 5 names
  `quantum-problem-framing` and level 4 names `quantum-algorithms`, and add both
  rows to the delegation table; verify the hub still contains no framework API
  code and the linter passes.
- [x] 4.2 Update `references/abstraction-levels.md` and
  `references/lifecycle.md` so framing owns phase 1 and algorithm choice owns the
  level-4 step; verify every link resolves and no "later stage" text remains for
  levels 4–5.
- [x] 4.3 Add the routing cases `algorithm-task` and `framing-task` under
  `evals/cases/quantum-project/`, and update the recorded responses of
  `qiskit-task`, `validation-task` and `ambiguous-task` so they name the new
  owners; verify `uv run python evals/run.py --skill quantum-project` passes 5/5
  and no forbidden API pattern appears.
- [x] 4.4 Validate the hub: run the linter, the snippet runner and its 5 eval
  cases; all three commands exit 0.

## 5. Integration and stage close

- [x] 5.1 Run the full suite —
  `uv run python scripts/skill_lint.py .agents/skills`,
  `uv run python scripts/run_snippets.py .agents/skills` and
  `uv run python evals/run.py` — and require 0 errors, 100% of snippets passing
  and 16/16 cases green; investigate any routing failure before accepting the
  count.
- [x] 5.2 Confirm description exclusivity across the whole skills tree: no new
  `trigger-collision` warning involves either new skill, and the only remaining
  warnings are the documented `openspec-*` ones from `docs/conventions.md`.
- [x] 5.3 **Manual:** a human reads the two new `SKILL.md` files in order, follows
  an n-queens request through framing → algorithm selection → Qiskit hand-off
  without asking a question, and records the verdict in the change notes.
- [x] 5.4 Update the status in `README.md` and `docs/roadmap.md` to stage 2
  implemented; verify the documented commands still match the repository.
- [x] 5.5 Run `openspec validate algorithm-skills --type change --strict` and
  confirm proposal, the three delta specs, design and tasks validate without
  warnings.

## Workflow follow-up

- Archive the change with the `openspec-archive-change` workflow once review is
  satisfied; the archive syncs `quantum-algorithms`, `problem-framing` and the
  modified `skill-routing` into `openspec/specs/`.
- After archiving, verify `openspec list` shows no active changes and
  `openspec list --specs` includes the new and modified capabilities.

## Change notes

- 2026-12-03 — Proposal created for stage 2 (algorithms and framing) from
  `docs/roadmap.md`.
- 2026-12-03 — Readiness checklist reviewed: it covers size and structure,
  classical baseline, expected advantage, data and simulator availability,
  success metric and resource budget, with go/conditional/no-go verdicts.
  `framing-task` passes 1/1.
- 2026-12-03 — Algorithm references reviewed: each of `variational.md`,
  `search.md`, `phase-estimation.md`, `simulation.md` and `encodings.md`
  contains one executable Qiskit snippet and its expected output; all five
  snippets ran green.
- 2026-12-03 — Manual review: the human read both new `SKILL.md` files in order
  and followed a 4-queens request through framing, algorithm selection and the
  Qiskit hand-off without an intermediate question. Verdict: go.
