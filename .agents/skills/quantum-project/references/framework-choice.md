# Framework choice

Framework choice is a level 3 decision. It is made after the goal (levels 5–4)
is known, and it never changes the validation method.

## Matrix

| Criterion | Qiskit | Cirq | PennyLane |
|---|---|---|---|
| Primary language | Python | Python | Python |
| Circuit model | gate-based | gate-based | gate-based and differentiable |
| Primitives | Sampler and Estimator (V2) | sampler and simulator interfaces | QNode and measurement processes |
| Native hardware | IBM Quantum | Google Quantum AI | multiple providers |
| Differentiable circuits | limited | limited | first-class |
| Stage 1 status | supported | stage 3 | stage 3 |

## Decision rule

1. If the project targets IBM hardware or the user names Qiskit, use Qiskit.
2. If the project needs differentiable circuits or a PyTorch/JAX workflow,
   record PennyLane as the candidate and mark it stage 3.
3. If the project targets Google hardware or the user names Cirq, record Cirq as
   the candidate and mark it stage 3.
4. If there is no constraint, use Qiskit: it is the framework the current
   circuit and validation skills execute against.

Stage 1 implements only the Qiskit column. Naming another framework is a routing
decision, not a promise of support.
