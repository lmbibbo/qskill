# problem-framing Specification

## Purpose

Decides whether a problem is worth a quantum attempt and fixes the goal,
classical baseline, success metric and resource budget before implementation, so
a project starts from a justified target rather than from a circuit.

## Requirements

### Requirement: Go/no-go readiness

The skill SHALL apply a readiness checklist — problem size and structure,
classical baseline, expected advantage, data and simulator availability — and
SHALL return go, no-go or conditional with the missing evidence named.

#### Scenario: Small optimization project
- **WHEN** the user asks to frame an n-queens optimization project
- **THEN** the skill returns a conditional go, names the missing baseline and
  resource evidence, and does not write circuit code (eval `framing-task`)

#### Scenario: No classical baseline
- **WHEN** the user cannot name a classical method or its performance
- **THEN** the skill returns no-go until a baseline is defined, and states what
  evidence would change the verdict (eval `framing-task`)

### Requirement: Classical baseline and success metric

The skill SHALL name a classical baseline, its measured performance and a
success metric before any implementation, and SHALL state that a quantum result
must be compared against that baseline.

#### Scenario: Baseline for n-queens
- **WHEN** the user frames an n-queens project
- **THEN** the skill names backtracking or constraint programming as the
  baseline and defines valid-solution rate and time-to-solution as the metric
  (eval `framing-task`)

### Requirement: Resource estimate

The skill SHALL estimate qubits, circuit depth, shots and runtime from the
proposed encoding and algorithm, and SHALL state the assumptions behind each
number.

#### Scenario: Resource budget
- **WHEN** the user has a framed problem and an algorithm family
- **THEN** the skill reports a qubit, depth, shot and runtime estimate with its
  assumptions, and flags when the estimate exceeds the simulator or hardware
  budget (eval `framing-task`)

### Requirement: Hand-off to algorithm selection

The skill SHALL pass the framed problem — goal, baseline, metric and resource
budget — to `quantum-algorithms`, and SHALL NOT choose the algorithm or write
API code itself.

#### Scenario: Framing to algorithms
- **WHEN** the framing is complete for an optimization project
- **THEN** the skill hands off to `quantum-algorithms` with the goal, baseline,
  metric and resource budget (eval `framing-task`)
