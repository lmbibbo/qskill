# Design

## Context

See `proposal.md` - Why. Stage 1 is implemented and archived pending: 23/23
tasks, 10/10 eval cases green, lint at 0 errors and 4/4 snippets passing. The
current validation model grades a recorded `response`; it never runs a live
agent, so a green suite proves the recorded answer satisfies the checks, not
that a live agent can build a project with the skills.

Two facts constrain the design:

- `.gitignore` already ignores `.venv/`, `__pycache__/`, `*.egg-info/`,
  `.pytest_cache/`, `.ipynb_checkpoints/` and `.env` at any depth, and already
  lists an unused `.qskill-tmp/` scratch entry.
- `scripts/skill_lint.py` and `scripts/run_snippets.py` default to
  `.agents/skills`, and `evals/run.py` defaults to `evals/cases`, so a new
  top-level `projects/` directory is invisible to the current suite.

## Goals / Non-Goals

**Goals:**

- Give every executable eval case a stable, tracked home for the project a live
  run produces.
- Make the project itself evidence: layout, prompt, versions, seed, shots and
  result live next to the code.
- Keep the automated suite's behaviour and numbers unchanged.
- Keep throwaway output out of git while leaving a clean rule for what is a
  leak.

**Non-Goals:**

- No new skill, no skill content change, no new eval case or check kind.
- No execution of `projects/` in CI, no staleness detection, no canary script.
- No `uv.lock` per project, no committed virtualenvs or caches.

## Decisions

### Boundary: what `projects/` owns and delegates

| Owns | Delegates |
|---|---|
| the living artefact of an executable case: code, tests, results and evidence README | the grading contract to `evals/cases/<skill>/<case>.yaml` |
| the mapping case id to stable path | the recommended project structure to `quantum-project/references/project-layout.md` |
| the record of which SDK version and seed produced the result | execution of skills to `.agents/skills/` |
| nothing else | throwaway drafts to `.qskill-tmp/` |

No new skill is introduced, so no `description` frontmatter is added. The hub
remains the only place that states the project layout; `projects/` links to it
instead of restating it.

### Stable path per case

`projects/<skill-id>/<case-id>/`, for example
`projects/qiskit-workflow/bell-state/`. Grouping by skill mirrors
`evals/cases/` and avoids collisions between cases that share an id across
skills. Running the same case again overwrites the same folder, so `git diff`
shows exactly what the agent changed between runs; `git log` is the history of
runs, which is why no timestamped folders are needed. A case that has never
been run live has no directory, only a pending row in the index.

Only cases whose checks are `snippet_runs` or `numeric_close` get a project.
`reject-old-api` and the three routing cases grade wording; they produce an
answer, not a runnable artefact.

### Project content contract

Each project follows `project-layout.md` (`src/`, `tests/`, `notebooks/`,
`results/`) and adds a `README.md` with frontmatter:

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

The body states how to reproduce the run and the observed result.
`results/metadata.json` records seed, shots and resolved SDK version. Dependencies
are pinned exactly in the project's `pyproject.toml`; no `uv.lock` is committed
because the exact pins plus the metadata already make the evidence reproducible
and a lock per project would add hundreds of kilobytes for no extra guarantee.

### Canary rule, automation deferred

During a live run the only allowed write location is `projects/`; drafts go to
the git-ignored `.qskill-tmp/`. So after a live run, every path in
`git status --porcelain` must start with `projects/`, and anything else is a
leak. The rule is documented in `docs/conventions.md` in this change; turning it
into a script belongs with the stage 5 `scripts/ci.py`, so it is out of scope
here.

### Tooling isolation

The suite keeps its default roots. A committed project is therefore not linted,
not executed and not graded; a broken project will not fail the build. That is
deliberate: the project is evidence of a past run, not a second test suite.

### Index

`projects/README.md` is a hand-maintained table of the six stage 1 executable
cases with status `pending` or `green`, the stable path and the skill. A
generator that reads the README frontmatter is possible later and needs no
spec change.

## Eval plan

No case is added or edited. The plan records which existing cases acquire a
project and what still verifies each.

| Case id | Checks | Project? |
|---|---|---|
| `qiskit-task` | patterns | no |
| `validation-task` | patterns | no |
| `ambiguous-task` | patterns | no |
| `bell-state` | `snippet_runs` | yes |
| `transpile-line` | `snippet_runs` | yes |
| `sampler-v2` | `snippet_runs` | yes |
| `reject-old-api` | patterns | no |
| `bell-distribution` | `numeric_close` | yes |
| `ghz-state` | `snippet_runs` | yes |
| `seed-reproducibility` | `snippet_runs` | yes |

Pass threshold for this change: the existing suite stays at 0 lint errors, 4/4
snippets and 10/10 cases, and the reference project
`projects/qiskit-workflow/bell-state/` reproduces 1024 shots with counts within
the tolerance already used by the recorded response. The routing cases remain
the check for routing; no project substitutes for them.

## Alternatives considered

- **Folder per run with a timestamp** - rejected: it accumulates near-duplicate
  trees, makes `git status` noisy by design, and duplicates history that git
  already keeps. A stable path with `git diff` is a stronger drift signal.
- **Flat `projects/<name>/`** - rejected: case ids are only unique within a
  skill, so the skill level prevents collisions and keeps the eval mapping
  obvious.
- **Reuse `examples/`** - rejected only on naming: `projects/` matches the
  domain word the skills use, and no `examples/` convention exists to preserve.
- **Keep everything in the ignored `.qskill-tmp/`** - rejected as the default:
  ignored output dies with the machine and cannot be reviewed in a pull
  request. It stays as the explicit draft area.
- **Execute projects in CI now** - rejected for this change: it is new eval
  infrastructure and needs its own decision about runtime, cost and version
  drift.

## Risks / Trade-offs

- **Committed projects drift when a skill or SDK changes** -> record versions in
  the README and metadata; accept that stale projects are visible rather than
  silent, and add a checker in a later change.
- **Repository growth** -> no per-project lock, no virtualenv, small JSON
  results, notebook outputs worth stripping; the six stage 1 projects are small.
- **A live agent writes a secret or noise into a project** -> `.env` is already
  ignored and every project is reviewed before commit.
- **A project is mistaken for a supported application** -> its README frontmatter
  marks it as evidence of a case and names the skills used.
- **Writes escape `projects/`** -> the canary rule makes the leak explicit in
  review; automation is deferred, not forgotten.

## Migration Plan

Additive. Create `projects/README.md`, document the policy, and add the first
project. Rollback is deleting `projects/` and reverting the doc edits; no
tooling, schema or dependency changes are involved.
