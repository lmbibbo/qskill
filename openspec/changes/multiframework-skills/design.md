# Design

## Context

See `proposal.md` for motivation. Stage 2 leaves the suite with five quantum
skills, 16 eval cases and Qiskit-only level-3 support. `pyproject.toml` already
declares `pennylane>=0.40` and `cirq>=1.4`; `uv.lock` resolves them to 0.45.1
and 1.7.0. The hub, `framework-choice.md` and `quantum-algorithms` still say
that other frameworks arrive in a later stage.

`quantum-algorithms/references/` already contains executable Qiskit examples,
while `docs/conventions.md` says a stage skill never shows framework-specific
API calls. Stage 3 must keep the examples, make the exception explicit, and add
translation notes without turning the stage skill into a framework guide.

## Goals / Non-Goals

**Goals:**

- Add PennyLane and Cirq as first-class level-3 owners with executable
  references and environment checks.
- Prove Bell and GHZ equivalence across Qiskit, PennyLane and Cirq with a
  measured tolerance.
- Update hub routing, the framework matrix and the stage/framework authoring
  rule.
- Keep the existing 16 eval cases green.

**Non-Goals:**

- Hardware execution, error mitigation, QASM portability or provider
  credentials (stage 4).
- Install, version-matrix, CI and release work (stage 5).
- New algorithm families, new eval check kinds, or live project evidence for
  the new executable cases.
- Extending `scripts/run_snippets.py` to scan `references/`; that remains a
  follow-up harness change.

## Decisions

### D1: Keep canonical Qiskit examples in the stage skill

`quantum-algorithms/references/` keeps its Qiskit snippets as canonical
reference implementations. The `SKILL.md` stays SDK-neutral and the framework
skills own syntax guidance. `docs/conventions.md` gains an explicit exception:

> A stage skill may keep canonical executable examples in `references/` when
> they prove the stage's numerical or methodological claim. Its `SKILL.md`
> remains SDK-neutral, and framework-specific syntax guidance stays in the
> owning framework skill.

Alternative: move the examples to `qiskit-workflow`. Rejected because the
algorithm capability already requires executable references, the numeric proof
belongs with the method, and moving it would make the PennyLane/Cirq translation
notes harder to keep honest. The chosen split is also recorded as an added
`skill-authoring` requirement.

### D2: `quantum-validation` owns cross-framework comparison

The framework skills supply one implementation each; `quantum-validation` owns
the comparison, the metric and the tolerance. No new `cross-framework` skill is
created. Alternative: a separate skill for equivalence. Rejected because the
roadmap's final structure has no such skill, and comparison is validation
behavior rather than SDK syntax.

Cross-framework eval cases live in `evals/cases/cross-framework/`. That is a
capability-scoped eval group, not a skill. The `skill-authoring` eval-discovery
requirement is updated to allow it; the runner already groups cases by directory
name.

### D3: Skill boundaries and exact descriptions

`pennylane-workflow` owns QNodes, devices, finite-shot execution, gradients and
autodiff integration. It delegates algorithm choice to `quantum-algorithms`,
statistical acceptance and cross-framework comparison to `quantum-validation`,
and Qiskit or Cirq syntax to their framework skills.

```yaml
name: PennyLane Workflow
description: >
  Use for PennyLane work: differentiable programs, QNodes, devices, finite-shot
  execution, gradients and autodiff with NumPy, PyTorch or JAX. Covers
  qml.QNode, qml.device, parameter-shift and backpropagation.
license: MIT
```

`cirq-workflow` owns circuits, moments, qubits, simulators, optimizers and
sampling. It delegates algorithm choice and validation the same way, and never
restates PennyLane or Qiskit syntax.

```yaml
name: Cirq Workflow
description: >
  Use for Cirq or Google Quantum AI: Circuit and Moment construction,
  simulators, optimizers, and bitstring sampling. Covers cirq.Circuit,
  cirq.Simulator, cirq.optimize_for_target_gateset and reproducible seeds.
license: MIT
```

The descriptions avoid the shared vocabulary that would trigger a lint
collision with `qiskit-workflow`; the exact text is verified by the linter.

### D4: Pin the framework ranges

`pyproject.toml` changes to `pennylane>=0.45,<0.46` and `cirq>=1.7,<1.8`.
`uv.lock` already resolves 0.45.1 and 1.7.0, so this records the tested range
rather than introducing a new install. The upper bound follows the Qiskit
2.4–2.5 policy and gives `check_env.py`, the eval cases and the future version
matrix a concrete target. Alternative: keep open lower bounds. Rejected because
an unpinned major/minor can change QNode, device or simulator behavior without a
test change.

### D5: Eval plan

| Case | Group | Assertion | Threshold |
|---|---|---|---|
| `pennylane-bell-state` | `pennylane-workflow` | `qml.QNode`, `qml.device`, `shots=1024`; no Qiskit import; executed counts sum to 1024 | 1/1 |
| `pennylane-vqe-gradient` | `pennylane-workflow` | parameterized QNode, finite gradient from `qml.grad` or a named interface, energy decreases | 1/1 |
| `pennylane-device-shots` | `pennylane-workflow` | `default.qubit`, `shots`, finite-shot uncertainty; executable | 1/1 |
| `cirq-bell-state` | `cirq-workflow` | `cirq.Circuit`, simulator or sampler, 1024 shots; no Qiskit import; executable | 1/1 |
| `cirq-moments-optimize` | `cirq-workflow` | Moment/depth reported before and after an optimizer or gate-set transformation | 1/1 |
| `cirq-simulator-sampling` | `cirq-workflow` | `cirq.Simulator`, `run` or `sample`, fixed seed; executable | 1/1 |
| `equivalent-bell` | `cross-framework` | all three implementations, 4096 shots each, total variation distance from ideal at most 0.05 | 1/1 |
| `equivalent-ghz` | `cross-framework` | three-qubit GHZ, 4096 shots each, total variation distance at most 0.05, per-framework values reported | 1/1 |

Pass threshold: 8/8 new cases and 16/16 existing cases. The cross-framework
cases use the existing `required_patterns`, `forbidden_patterns` and
`snippet_runs` checks; the snippet computes and asserts the distance. No
`distribution_close` check kind is added.

Total variation distance is chosen because it is bounded, easy to explain and
robust to ideal-simulator sampling noise at 4096 shots. Alternative: exact
per-bitstring comparison. Rejected because a single sampling fluctuation would
make the case flaky.

### D6: Alternatives for the change split

One change for both frameworks, as the roadmap requires. Alternative: one
change for PennyLane and another for Cirq. Rejected because the cross-framework
equivalence cases need both skills and the roadmap defines a single stage-3
change. The change still sequences PennyLane first so its API decisions inform
the Cirq and translation work.

## Risks / Trade-offs

- **Trigger collisions among three framework skills** → use the exact
  descriptions above, run the linter, and keep the routing eval cases green.
- **TVD threshold is sensitive to shot count** → use ideal simulators, 4096
  shots and a declared seed policy; if a case is flaky, raise the shot count
  rather than widen the tolerance silently.
- **Reference snippets are outside the default runner** → run each new
  reference snippet explicitly during implementation and record the result; a
  follow-up harness change can extend `run_snippets.py` to `references/`.
- **Version pin is too narrow for a later patch** → `check_env.py` and the
  version matrix make the supported range explicit; widening it requires a
  tested change.
- **Cross-framework eval group is not a skill** → the `skill-authoring` delta
  allows capability-scoped groups; the runner already accepts the directory.
- **Project evidence debt grows by eight executable cases** → keep the index
  rows pending; stage 5 decides whether live projects are a release gate.

## Migration Plan

1. Tighten the PennyLane and Cirq extras and refresh `uv.lock`.
2. Create `pennylane-workflow`, then `cirq-workflow`, with references and
   `check_env.py`.
3. Add the six framework eval cases and the two cross-framework cases.
4. Update the hub, `framework-choice.md`, `abstraction-levels.md`,
   `lifecycle.md` and the algorithm translation notes.
5. Update `docs/conventions.md`, run lint, snippets and evals, then update
   `README.md` and `docs/roadmap.md` before archiving.

Rollback is a normal revert: no runtime service, database or deployed state is
involved.
