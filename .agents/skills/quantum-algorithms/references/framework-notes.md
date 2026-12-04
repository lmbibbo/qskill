# Framework translation notes

The algorithm family, the numerical criterion and the acceptance tolerance do
not change when the SDK changes. Only the syntax, the execution model and the
way a circuit is represented change. This page records what to carry across;
the syntax itself belongs to the framework skills.

## What stays invariant

- The family decision from the selection tree.
- The numerical success criterion and its tolerance.
- The shot count and the statistical acceptance method.
- The object that is checked: statevector, unitary, probability or Pauli
  operator.

## Family notes

| Family | PennyLane note | Cirq note |
|---|---|---|
| Variational | The QNode is differentiable, so the optimizer can use the framework gradient instead of a finite difference. Keep the same ansatz, optimizer and convergence criterion. See [pennylane-workflow](../../pennylane-workflow/SKILL.md). | Parameters are symbolic until resolved; resolve them before simulation or sampling. Keep the same ansatz and convergence criterion. See [cirq-workflow](../../cirq-workflow/SKILL.md). |
| Search | The oracle and diffusion operator are unchanged; only the measurement process differs. See [pennylane-workflow](../../pennylane-workflow/SKILL.md). | The oracle and diffusion operator are unchanged; the circuit layout adds moments. See [cirq-workflow](../../cirq-workflow/SKILL.md). |
| Phase estimation | The inverse QFT is unchanged as a method; the framework supplies its own inverse-QFT construction. See [pennylane-workflow](../../pennylane-workflow/SKILL.md). | The inverse QFT is unchanged as a method; the framework supplies its own inverse-QFT construction. See [cirq-workflow](../../cirq-workflow/SKILL.md). |
| Simulation | Trotter and LCU steps are unchanged; the framework supplies the exponentiation and evolution primitives. See [pennylane-workflow](../../pennylane-workflow/SKILL.md). | Trotter and LCU steps are unchanged; the framework supplies the exponentiation and evolution primitives. See [cirq-workflow](../../cirq-workflow/SKILL.md). |
| Encodings | The Pauli strings are unchanged; the operator representation differs. See [pennylane-workflow](../../pennylane-workflow/SKILL.md). | The Pauli strings are unchanged; the operator representation differs. See [cirq-workflow](../../cirq-workflow/SKILL.md). |

## Cross-framework comparison

When the user asks whether two frameworks agree, build one implementation per
framework skill and hand the comparison to `quantum-validation`. The tested
Bell and GHZ cases use 4096 shots on ideal simulators and accept a total
variation distance of at most 0.05 from the ideal distribution.

## What not to do

- Do not restate QNode, Circuit or primitive syntax here; link to the framework
  skill instead.
- Do not change the family or the tolerance because the SDK changed.
- Do not compare sampled counts exactly; use a stated statistical tolerance.
