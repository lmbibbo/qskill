# Proposal

## Why

Quantum project framing starts from readiness, baseline and metric, but it has no
explicit step that classifies the challenge into a use-case family. The new
`docs/casos_de_uso_cuantica.md` table supplies that missing level-5 vocabulary
(optimization, prediction and pattern recognition, simulation, dynamics, none).
Without it, the skill can jump to a quantum method for a problem that is not
quantum-shaped, or skip the "none, or not yet" answer that is often correct.

## What Changes

- Add `references/use-case-cards.md` to `quantum-problem-framing` with the five
  use-case categories, "your challenge fits if" prompts, quick tests, examples
  and a short rationale-recording rule.
- Update `quantum-problem-framing/SKILL.md` so classification happens before the
  readiness checklist: record one or more candidate categories, the rationale,
  and treat "None, or not yet" as a valid outcome that returns to the user
  instead of forcing a quantum attempt.
- Add a `problem-framing` spec requirement for use-case classification and its
  scenarios, including the non-quantum outcome.
- Add a recorded-response eval case that checks the classification vocabulary
  and the refusal to force a quantum solution.
- Absorb the untracked `docs/casos_de_uso_cuantica.md` into the skill reference;
  do not keep a duplicate copy in `docs/`.

This change belongs to **Stage 2 — Algorithms and framing**. Stage 2 acceptance
criteria remain: 5/5 algorithm evals green, every algorithm reference has an
executable snippet, and the hub links plus routing evals stay green.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `problem-framing`: adds a use-case classification step before the readiness
  checklist, including the valid "none, or not yet" outcome and the requirement
  to record the candidate category and rationale.

## Impact

- `.agents/skills/quantum-problem-framing/SKILL.md`
- `.agents/skills/quantum-problem-framing/references/use-case-cards.md` (new)
- `openspec/specs/problem-framing/spec.md`
- `evals/cases/quantum-problem-framing/` (new recorded-response case)
- `docs/casos_de_uso_cuantica.md` (absorbed and removed)

Out of scope: framework skills, Qiskit/PennyLane/Cirq code, new dependencies,
hardware execution, and any change to the algorithm-selection or validation
skills.
