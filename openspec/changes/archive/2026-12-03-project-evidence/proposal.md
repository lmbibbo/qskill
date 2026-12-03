# Proposal

## Why

Validation currently stops at recorded responses: `evals/run.py` grades a frozen
answer, and nothing proves that a live agent using the skills can produce a
runnable project. The repository also has no home for such projects, so every
live test either risks polluting the tree or is thrown away. A tracked
`projects/` folder turns each live run into reviewable evidence that the skills
work end to end.

## What Changes

- Add a tracked `projects/` directory with a stable path per executable eval
  case: `projects/<skill-id>/<case-id>/`.
- Only cases with `snippet_runs` or `numeric_close` get one; routing cases and
  `reject-old-api` grade wording, not a runnable artefact.
- Each project follows `quantum-project/references/project-layout.md`
  (`src/`, `tests/`, `notebooks/`, `results/`) and carries a `README.md` with
  evidence frontmatter: case, skill, original prompt, abstraction levels,
  framework version, date and status.
- Record seed, shots and resolved SDK version in `results/metadata.json`.
  Pin exact versions in the project's `pyproject.toml`; do not commit a
  `uv.lock` per project.
- Add `projects/README.md` as the index and the evidence contract, and create
  six pending rows for the stage 1 cases.
- Document the policy in `docs/conventions.md`: writes under `projects/` are
  expected, any other path during a live run is a leak, and `.qskill-tmp/`
  stays the ignored draft area.
- Add `.gitignore` coverage only for project artefacts not already ignored;
  existing patterns cover `.venv/`, `__pycache__/`, `*.egg-info/`,
  `.pytest_cache/` and `.env` at any depth.
- Mention the folder in `README.md` so it is discoverable.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `skill-authoring`: adds a requirement that every executable eval case has a
  stable living-project path and that the repository defines the evidence
  contract for it. The existing authoring, linting and eval requirements are
  unchanged.

## Impact

- Files: `projects/`, `docs/conventions.md`, `README.md`, `.gitignore`.
- Tooling: no behaviour change. `scripts/skill_lint.py` and
  `scripts/run_snippets.py` default to `.agents/skills`, so `projects/` is not
  linted or executed by the current suite.
- Dependencies: none. No new SDK, dependency or eval check kind.

## Roadmap stage

None. This is a harness and conventions change outside the six staged skill
deliverables; it creates and modifies no skill. It adds no framework, algorithm
or eval infrastructure, claims no stage, and therefore copies no stage
acceptance criteria; the criteria below are local.

## Acceptance criteria

- `projects/README.md` lists the six stage 1 executable cases as pending and no
  project directory exists for a case that has not been run live.
- A reference project exists at `projects/qiskit-workflow/bell-state/`,
  follows the layout, and reproduces its recorded counts.
- After a live run, `git status` shows changes only under `projects/`.
- Lint, snippets and evals are unchanged: 0 errors, 4/4 snippets, 10/10 cases.
- `openspec validate project-evidence --strict` passes.

## Out of scope

- Executing `projects/` in CI, staleness detection, or a new eval check kind.
- A canary script; the rule is documented now and automated in a later change.
- New eval cases, skill content changes, PennyLane or Cirq, and archiving.
