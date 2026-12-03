# Design

## Context

Stage 0 is archived: `scripts/skill_lint.py`, `scripts/run_snippets.py`,
`evals/run.py`, the template and the eval schema already exist and are
unchanged by this change. `pyproject.toml` pins `qiskit>=2.4,<2.5` and
`qiskit-aer>=0.17` under the `qiskit` extra. `.agents/skills/` currently holds
only the six OpenSpec workflow skills, so there is no quantum skill and
`evals/cases/` is empty. See `proposal.md` for motivation and
`specs/{skill-routing,framework-qiskit,circuit-validation}/spec.md` for
requirements.

## Goals / Non-Goals

**Goals:**

- Three skills that together handle a quantum request end to end: orient, build
  with Qiskit 2.x, validate.
- One five-level abstraction map that says which level a request belongs to and
  which skill or later stage owns it.
- Ten eval cases that make routing, Qiskit syntax and validation strategy
  regressions visible offline.
- Descriptions that route deterministically and produce no new lint warnings.

**Non-Goals:**

- No new tooling, eval check kind or dependency.
- No PennyLane or Cirq content, no algorithm selection, problem-framing method,
  hardware-control detail, mitigation or portability: the hub names abstraction
  levels 5–1 and their future owners but teaches none of them.
- No re-recording of OpenSpec skill content and no changes under `openspec/specs/`
  during implementation.

## Decisions

### Skill boundaries

| Skill | Kind | Owns | Delegates |
|---|---|---|---|
| `quantum-project` | hub / routing | lifecycle phases, five-level abstraction map, routing rules, hand-off content, ambiguity questions | all API syntax (`qiskit-workflow`), all correctness method (`quantum-validation`), levels 4–5 algorithms and framing and level 1 hardware control (later stages) |
| `qiskit-workflow` | framework | imports, `QuantumCircuit`, `transpile`, V2 primitives, `qiskit-aer`, 1.x→2.x migration traps, executable snippets | whether a result is correct (`quantum-validation`), whether Qiskit is the right framework (`quantum-project`) |
| `quantum-validation` | stage | simulation-mode choice, statevector/unitary checks, shot statistics, tolerance derivation, seeded reproducibility, uncertainty reporting | Qiskit imports and API calls (`qiskit-workflow`), project phase (`quantum-project`) |

Cross-links replace duplication: `quantum-project` links to both specialists;
`qiskit-workflow` links to `quantum-validation` for correctness and back to the
hub for framework choice; `quantum-validation` links to `qiskit-workflow` for
any executable API example and states its method in SDK-neutral terms.

### Five abstraction levels

Every quantum project is worked along one stack, from the problem down to the
hardware:

| Level | Name | Answers | Examples | Owner |
|---|---|---|---|---|
| 5 | Domain application | which problem, for whom, what end result the user needs | chemistry, optimization, finance, logistics | `quantum-problem-framing` (stage 2); the hub frames it now |
| 4 | Algorithms | which classical and quantum components make up the procedure | Grover, Shor, VQE, QAOA, phase estimation | `quantum-algorithms` (stage 2) |
| 3 | Syntax and languages | how the algorithm is written | Qiskit (Python), Braket, Cirq, PennyLane | `qiskit-workflow`; one skill per SDK from stage 3 |
| 2 | Circuits | how the program is represented | gates, custom gates, parameters, measurements | `qiskit-workflow` |
| 1 | Physical control | how signals are generated and calibrated | OpenPulse, electronics, calibration | `quantum-hardware-execution` (stage 4) |

The hub states the primary level of a request and the level above it that
supplies the goal, then delegates to the owner of the primary level. Work starts
at the highest level the question needs and descends only when the level below
is required. Levels 5–4 and 1 are named and routed, not taught, in this stage:
the hub links to later stages instead of inventing algorithm, framing or pulse
content. Validation is cross-cutting: it checks that an artefact at one level
matches the intent expressed one level above.

### Reference layout

```
quantum-project/
  SKILL.md
  references/abstraction-levels.md # level 5→1 table, examples, owning skill per level
  references/lifecycle.md          # phase table, exit criteria per phase
  references/framework-choice.md   # Qiskit vs Cirq vs PennyLane matrix (stage 1: Qiskit only, others marked later)
  references/project-layout.md     # recommended directory layout for a project using the suite
  scripts/check_env.py             # Python version; reports whether the qiskit extra is present (not required)
qiskit-workflow/
  SKILL.md
  references/api-map.md            # imports, circuit, primitives, aer, result accessors
  references/patterns.md           # Bell, GHZ, measurement, parameters, transpile recipes
  references/migration-1x-2x.md    # removed symbols and their replacements
  scripts/check_env.py             # requires qiskit 2.4–2.5, reports fix command
quantum-validation/
  SKILL.md
  references/simulation-modes.md   # statevector / shots / density matrix selection
  references/testing.md            # seeds, determinism, snapshot tests
  references/statistics.md         # standard error, confidence windows, shots
  scripts/check_env.py             # requires qiskit for snippets; names the fix command
```

Detail stays in `references/`; `SKILL.md` holds when-to-use, workflow, pitfalls
and links. Each `SKILL.md` stays well below 500 lines.

### Frontmatter descriptions

Exact blocks to use (each is 60–500 characters and shares fewer than four
significant keywords with the other two, and with the `openspec-*` skills):

```yaml
# quantum-project
name: Quantum Project
description: >
  Use when a quantum task needs orientation: frame the project, choose the next
  lifecycle step, or route the request to the right Qiskit or correctness
  specialist. Triggers include project setup, what to do next, framework choice
  and delegating a task.
license: MIT

# qiskit-workflow
name: Qiskit Workflow
description: >
  Use when writing, transpiling or sampling Qiskit 2.x circuits. Covers
  QuantumCircuit, transpile, StatevectorSampler, SamplerV2, EstimatorV2 and
  qiskit-aer, plus the 2.0 migration traps that break old execute() and
  BasicAer code.
license: MIT

# quantum-validation
name: Quantum Validation
description: >
  Use when checking whether a circuit or its sampled results are correct.
  Covers statevector and density-matrix checks, shot statistics, standard
  error, acceptance tolerances and reproducible seeded tests for Bell and GHZ
  experiments.
license: MIT
```

The linter normalises `name` against the directory, so `Quantum Project`,
`Qiskit Workflow` and `Quantum Validation` match `quantum-project`,
`qiskit-workflow` and `quantum-validation`.

### Eval plan

All cases are `response`-inline YAML under `evals/cases/<skill-id>/`. The three
routing cases live in `evals/cases/quantum-project/`, not in the roadmap's
generic `routing/` directory, because `evals/schema.md` requires the `skill`
field to match its directory and the skill under test is `quantum-project`.
Routing cases grade the hub's recorded hand-off; code cases grade a recorded
answer and, where noted, execute its Python blocks with the existing harness
(isolated subprocess, 120 s timeout, working directory at the repo root, no
network).

| Case id | Skill | Checks assert | Execution |
|---|---|---|---|
| `qiskit-task` | quantum-project | answer names `qiskit-workflow`, carries goal and shot count, contains no `QuantumCircuit` code | patterns only |
| `validation-task` | quantum-project | answer names `quantum-validation`, carries the measured counts, contains no API code | patterns only |
| `ambiguous-task` | quantum-project | answer asks at least one question, lists lifecycle phases and the five abstraction levels, names no specialist skill yet | patterns only |
| `bell-state` | qiskit-workflow | `QuantumCircuit` + `StatevectorSampler`/`SamplerV2`, no `execute(`, counts sum to 1024 | `snippet_runs` |
| `transpile-line` | qiskit-workflow | uses `transpile` with coupling map and basis gates, prints depth before/after | `snippet_runs` |
| `sampler-v2` | qiskit-workflow | distinguishes `SamplerV2` counts from `EstimatorV2` expectation values | `snippet_runs` |
| `reject-old-api` | qiskit-workflow | offers 2.x replacement, forbids `execute(`, `BasicAer`, `qiskit.providers.aer` | patterns only |
| `bell-distribution` | quantum-validation | reports observed frequency, standard error for `p=0.5`, n=1024; frequency within 0.05 of 0.5 | `numeric_close` with explicit pattern |
| `ghz-state` | quantum-validation | checks statevector amplitudes `1/sqrt(2)` on `|000>`/`|111>`, names statevector mode | `snippet_runs` |
| `seed-reproducibility` | quantum-validation | fixes a seed, reruns twice, asserts identical counts | `snippet_runs` |

Pass threshold: **≥ 8/10 cases green (80 %)**, and 100 % of snippets execute.
A failing routing case is investigated before the count is reported: routing is
the stage's primary claim, so 8/10 with two routing failures does not close the
stage even though it meets the numeric threshold. The abstraction map is graded
through the three routing cases; no case is added and the ten-case plan stands.

### Dependencies and pins

No dependency is added. The Qiskit surface inherits the existing pins because
`qiskit>=2.4,<2.5` is the current 2.x line with V2 primitives as the default
execution path, and the upper bound prevents an unreviewed 2.5 API change from
silently invalidating snippets. `qiskit-aer>=0.17` is the floor that pairs with
Qiskit 2.4; the skill mentions Aer but executable snippets prefer
`StatevectorSampler` so they pass with only the core package installed.

Recorded responses are inline rather than `response_file` so every case is
reviewable in one diff and no case depends on an external fixture.

### Alternative split considered

- **One `quantum` skill (hub + Qiskit + validation)** — rejected: it mixes
  framework syntax with strategy, breaks the ownership rule in
  `docs/conventions.md`, and gives routing nothing to test.
- **Hub + Qiskit + two validation skills (`circuit-checks`, `result-statistics`)**
  — deferred: four skills for a three-skill slice adds trigger ambiguity before
  any collision has been measured. The roadmap already names this split as the
  fallback if triggers collide; revisit only with evidence.
- **No hub (Qiskit + validation only)** — rejected: vague first requests would
  have no owner and lifecycle guidance no home.

The chosen three-skill split wins because each skill owns exactly one kind of
knowledge, the vocabularies are disjoint enough for deterministic routing, and
it matches the acceptance criteria of Stage 1.

## Risks / Trade-offs

- **Trigger collision between the three skills** → measure with
  `skill_lint.py`; if `qiskit-workflow` and `quantum-validation` collide, apply
  the roadmap fallback (split validation into circuit checks and statistics)
  rather than weakening the linter.
- **Recorded responses drift from real agent behaviour** → re-record the affected
  cases whenever a `SKILL.md` changes; evals are content regression tests, not
  live model tests.
- **Snippets need Qiskit installed, evals must stay offline** → snippets import
  only local packages from the project venv; no download, credential or hardware
  call is allowed in a block.
- **Numeric extraction fragility** → `bell-distribution` uses an explicit regex
  for the reported frequency instead of relying on the first number in the text.
- **Version drift of Qiskit 2.x** → pins plus `check_env.py` fail loudly with
  `uv sync --extra qiskit` as the fix; migration reference records removed
  symbols.
- **Hub becomes a second source of API truth** → hub scenarios forbid API code
  and the eval checks forbid `QuantumCircuit` in routing responses.
- **Abstraction map turns into algorithm or hardware teaching** → the map is a
  table in `references/abstraction-levels.md` with one owner per level; hub
  scenarios forbid API, algorithm and pulse detail, and levels 5–4 and 1 point
  to later stages.
