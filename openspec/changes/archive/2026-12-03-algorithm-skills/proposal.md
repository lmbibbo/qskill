# Proposal

## Why

Stage 1 routes quantum requests but stops at levels 4–5: algorithm choice and
project framing are named as "later stage" and no skill owns them. A request such
as "create an n-queens optimization project" is correctly handed to Qiskit for
code, but nobody decides the formulation, the classical baseline or the resource
budget. Stage 2 closes that gap before the suite adds more frameworks.

## What Changes

This is **Stage 2 — Algoritmos y framing** from `docs/roadmap.md`.

- Create `.agents/skills/quantum-algorithms/`: a catalog and selection tree for
  variational optimization, search and amplitude amplification, phase estimation
  and QFT, Hamiltonian simulation and qubit encodings, with one reference per
  family, numerical success criteria and an executable Qiskit snippet per
  reference.
- Create `.agents/skills/quantum-problem-framing/`: go/no-go readiness checklist,
  classical-baseline method and resource estimation.
- Modify `.agents/skills/quantum-project/` so level 5 routes to
  `quantum-problem-framing` and level 4 to `quantum-algorithms`; the hand-off
  contract and the five-level map stay.
- Add four algorithm eval cases under `evals/cases/quantum-algorithms/`:
  `vqe-h2`, `grover-3-qubit`, `qft-inverse`, `encoding-jw`.
- Add two routing eval cases under `evals/cases/quantum-project/`:
  `algorithm-task` and `framing-task`, so the new hand-offs are observable.
- No changes to `scripts/`, `evals/run.py`, `evals/schema.md` or dependency pins.

## Capabilities

### New Capabilities

- `quantum-algorithms`: chooses the algorithm family for a problem, explains the
  trade-off and states a numerical success criterion before code; it delegates
  SDK syntax to `qiskit-workflow` and statistical acceptance to
  `quantum-validation`.
- `problem-framing`: decides whether a problem is worth a quantum attempt, fixes
  the classical baseline, success metric and resource budget before
  implementation.

### Modified Capabilities

- `skill-routing`: the hub now routes level 5 requests to
  `quantum-problem-framing` and level 4 requests to `quantum-algorithms` instead
  of deferring them to "later stage"; the hand-off contract is unchanged.

## Impact

- New skill directories `.agents/skills/quantum-algorithms/` and
  `.agents/skills/quantum-problem-framing/`, each with `SKILL.md`,
  `references/` and `scripts/check_env.py`.
- New eval cases under `evals/cases/quantum-algorithms/` and
  `evals/cases/quantum-project/`.
- Updated hub `SKILL.md`, `references/abstraction-levels.md` and
  `references/lifecycle.md`.
- Dependencies: none added; executable snippets use the existing
  `qiskit>=2.4,<2.5` and `qiskit-aer>=0.17` pins. No network, credentials or
  hardware jobs.
- Out of scope: PennyLane and Cirq (stage 3), hardware execution and pulse
  control (stage 4), error mitigation and portability (stage 5), new eval check
  kinds, and changes to `framework-qiskit` or `circuit-validation` requirements.

## Acceptance Criteria (roadmap Stage 2)

- 4/4 algorithm evals green.
- Every algorithm reference has at least one executable snippet.
- The hub links to these skills and the routing evals stay green.
