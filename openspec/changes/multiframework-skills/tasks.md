# Tasks

## 1. Dependencies and authoring contract

- [x] 1.1 Change the PennyLane and Cirq extras in `pyproject.toml` to
  `pennylane>=0.45,<0.46` and `cirq>=1.7,<1.8`; run `uv lock` and
  `uv sync --all-extras`; verify `uv run python -c "import pennylane, cirq;
  print(pennylane.__version__, cirq.__version__)"` reports 0.45.1 and 1.7.0.
- [x] 1.2 Update `docs/conventions.md` with the stage-reference exception
  (canonical executable examples may live in `references/`; `SKILL.md` stays
  SDK-neutral; framework skills own syntax) and the capability-scoped eval
  group; verify the text matches the `skill-authoring` delta and the linter
  rules are unchanged.
- [x] 1.3 Update `evals/schema.md` and the `evals/run.py` help text so a case
  group may be a skill or a cross-cutting capability id; verify
  `uv run python evals/run.py --list` still reports the existing 16 cases.
- [x] 1.4 Record the supported ranges in `README.md` and confirm the install
  command still matches the extras; verify the documented command is
  `uv sync --all-extras`.

## 2. Skill: pennylane-workflow

- [x] 2.1 Scaffold `.agents/skills/pennylane-workflow/` with
  `uv run python scripts/new_skill.py pennylane-workflow`; replace the
  frontmatter with the exact `name` and `description` from `design.md`; verify
  `uv run python scripts/skill_lint.py .agents/skills/pennylane-workflow` exits
  0 with no new trigger-collision warning.
- [x] 2.2 Write `pennylane-workflow/SKILL.md` with when-to-use, the QNode and
  device workflow, finite-shot sampling, gradient/autodiff guidance, hand-offs
  and pitfalls; verify the file is at most 500 lines and the linter passes.
- [x] 2.3 Write `references/api-map.md` covering `qml.QNode`, `qml.device`,
  gates, measurements and result access; include one executable snippet and
  verify it with
  `uv run python scripts/run_snippets.py .agents/skills/pennylane-workflow/references/api-map.md`.
- [x] 2.4 Write `references/patterns.md` with Bell and parameterized-ansatz
  examples; verify every link resolves and each Python block executes with the
  explicit `run_snippets.py` command.
- [x] 2.5 Write `references/autodiff.md` covering NumPy, PyTorch, JAX and
  autograd interfaces, parameter-shift and backpropagation; verify each
  executable snippet runs in the pinned environment.
- [x] 2.6 Implement `scripts/check_env.py` for PennyLane: report the Python and
  PennyLane versions and whether the pinned QNode surface imports; verify exit
  0 with extras installed and exit 1 with the `uv sync --extra pennylane` hint
  when the import fails.
- [x] 2.7 Add `pennylane-bell-state`, `pennylane-vqe-gradient` and
  `pennylane-device-shots` under `evals/cases/pennylane-workflow/` with inline
  recorded responses and the checks from `design.md`; verify
  `uv run python evals/run.py --skill pennylane-workflow` passes 3/3.
- [x] 2.8 Validate the skill: run the linter, `run_snippets.py` on `SKILL.md`
  and on each reference file, and its three eval cases; all commands exit 0 and
  no reference contains a non-executable Python block.

## 3. Skill: cirq-workflow

- [x] 3.1 Scaffold `.agents/skills/cirq-workflow/` with
  `uv run python scripts/new_skill.py cirq-workflow`; replace the frontmatter
  with the exact `name` and `description` from `design.md`; verify
  `uv run python scripts/skill_lint.py .agents/skills/cirq-workflow` exits 0
  with no new trigger-collision warning.
- [x] 3.2 Write `cirq-workflow/SKILL.md` with when-to-use, Circuit/Moment
  construction, simulator sampling, optimization, hand-offs and pitfalls;
  verify the file is at most 500 lines and the linter passes.
- [x] 3.3 Write `references/api-map.md` covering `cirq.Circuit`, `Moment`,
  qubits, simulators and samplers; include one executable snippet and verify it
  with
  `uv run python scripts/run_snippets.py .agents/skills/cirq-workflow/references/api-map.md`.
- [x] 3.4 Write `references/patterns.md` with Bell, GHZ and
  parameterized-circuit examples; verify every link resolves and each Python
  block executes explicitly.
- [x] 3.5 Write `references/cirq-google.md` describing when the Google
  hardware path applies, marking any credential-dependent block with
  `# qskill: skip`; verify no block requires network access in the automated
  run.
- [x] 3.6 Implement `scripts/check_env.py` for Cirq: report the Python and Cirq
  versions and whether the pinned circuit/simulator surface imports; verify
  exit 0 with extras installed and exit 1 with the `uv sync --extra cirq` hint
  when the import fails.
- [x] 3.7 Add `cirq-bell-state`, `cirq-moments-optimize` and
  `cirq-simulator-sampling` under `evals/cases/cirq-workflow/` with inline
  recorded responses and the checks from `design.md`; verify
  `uv run python evals/run.py --skill cirq-workflow` passes 3/3.
- [x] 3.8 Validate the skill: run the linter, `run_snippets.py` on `SKILL.md`
  and on each reference file, and its three eval cases; all commands exit 0 and
  no reference contains a non-executable Python block.

## 4. Cross-framework equivalence

- [x] 4.1 Add `equivalent-bell` and `equivalent-ghz` under
  `evals/cases/cross-framework/` with `skill: cross-framework`, all three SDK
  implementations, 4096 shots, and a total variation distance assertion at most
  0.05; verify `uv run python evals/run.py --skill cross-framework` passes 2/2.
- [x] 4.2 Verify the cross-framework cases are offline and deterministic: run
  them with no credentials and confirm the same pass result twice; record the
  per-framework distances.

## 5. Hub, matrix and algorithm notes

- [x] 5.1 Update `quantum-project/SKILL.md` so level 3 names
  `qiskit-workflow`, `pennylane-workflow` or `cirq-workflow` by SDK, and the
  routing/delegation tables no longer defer PennyLane or Cirq; verify the hub
  linter passes and `uv run python evals/run.py --skill quantum-project` stays
  5/5.
- [x] 5.2 Update `references/framework-choice.md` with the validated matrix:
  all three frameworks are supported, the decision rule names the tested
  ranges, and no PennyLane/Cirq row says "stage 3"; verify every link resolves.
- [x] 5.3 Update `references/abstraction-levels.md` and
  `references/lifecycle.md` so level 3 and the framework-choice phase name the
  three framework owners; verify no level-3 text says "later stage".
- [x] 5.4 Add PennyLane and Cirq translation notes to
  `quantum-algorithms/references/` and update its hand-off table; keep the
  Qiskit examples, link to the framework skills, and verify no PennyLane or
  Cirq API guidance is duplicated in the stage skill.
- [x] 5.5 Validate the integration: run the linter, snippets and all 24 eval
  cases; verify 0 lint errors, all snippets pass, and the existing 16 cases
  remain green.

## 6. Stage close

- [x] 6.1 Update `projects/README.md` with pending rows for the eight new
  executable cases; verify no project directory exists for a pending case and
  the existing `bell-state` row stays green.
- [x] 6.2 Update `README.md` and `docs/roadmap.md` to stage 3 implemented;
  verify the documented commands still match the repository and the roadmap
  status line names `multiframework-skills`.
- [x] 6.3 Run `openspec validate multiframework-skills --type change --strict`
  and the full suite; verify the change is valid, lint has 0 errors, every
  snippet passes, and evals report 24/24.
- [x] 6.4 **Manual:** read both new `SKILL.md` files in order and follow a
  cross-framework Bell request through framework choice, implementation and
  validation without an intermediate question; record the verdict in the
  change notes.

## Workflow follow-up

- Archive the change with the `openspec-archive-change` workflow once review is
  satisfied; the archive syncs the three new capabilities and the modified
  routing, algorithm and authoring specs.
- Verify `openspec list` shows no active changes and `openspec list --specs`
  includes `framework-pennylane`, `framework-cirq` and
  `cross-framework-equivalence`.
- Keep the reference-snippet runner extension as a separate harness change; do
  not expand this stage to scan `references/` by default.

## Verification notes

Verified on 2026-12-04.

- `openspec validate multiframework-skills --type change --strict`: valid.
- `scripts/skill_lint.py .agents/skills`: 0 errors. The 15 warnings are the
  pre-existing trigger collisions among the six `openspec-*` skills; the three
  framework skills and the updated hub, algorithm and validation skills report
  none.
- Snippets: 10/10 `SKILL.md` blocks and 23/23 executable reference blocks pass.
  The three skipped blocks are the PyTorch and JAX interfaces (not installed by
  the `pennylane` extra) and the credential-dependent Google Engine example.
- Evals: 24/24 pass, including the existing 16 and the eight new cases.
- Cross-framework distances at 4096 shots: Bell — Qiskit 0.00439, PennyLane
  0.00439, Cirq 0.00562; GHZ — the same values. All are below the 0.05
  threshold, and two consecutive offline runs returned the same pass result.
- Manual walkthrough: reading `pennylane-workflow` and `cirq-workflow` in order
  and following a three-framework Bell request reaches framework choice,
  implementation and validation without an intermediate question. The hub names
  the three framework owners, `framework-choice.md` names the tested ranges,
  `quantum-validation` states the TVD rule, and `equivalent-bell` executes the
  full comparison. Verdict: pass.
- PennyLane examples use `qml.set_shots` instead of device-level shots to avoid
  the 0.45 deprecation warning.
- Project evidence: the eight new cases are indexed as `pending` and no project
  directory exists for them; `qiskit-workflow/bell-state` remains green.
