# qskill

Quantum Computing Programming Skills: a suite of agent skills (`SKILL.md`
packages) that teach a coding agent to build quantum projects across Qiskit,
PennyLane and Cirq.

## Status

Stage 3 is implemented: seven quantum skills ship under `.agents/skills/` —
`quantum-project` (hub, lifecycle and five abstraction levels),
`quantum-problem-framing` (go/no-go, classical baseline and resources),
`quantum-algorithms` (family selection and numerical criteria),
`qiskit-workflow` (Qiskit 2.4–2.5 circuits), `pennylane-workflow` (PennyLane 0.45
QNodes, devices and gradients), `cirq-workflow` (Cirq 1.7 circuits, moments and
simulators) and `quantum-validation` (correctness, statistics and
cross-framework comparison) — with twenty-four eval cases passing offline,
including Bell and GHZ equivalence across all three SDKs. Stages 4–5 remain
planned. See [docs/roadmap.md](docs/roadmap.md) for the staged plan and
[docs/conventions.md](docs/conventions.md) for the rules.

## Requirements

- Python 3.12
- [uv](https://docs.astral.sh/uv/)

## Install

```bash
uv sync --all-extras
```

Extras: `qiskit` (2.4–2.5), `pennylane` (0.45.x), `cirq` (1.7.x) and `dev`
(PyYAML). To work on the tooling only:

```bash
uv sync --extra dev
```

## Repository layout

```
.agents/skills/     skill packages (SKILL.md + references/scripts/assets)
docs/               conventions, template, roadmap
evals/              eval runner, schema, cases, fixtures
projects/           living project evidence from executable eval cases
scripts/            linter, scaffolder, snippet runner
openspec/           change proposals and capability specs
```

## Validate

```bash
uv run python scripts/skill_lint.py            # rules from docs/conventions.md
uv run python scripts/run_snippets.py          # executes every ```python block
uv run python evals/run.py --list              # discovered eval cases
uv run python evals/run.py                     # runs the recorded-response evals
```

`skill_lint.py` exits 1 on errors and 0 with warnings only. `run_snippets.py`
and `run.py` exit 1 when something fails.

`projects/` holds living project evidence from live eval runs. It is not read
by any of these commands, so a committed project that breaks will not fail the
suite; see [projects/README.md](projects/README.md).

The full stage 0 validation checklist, including a single copy-paste script that
runs every check, is in
[docs/validation-stage-0.md](docs/validation-stage-0.md).

## Add a skill

```bash
# 1. scaffold from docs/skill-template
uv run python scripts/new_skill.py quantum-project

# 2. replace the placeholder description with 60-500 characters that say
#    when the agent should load it, then write the workflow body

# 3. add detail under references/ (api-map.md, patterns.md, migration.md)

# 4. validate
uv run python scripts/skill_lint.py .agents/skills/quantum-project
uv run python scripts/run_snippets.py .agents/skills/quantum-project
```

A skill is ready when the linter reports no errors, every Python block executes,
and its eval cases pass. Eval cases go in
`evals/cases/<skill-or-capability-id>/`; see [evals/schema.md](evals/schema.md).

## Self-tests

The tooling is verified with fixtures under `evals/fixtures/`:

```bash
uv run python scripts/skill_lint.py evals/fixtures/lint/bad-frontmatter   # exit 1
uv run python scripts/skill_lint.py evals/fixtures/lint/collision         # exit 0 + warning
uv run python scripts/run_snippets.py evals/fixtures/snippets/broken      # exit 1
uv run python scripts/run_snippets.py evals/fixtures/snippets/skip        # exit 0
uv run python evals/run.py --cases evals/fixtures/evals/pass              # exit 0
uv run python evals/run.py --cases evals/fixtures/evals/fail              # exit 1
```

## Planning

Work is planned with OpenSpec:

```bash
openspec list
openspec list --specs
```
