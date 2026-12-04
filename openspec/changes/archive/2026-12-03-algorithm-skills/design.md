# Design

## Context

Stage 1 is archived: `.agents/skills/` holds `quantum-project`,
`qiskit-workflow` and `quantum-validation`, and `openspec/specs/` holds
`skill-routing`, `framework-qiskit`, `circuit-validation` and `skill-authoring`.
The suite passes 10/10 evals. The hub still names levels 5–4 as "later stage",
so a request such as an n-queens optimization project gets a correct Qiskit
hand-off but no owner for formulation, baseline or resources.

`scripts/run_snippets.py` executes only fenced Python blocks in `SKILL.md`; it
does not scan `references/`. The Qiskit surface is already pinned as
`qiskit>=2.4,<2.5` and `qiskit-aer>=0.17`. See `proposal.md` for motivation and
`specs/{quantum-algorithms,problem-framing,skill-routing}/spec.md` for
requirements.

## Goals / Non-Goals

**Goals:**

- Two stage skills that own level 5 (framing) and level 4 (algorithm choice),
  with the hub routing to them instead of deferring to a later stage.
- A catalog that selects one algorithm family and states a numerical success
  criterion before code, backed by one executable Qiskit reference per family.
- A framing checklist that produces go/no-go, a classical baseline, a success
  metric and a resource estimate.
- Four algorithm evals with numerical checks and two routing evals for the new
  hand-offs, without changing the existing 10 cases.

**Non-Goals:**

- No PennyLane or Cirq, hardware execution, pulse control, mitigation or
  portability.
- No new dependency, eval check kind or change to `scripts/`, `evals/run.py` or
  `evals/schema.md`.
- No change to `framework-qiskit` or `circuit-validation` requirements; the new
  skills link to them instead of restating them.
- No algorithm-family eval for framing: the roadmap's stage-2 eval set is
  algorithm-only, and framing is covered by `framing-task` and a manual review.

## Decisions

### Skill boundaries

| Skill | Kind | Owns | Delegates |
|---|---|---|---|
| `quantum-algorithms` | stage | family selection, numerical success criterion, references for variational, search, phase estimation, simulation and encodings | Qiskit syntax to `qiskit-workflow`; statistical acceptance to `quantum-validation`; go/no-go and resource budget to `quantum-problem-framing` |
| `quantum-problem-framing` | stage | go/no-go readiness, classical baseline, success metric, resource estimate | algorithm choice to `quantum-algorithms`; API syntax to `qiskit-workflow`; correctness to `quantum-validation` |
| `quantum-project` (modified) | hub | five-level map, lifecycle, routing, hand-off contract | all specialist content |

Cross-links replace duplication. The hub links to both new skills;
`quantum-algorithms` links to `qiskit-workflow` for code, to
`quantum-validation` for statistics and to framing for the baseline;
`quantum-problem-framing` links to `quantum-algorithms` for method selection and
to `qiskit-workflow` for implementation.

### Reference layout

```
quantum-algorithms/
  SKILL.md
  references/variational.md       # VQE, QAOA, ansatz, optimizer, barren plateaus
  references/search.md            # Grover, amplitude amplification, iteration count
  references/phase-estimation.md  # QPE, QFT, inverse QFT
  references/simulation.md        # Trotter, LCU
  references/encodings.md         # Jordan-Wigner, Bravyi-Kitaev, Pauli strings
  scripts/check_env.py
quantum-problem-framing/
  SKILL.md
  references/readiness-checklist.md
  references/resource-estimation.md
  references/classical-baseline.md
  scripts/check_env.py
```

The selection tree lives in `quantum-algorithms/SKILL.md`: unstructured search →
Grover; eigenvalue, phase or period → QPE/QFT; ground state → VQE for NISQ or
QPE for fault-tolerant; dynamics → Trotter/LCU; combinatorial optimization →
QAOA if a QUBO/Ising encoding fits, otherwise state that no family fits. The
catalog names the classical baseline and the numerical criterion for each family.

Each reference carries one executable Qiskit snippet. Because the snippet runner
does not scan references, the same snippet is the recorded response of its eval
case, so `snippet_runs` executes it.

### Frontmatter descriptions

Exact blocks to use (both are 60–500 characters and share fewer than four
significant keywords with any existing or new skill):

```yaml
# quantum-algorithms
name: Quantum Algorithms
description: >
  Use when selecting a quantum algorithm family or its mathematical ingredients:
  variational optimization such as VQE and QAOA, search and amplitude
  amplification with Grover, phase estimation and the QFT, Hamiltonian
  simulation, and qubit encodings. States a measurable accuracy criterion
  before coding.
license: MIT

# quantum-problem-framing
name: Quantum Problem Framing
description: >
  Use when deciding whether a problem is worth a quantum attempt: go/no-go
  readiness, classical baseline and target metric, and a resource budget
  covering width, depth, shots and runtime.
license: MIT
```

The first shares only `use` and `quantum` with the second, and only `use`
(plus `quantum` for the hub) with the stage 1 skills. The linter normalises
`Quantum Algorithms` and `Quantum Problem Framing` against their directories.

### Eval plan

All cases are inline `response` YAML. The four algorithm cases live under
`evals/cases/quantum-algorithms/`; the two routing cases live under
`evals/cases/quantum-project/` because the `skill` field must match the
directory.

| Case id | Skill | Checks assert | Execution |
|---|---|---|---|
| `vqe-h2` | quantum-algorithms | a VQE/ansatz response reports energy near -1.137 Ha within 0.05 | `numeric_close` + `snippet_runs` |
| `grover-3-qubit` | quantum-algorithms | the marked item has probability above 0.9 | `numeric_close` + `snippet_runs` |
| `qft-inverse` | quantum-algorithms | `QFT` followed by its inverse gives fidelity 1.0 | `numeric_close` + `snippet_runs` |
| `encoding-jw` | quantum-algorithms | the four-qubit Jordan-Wigner Pauli strings are present and the encoded operator equals the expected one | `required_patterns` + `snippet_runs` |
| `algorithm-task` | quantum-project | routes to `quantum-algorithms`, carries the problem and baseline, contains no API code | patterns only |
| `framing-task` | quantum-project | routes to `quantum-problem-framing`, returns go/no-go, baseline, metric and resource estimate, contains no API code | patterns only |

Numeric extraction uses explicit patterns, not the first number in the response:

- `vqe-h2`: `energy\s*=\s*(-?\d+\.\d+)`, target `-1.137`, tolerance `0.05`.
- `grover-3-qubit`: `probability\s*=\s*([0-9.]+)`, target `0.945`,
  tolerance `0.04` (the window stays above 0.9).
- `qft-inverse`: `fidelity\s*=\s*([0-9.]+)`, target `1.0`, tolerance `0.01`.
- `encoding-jw`: required Pauli strings plus an in-snippet equality assertion.

The VQE case uses a one-parameter ansatz and a deterministic grid search so it
does not add an optimizer dependency. The Grover and QFT cases read exact
`Statevector` probabilities, so they are deterministic and need no shots.

Pass threshold: **4/4 algorithm cases and 2/2 new routing cases green**, the
existing 10 cases stay green (16/16 total), 100% of `SKILL.md` snippets execute,
and lint reports 0 errors for the two new skills with no new
`trigger-collision` warning among the quantum skills.

### Dependencies and pins

No dependency is added. Executable snippets use the existing
`qiskit>=2.4,<2.5` range with `Statevector`, `SparsePauliOp` and
`QuantumCircuit`. The upper bound stays because an unreviewed 2.5 change could
invalidate snippets; the lower bound is the current 2.x line with V2
primitives. No network, credentials or hardware job is introduced.

### Alternative split considered

- **One combined `quantum-methods` skill (framing + algorithms)** — rejected:
  go/no-go and baseline work has a different trigger vocabulary from VQE, Grover
  and QFT, and the roadmap already separates them into two deliverables.
- **A third skill `quantum-optimization` just for n-queens and QAOA** — deferred:
  the catalog covers optimization under the variational family; adding a third
  skill now would create a trigger collision before any is measured.
- **Keep framing inside `quantum-project`** — rejected: the hub owns routing and
  the hand-off contract, not a readiness checklist or a resource table. Stage 1
  explicitly names levels 5–4 and routes them rather than teaching them.

The two-skill split wins because each owns one kind of decision, the hub has a
distinct owner to name for each level, and the new routing cases can observe
both hand-offs.

## Risks / Trade-offs

- **Trigger collision between the new skills and validation** → measure with
  `skill_lint.py`; if four keywords overlap, adjust the descriptions, never the
  linter or the threshold.
- **Framing has no numeric eval** → `framing-task` checks the routing and the
  required sections; the readiness checklist is reviewed manually in the task
  list. If the recorded response drifts, tighten its patterns rather than add a
  new check kind.
- **Reference snippets are outside `run_snippets.py`** → each reference snippet
  is the eval response for its case, so `snippet_runs` exercises it; the task
  list verifies all four cases.
- **VQE needs an optimizer** → avoid the dependency with a one-parameter ansatz
  and a deterministic grid search; state the limitation in `variational.md`.
- **Numeric extraction fragility** → every numeric case uses an explicit regex
  and a named value, not the first number in the text.
- **The hub becomes a second source of algorithm detail** → hub scenarios forbid
  API and algorithm detail; the hub links to the new skills instead.
- **`quantum-algorithms` drifts into Qiskit syntax** → the prose stays
  SDK-neutral and links to `qiskit-workflow`; only the reference snippets carry
  Qiskit calls, and they are executed by the evals.
