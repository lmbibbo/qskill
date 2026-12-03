# Proposal

## Why

Stage 0 proved the harness — linter, snippet runner and eval runner — but not the
skill format itself: the repository still has zero quantum skills and zero eval
cases, so nothing has shown that a `SKILL.md` can route a request, carry
executable Qiskit code and steer validation. Stage 1 is the vertical slice that
answers that before the suite grows to ten skills.

## What Changes

- Create three skills under `.agents/skills/`:
  - `quantum-project` — hub: lifecycle, five-level abstraction map, decision
    tree, delegation table.
  - `qiskit-workflow` — framework: Qiskit 2.4–2.5 build → transpile → execute →
    measure path.
  - `quantum-validation` — stage: how to prove a circuit or result is correct.
- Each skill ships a `SKILL.md` (≤ 500 lines), `references/` files and a
  `scripts/check_env.py` that reports the SDK surface it needs.
- Add 10 eval cases in `evals/cases/`: 3 routing, 4 `qiskit-workflow`, 3
  `quantum-validation`.
- No changes to `scripts/`, `evals/run.py`, `evals/schema.md` or the dependency
  set; Stage 1 consumes the Stage 0 harness as built.

## Capabilities

### New Capabilities

- `skill-routing`: the hub recognises a quantum request, places it on the
  five-level abstraction stack and the project lifecycle, routes to exactly one
  specialist skill and hands off with the context that skill needs.
- `framework-qiskit`: Qiskit 2.4–2.5 syntax and idioms — imports, circuits,
  transpilation, primitives (`StatevectorSampler`/`SamplerV2`,
  `EstimatorV2`), `qiskit-aer` simulation, measurement — with removed 1.x APIs
  rejected.
- `circuit-validation`: strategy for checking a circuit or its results —
  simulation modes, deterministic tests, shot statistics and uncertainty —
  independent of any single SDK.

### Modified Capabilities

None. `skill-authoring` already covers how skills are authored and validated;
Stage 1 only produces content that satisfies it.

## Impact

- New directories: `.agents/skills/quantum-project/`,
  `.agents/skills/qiskit-workflow/`, `.agents/skills/quantum-validation/`.
- New eval cases under `evals/cases/{routing,qiskit-workflow,quantum-validation}/`.
- Subsequent implementations update the stage status in `docs/roadmap.md`.
- Dependencies: none added. The existing `qiskit` extra (`qiskit>=2.4,<2.5`,
  `qiskit-aer>=0.17`) is the target surface.
- Out of scope for this stage: PennyLane, Cirq, algorithm selection and
  problem-framing methods (levels 5–4 are named and routed, not taught),
  hardware execution (level 1 is named and routed, not taught), error
  mitigation, portability, CI aggregation, install and version-matrix docs, and
  any new eval check kind. No network, credentials or real hardware jobs.

## Acceptance Criteria (roadmap Stage 1)

- ≥ 80 % of evals green (8/10).
- 100 % of snippets execute in a clean virtual environment.
- Lint reports no warnings for the three new skills; the documented
  `openspec-*` trigger-collision warnings remain the only pre-existing
  exceptions.
- A human reads the three `SKILL.md` files, places a sample request on the
  five-level abstraction map and can follow the flow without asking a question.
