# Tasks

## 1. Use-case reference

- [ ] 1.1 Create `.agents/skills/quantum-problem-framing/references/use-case-cards.md` with the five categories (Optimization, Prediction and Pattern Recognition, Simulation, Dynamics, None, or not yet), each with what it solves, fit prompt, example and quick test; verify the file exists and follows English skill-content conventions.
- [ ] 1.2 Update `.agents/skills/quantum-problem-framing/SKILL.md` workflow to classify the challenge before the readiness checklist, record the candidate category or categories and rationale, treat "None, or not yet" as valid, and link the new reference; verify `uv run python scripts/skill_lint.py .agents/skills/quantum-problem-framing` and `uv run python scripts/run_snippets.py .agents/skills/quantum-problem-framing` pass.
- [ ] 1.3 Add the classification boundary to the pitfalls and hand-off text in `SKILL.md`: the category is framing evidence only and does not choose an algorithm, framework or SDK; verify the skill linter still reports no errors.

## 2. Eval case

- [ ] 2.1 Add `evals/cases/quantum-problem-framing/framing-use-case.yaml` with a recorded response covering a chemistry Simulation classification, recorded rationale, "None, or not yet" as valid, no forced quantum circuit, and hand-off to `quantum-algorithms` without choosing VQE or Qiskit code; verify `uv run python evals/run.py --skill quantum-problem-framing` passes.
- [ ] 2.2 Run full validation (`uv run python scripts/skill_lint.py`, `uv run python scripts/run_snippets.py`, `uv run python evals/run.py`) and verify all existing cases plus the new case pass.

## 3. Documentation cleanup

- [ ] 3.1 Remove `docs/casos_de_uso_cuantica.md` after its content is absorbed into the skill reference; verify no duplicate copy of the use-case table remains under `docs/` and `git status` shows the intended file changes only.

## Workflow follow-up

- Archive the change after review and full validation pass.
