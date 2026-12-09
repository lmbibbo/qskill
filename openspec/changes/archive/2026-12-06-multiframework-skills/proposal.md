# Proposal

## Why

Stages 1–2 cover Qiskit only: a request for PennyLane or Cirq is recorded as
"stage 3" and no skill owns its syntax, gradients or device execution. Stage 3
adds the other two SDKs and proves that the same Bell and GHZ circuits produce
equivalent results across all three.

It also resolves the stage/framework boundary. `quantum-algorithms` already
keeps executable Qiskit examples in its references, while `docs/conventions.md`
says a stage skill never shows framework-specific API calls. This change keeps
those examples, makes the exception explicit, and leaves `SKILL.md` guidance
SDK-neutral.

## What Changes

This is **Stage 3 — Multi-framework** from `docs/roadmap.md`.

- Create `.agents/skills/pennylane-workflow/` with `SKILL.md`, references for
  the API map, patterns and autodiff, and `scripts/check_env.py`.
- Create `.agents/skills/cirq-workflow/` with `SKILL.md`, references for the API
  map, patterns and Cirq-Google, and `scripts/check_env.py`.
- Add eight eval cases: three for PennyLane, three for Cirq, and two
  cross-framework equivalence cases for Bell and GHZ.
- Update the hub and its level-3 routing so named PennyLane and Cirq requests
  reach the new owners instead of a "later stage".
- Update `framework-choice.md` with the validated framework matrix and remove
  the stage-3 deferrals.
- Add translation notes to the `quantum-algorithms` references: keep the Qiskit
  examples, point to the new framework skills for syntax, and do not duplicate
  their API guidance.
- Update `docs/conventions.md` so a stage skill may keep canonical executable
  examples in `references/` while its `SKILL.md` stays SDK-neutral and framework
  skills own syntax guidance.
- Confirm the PennyLane and Cirq version ranges used by the skills and record
  them in `pyproject.toml`.

No eval check kind is added; cross-framework cases assert equivalence inside
their executable snippets.

## Capabilities

### New Capabilities

- `framework-pennylane`: PennyLane syntax, QNodes, devices, gradients, shots and
  autodiff integration.
- `framework-cirq`: Cirq circuits, moments, simulators, optimizers and sampling.
- `cross-framework-equivalence`: the same circuit and distribution across
  Qiskit, PennyLane and Cirq within a stated tolerance.

### Modified Capabilities

- `skill-routing`: level 3 routes named PennyLane and Cirq requests to the new
  framework skills; the hub no longer defers them.
- `quantum-algorithms`: reference examples remain Qiskit, gain translation
  notes, and explicitly defer framework syntax to the framework skills.
- `skill-authoring`: documents that a stage skill may keep canonical executable
  examples in `references/` while its `SKILL.md` remains SDK-neutral.

## Impact

- New skill directories, references, `check_env.py` scripts and eval cases.
- Updated hub files: `quantum-project/SKILL.md`,
  `references/framework-choice.md`, `references/abstraction-levels.md` and
  `references/lifecycle.md`.
- Updated `quantum-algorithms/references/*.md`, `docs/conventions.md`,
  `pyproject.toml`, `README.md` and `docs/roadmap.md` at stage close.
- Dependencies: existing `pennylane` and `cirq` extras, with confirmed ranges.
  No network, credentials or hardware jobs.

**Out of scope:** hardware execution, error mitigation, portability/QASM
(stage 4), release tooling, install and version-matrix docs (stage 5), new
algorithms, new eval check kinds, and live IBM execution.

## Acceptance Criteria (roadmap Stage 3)

- 8/8 new evals green.
- Bell and GHZ distributions equivalent within tolerance across the three
  frameworks.
- Lint reports no trigger collisions among the three framework skills.
- The stage/framework exception is documented and the existing 16 eval cases
  still pass.
