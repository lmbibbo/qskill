---
name: Quantum Algorithms
description: >
  Use when selecting a quantum algorithm family or its mathematical ingredients:
  variational optimization such as VQE and QAOA, search and amplitude
  amplification with Grover, phase estimation and the QFT, Hamiltonian
  simulation, and qubit encodings. States a measurable accuracy criterion
  before coding.
license: MIT
---

# Quantum Algorithms

Stage skill for the level-4 decision: which algorithm family fits a problem, and
what numerical result proves the implementation correct. The prose is
SDK-neutral. Canonical executable Qiskit examples live in the references;
PennyLane and Cirq translation notes point to their framework skills. The
canonical Qiskit syntax stays with `qiskit-workflow` and statistical acceptance
stays with `quantum-validation`.

## When to use

- The user asks which algorithm or family fits a problem.
- The user compares VQE, QAOA, Grover, QPE, QFT, Trotter or LCU.
- A numerical success criterion must be fixed before code is written.
- A fermionic or spin Hamiltonian needs an encoding before simulation.
- An algorithm-level claim must be checked: energy, probability, fidelity or
  Pauli strings.

## Workflow

1. **Restate the problem.** Name the input size, the structure (search,
   eigenvalue, ground state, dynamics, optimization) and the hardware target
   (statevector simulator or shot-based device).
2. **Read the framing outputs.** If `quantum-problem-framing` ran, take the
   goal, classical baseline, success metric and resource budget. If there is no
   baseline, say so and send the request back to framing instead of guessing.
3. **Classify the family** with the selection tree below. If no family fits,
   say that explicitly; do not force a circuit.
4. **State the success criterion** before any implementation: the value, the
   tolerance and the object to check (statevector, unitary, probability, Pauli
   operator).
5. **Open the matching reference.** Each reference states the method, the
   pitfalls and one executable example with its expected output.
6. **Hand off.** Framework syntax goes to the framework skill named by the user
   (`qiskit-workflow`, `pennylane-workflow` or `cirq-workflow`); shot statistics
   and tolerances go to `quantum-validation`; go/no-go and the resource budget
   go to `quantum-problem-framing`.
7. **Report** the family, the reason, the numerical criterion and the check
   that will prove it.

## Selection tree

| Problem structure | Family | Reference |
|---|---|---|
| One marked item among `N` unstructured candidates, counting, amplitude amplification | Search | [search.md](references/search.md) |
| Eigenvalue, phase or period of a unitary; QPE-based chemistry | Phase estimation | [phase-estimation.md](references/phase-estimation.md) |
| Ground state or energy of a small Hamiltonian on a NISQ device | Variational | [variational.md](references/variational.md) |
| Time evolution of a Hamiltonian; dynamics; materials | Simulation | [simulation.md](references/simulation.md) |
| Combinatorial optimization expressible as QUBO or Ising | Variational (QAOA) | [variational.md](references/variational.md) |
| A fermionic or spin Hamiltonian needs a qubit representation | Encodings | [encodings.md](references/encodings.md) |
| None of the above, or no classical baseline exists | No fit: return to framing | [quantum-problem-framing](../quantum-problem-framing/SKILL.md) |

## Numerical success criteria

State the criterion before code. A result without a tolerance is not a result.

| Family | Criterion | Check |
|---|---|---|
| Variational ground state | Energy within the stated tolerance of the reference (the H2 example uses `-1.137` Ha and `0.05` Ha) | Statevector expectation value or estimator expectation value |
| Search | Marked item measured with probability above `0.9` at the stated shot count | Statevector probabilities, then sampled counts |
| Phase estimation / QFT | `QFT` followed by its inverse equals the identity; fidelity `1.0` within `1e-6` | Unitary or statevector |
| Simulation | One Trotter step matches the exact evolution within the stated tolerance; for commuting terms the match is exact | Operator fidelity |
| Encodings | The encoded operator reproduces the expected Pauli strings and matrix elements | `SparsePauliOp` and `Operator` |

## Family summaries

### Variational

VQE and QAOA minimize an expectation value with a parameterized ansatz and a
classical optimizer. Fix the ansatz, the optimizer, the measurement basis and the
barren-plateau risk before running. Prefer a small deterministic ansatz when the
goal is to prove the pipeline rather than to claim a chemistry result.

For a constrained combinatorial problem such as n-queens, QAOA applies only
after the constraints are encoded as a QUBO or Ising Hamiltonian. If no penalty
preserves the valid solutions, state that a constraint-preserving encoding is
required before choosing QAOA. See [variational.md](references/variational.md).

### Search

Grover's algorithm needs an oracle that marks the target and a diffusion
operator. For `N` candidates the optimal iteration count is about
`(pi / 4) * sqrt(N)`. The oracle assumption is part of the answer: state how the
marked state is recognized. See [search.md](references/search.md).

### Phase estimation and QFT

QPE reads the phase of a unitary into a register; the QFT and its inverse are its
core. Verify the QFT by composing it with its inverse and checking the result
against the identity. See
[phase-estimation.md](references/phase-estimation.md).

### Simulation

Trotterization splits the Hamiltonian into terms and applies short evolutions;
LCU combines unitaries with ancillary qubits. State the order, the step size and
the error model. A single Trotter step is exact only when the terms commute. See
[simulation.md](references/simulation.md).

### Encodings

Jordan-Wigner and Bravyi-Kitaev map fermionic modes to qubits; Pauli strings are
the native Hamiltonian representation. The encoding changes the operator, so
verify the encoded Pauli strings before any simulation. See
[encodings.md](references/encodings.md).

## Hand-offs

| Need | Owner |
|---|---|
| Qiskit circuit, transpilation, primitives | `qiskit-workflow` |
| PennyLane QNode, device, gradients | `pennylane-workflow` |
| Cirq circuit, moments, simulators | `cirq-workflow` |
| Cross-framework comparison | `quantum-validation` |
| Shot statistics, standard error, acceptance | `quantum-validation` |
| Go/no-go, classical baseline, resource budget | `quantum-problem-framing` |

## Pitfalls

- Choosing a family before a classical baseline exists; the comparison has no
  meaning without one.
- Claiming quantum advantage without a resource estimate for the chosen family.
- Writing framework syntax into the algorithm decision instead of handing off.
- Sampling when the exact statevector answers the question, or the reverse.
- Forgetting that the encoding changes the Hamiltonian.
- Treating a single Trotter step as exact when the terms do not commute.
- Reporting an energy, probability or fidelity without a tolerance and a check.

## References

- [Variational optimization](references/variational.md)
- [Search and amplitude amplification](references/search.md)
- [Phase estimation and QFT](references/phase-estimation.md)
- [Hamiltonian simulation](references/simulation.md)
- [Qubit encodings](references/encodings.md)
- [Framework translation notes](references/framework-notes.md)
- [Qiskit syntax](../qiskit-workflow/SKILL.md)
- [PennyLane syntax](../pennylane-workflow/SKILL.md)
- [Cirq syntax](../cirq-workflow/SKILL.md)
- [Statistical acceptance](../quantum-validation/SKILL.md)
