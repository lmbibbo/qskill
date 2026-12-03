# Tasks

## 1. Evidence folder and index

- [x] 1.1 Create `projects/README.md` with the path convention
  (`projects/<skill-id>/<case-id>/`), the evidence contract (README
  frontmatter fields, `results/metadata.json` with seed, shots and resolved
  SDK version, exact pins, no `uv.lock`), a link to
  `quantum-project/references/project-layout.md`, and an index table with the
  six executable stage 1 cases marked `pending`. Verify that the table lists
  exactly `bell-state`, `sampler-v2`, `transpile-line`, `bell-distribution`,
  `ghz-state` and `seed-reproducibility`, and no routing case or
  `reject-old-api`.
- [x] 1.2 **Manual (live agent session):** run the `qiskit-workflow/bell-state`
  case live and create `projects/qiskit-workflow/bell-state/` with `src/`,
  `tests/`, `notebooks/`, `results/`, a `pyproject.toml` pinned to Qiskit
  2.4.x and a `README.md` carrying the evidence frontmatter. Verify that
  `results/metadata.json` records the seed, 1024 shots and the Qiskit version,
  and that rerunning the project reproduces counts of roughly 512/512 within
  the tolerance used by the recorded response.
- [x] 1.3 Change the `bell-state` row in `projects/README.md` from `pending` to
  `green` with the run date. Verify that the index and the directories on disk
  agree: every `green` row has a directory and every directory has a row.

## 2. Conventions, ignore rules and documentation

- [x] 2.1 Add a "Project evidence" section to `docs/conventions.md` covering the
  path convention, which cases qualify, writes only under `projects/`, drafts
  under `.qskill-tmp/`, the canary rule (any other path in `git status` is a
  leak) and the fact that projects are not linted or executed. Verify that the
  section names the six cases and the leak rule, and that it does not restate
  the project layout.
- [x] 2.2 Update the repository layout and validation sections of `README.md` to
  mention `projects/` and state that it is evidence, not a suite input. Verify
  that the documented commands still match the repository and exit 0.
- [x] 2.3 Add `projects/**/uv.lock` to `.gitignore` and confirm the existing
  patterns already ignore `.venv/`, `__pycache__/`, `*.egg-info/`,
  `.pytest_cache/` and `.env` inside a project. Verify with
  `git check-ignore -v` that a project `uv.lock` is ignored and that a tracked
  project source file is not.

## 3. Integration checks

- [x] 3.1 Run lint, snippets and evals with default paths and confirm the
  numbers are unchanged: 0 lint errors, 4/4 snippets, 10/10 cases, exit 0.
  Verify that no output line mentions a file under `projects/`.
- [x] 3.2 **Manual:** after the live run, check `git status --porcelain` and
  confirm every changed path is under `projects/`. Create a temporary file at
  the repository root, confirm it appears in `git status`, then delete it.
  Verify the tree is clean again afterwards.
- [x] 3.3 Run `openspec validate project-evidence --strict` and verify it
  reports the change as valid with no warnings.

## Workflow follow-up

- Archive the change with `openspec-archive-change` once review is satisfied;
  the delta merges into `skill-authoring` and the main spec gains the five
  requirements.
- Verify `openspec list` shows no active changes and `openspec show
  skill-authoring --type spec` includes the project-evidence requirement.
- Later change, not this one: script the canary and project execution in the
  stage 5 `scripts/ci.py`.
