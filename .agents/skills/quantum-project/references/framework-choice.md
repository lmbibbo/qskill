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
| Tested range | 2.4–2.5 | 1.7 | 0.45 |
| Status | supported | supported | supported |

## Decision rule

1. If the project targets IBM hardware or the user names Qiskit, use Qiskit
   2.4–2.5.
2. If the project needs differentiable circuits or a PyTorch/JAX workflow, use
   PennyLane 0.45.
3. If the project targets Google hardware or the user names Cirq, use Cirq 1.7.
4. If the user asks for equivalent results across frameworks, build one
   implementation per framework skill and hand the comparison to
   `quantum-validation`; the tested Bell and GHZ cases use 4096 shots and a
   total variation distance of at most 0.05.
5. If there is no constraint, use Qiskit: it is the default target for the
   circuit and validation skills.

All three columns are implemented and tested on ideal simulators. Naming a
framework is a routing decision backed by a tested range, not a promise of
hardware access.
