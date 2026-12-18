# Spec Delta

## ADDED Requirements

### Requirement: Use-case classification before readiness

The skill SHALL classify a challenge into one or more use-case categories —
Optimization, Prediction and Pattern Recognition, Simulation, Dynamics, or
None, or not yet — before applying the readiness checklist, and SHALL record
the candidate category or categories with a short rationale. It SHALL treat
"None, or not yet" as a valid outcome that returns the request without forcing
a quantum attempt.

#### Scenario: Challenge matches a use-case category
- **WHEN** the user describes choosing conservation corridors within a budget
- **THEN** the skill classifies the challenge as Optimization, records the
  rationale, and proceeds to the readiness checklist and baseline questions
  (eval `framing-use-case`)

#### Scenario: Challenge does not fit a quantum use case
- **WHEN** the user describes a large-data classification problem that classical
  computing already handles well
- **THEN** the skill selects "None, or not yet" as a valid classification,
  explains the classical fit, and does not force a quantum circuit
  (eval `framing-use-case`)

#### Scenario: Challenge matches more than one category
- **WHEN** the user describes a problem that fits both Simulation and Dynamics
- **THEN** the skill records both candidate categories with their rationale
  instead of forcing a single choice
  (eval `framing-use-case`)

### Requirement: Classification does not choose the algorithm

The skill SHALL keep the use-case category as framing evidence only, and SHALL
NOT choose an algorithm family, framework or SDK from it; those decisions
remain with the later lifecycle steps.

#### Scenario: Simulation classification before algorithm choice
- **WHEN** the user frames a chemistry simulation challenge and names no SDK
- **THEN** the skill records Simulation, requires the classical baseline and
  metric, and names `quantum-algorithms` as the next owner without selecting
  VQE or any Qiskit code
  (eval `framing-use-case`)
