# Design

## Context

See `proposal.md` — Why. `quantum-problem-framing` currently owns level 5 but
has no vocabulary for classifying the challenge before the readiness checklist.
The source table in `docs/casos_de_uso_cuantica.md` defines five categories and
quick tests. It is untracked and written partly in Spanish headings, while skill
content must be English.

## Goals / Non-Goals

**Goals:**

- Add a reusable, English-language reference for the five use-case categories.
- Make classification an explicit first step of the framing workflow.
- Preserve the existing level-5 boundary: framing records evidence, does not
  choose the algorithm or SDK.
- Verify the behavior with a recorded-response eval case.

**Non-Goals:**

- No new skill, framework code, dependency, or algorithm-selection change.
- No OQI program integration or scoring workflow.
- No change to the hub, algorithm, framework, or validation skills.

## Decisions

### Reference inside `quantum-problem-framing`

Add `.agents/skills/quantum-problem-framing/references/use-case-cards.md` with
the categories **Optimization**, **Prediction and Pattern Recognition**,
**Simulation**, **Dynamics**, and **None, or not yet**. Each card keeps the
source's "what it solves", "your challenge fits if", example, and quick test,
adapted to the second person and translated where needed.

A standalone `use-case-classification` skill was rejected: classification is a
level-5 framing decision, so a separate skill would split one owner into two and
add a routing hop. The hub already routes domain challenges to
`quantum-problem-framing`.

### Classification first, rationale recorded

The workflow in `quantum-problem-framing/SKILL.md` starts with classification:
state one or more matching cards, record the rationale, and treat
"None, or not yet" as a valid result. Multiple cards are allowed; they narrow
the framing question rather than force a choice. The readiness checklist,
baseline, metric and budget follow unchanged.

The category is framing evidence, not an algorithm choice. The hand-off to
`quantum-algorithms` continues to carry the goal, baseline, metric and budget;
the category is recorded alongside them.

### Source document absorbed, not duplicated

The content of `docs/casos_de_uso_cuantica.md` moves into the skill reference
and the untracked `docs/` file is removed. Keeping both would create two copies
that can drift. OQI-specific closing assessment wording is omitted because the
repo has no OQI integration or spec for it.

### Eval plan

New case `evals/cases/quantum-problem-framing/framing-use-case.yaml`
(`id: framing-use-case`, `skill: quantum-problem-framing`) with a recorded
response to a chemistry simulation framing prompt:

- `required_patterns`: classification vocabulary (`Simulation`), rationale or
  candidate wording, `None, or not yet`, `quantum-problem-framing`, `baseline`,
  `metric`, `resource budget|resources`, `quantum-algorithms`.
- `forbidden_patterns`: `QuantumCircuit`, `import qiskit`, `SamplerV2`,
  `StatevectorSampler`, `execute\(`, and a direct algorithm pick such as
  `use VQE|choose VQE`.
- Pass threshold: 100% of checks in the new case, plus every existing eval
  green (`uv run python evals/run.py`).

## Risks / Trade-offs

- [Card wording could be read as selecting an algorithm] → the requirement and
  hand-off explicitly keep classification as framing evidence only.
- [Translation could lose the source's intent] → keep the source's four
  question fields per card and verify each category against the original table.
- [Existing framing eval does not mention classification] → add a dedicated
  case instead of rewriting `framing-task`, so the existing route remains
  regression-tested.
