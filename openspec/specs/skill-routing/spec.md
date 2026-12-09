# skill-routing Specification

## Purpose

Routes a quantum programming request to the single skill that owns it, places
it on the five-level quantum stack and keeps the project lifecycle visible, so
work starts at the right abstraction level and does not drift between
overlapping skills.

## Requirements

### Requirement: Single-owner routing

When a request targets a specific SDK, a specific kind of validation, a
specific algorithm or framing decision, or a cross-framework comparison, the
hub SHALL name exactly one specialist skill as the owner and hand off the goal,
the constraints and the current lifecycle step. It SHALL NOT restate that
specialist's API syntax.

#### Scenario: Qiskit implementation request
- **WHEN** the user asks "build a Bell state with Qiskit and sample 1024 shots"
- **THEN** the hub routes to `qiskit-workflow`, states why that skill owns the
  task, and carries the goal (Bell state, 1024 shots) into the hand-off
  (eval `qiskit-task`)

#### Scenario: PennyLane implementation request
- **WHEN** the user asks "build a Bell state in PennyLane and take its gradient"
- **THEN** the hub routes to `pennylane-workflow`, carries the circuit and
  gradient goal into the hand-off, and writes no QNode code
  (eval `pennylane-vqe-gradient`)

#### Scenario: Cirq implementation request
- **WHEN** the user asks "build a Bell state in Cirq and sample it"
- **THEN** the hub routes to `cirq-workflow`, carries the circuit and sampling
  goal into the hand-off, and writes no Cirq circuit code
  (eval `cirq-bell-state`)

#### Scenario: Cross-framework comparison request
- **WHEN** the user asks for the same Bell state in Qiskit, PennyLane and Cirq
- **THEN** the hub routes the comparison to `quantum-validation`, names the
  three framework skills for the implementations, and writes no SDK code
  (eval `equivalent-bell`)

#### Scenario: Validation request
- **WHEN** the user asks "are these 1024-shot results statistically consistent
  with a Bell state"
- **THEN** the hub routes to `quantum-validation` and keeps the measured counts
  as the hand-off context (eval `validation-task`)

#### Scenario: Mixed planning and coding request
- **WHEN** a request needs both project planning and Qiskit code
- **THEN** the hub answers the planning part, names `qiskit-workflow` for the
  code, and includes no Qiskit API calls itself (eval `qiskit-task`)

#### Scenario: Algorithm selection request
- **WHEN** the user asks which algorithm to use for an optimization problem
- **THEN** the hub routes to `quantum-algorithms`, carries the problem and the
  classical baseline into the hand-off, and includes no Qiskit API calls
  (eval `algorithm-task`)

#### Scenario: Framing request
- **WHEN** the user asks whether a problem is a good fit for a quantum attempt
- **THEN** the hub routes to `quantum-problem-framing`, carries the goal and
  the baseline evidence, and includes no circuit code (eval `framing-task`)

### Requirement: Ambiguity is resolved before routing

When a request names neither a goal nor an SDK, the hub SHALL ask one targeted
question about the missing dimension and SHALL leave the specialist undecided
until the user answers.

#### Scenario: First quantum program
- **WHEN** the user says "I want to write my first quantum program"
- **THEN** the hub asks whether the goal is learning, a named algorithm or a
  named SDK, and loads no specialist skill in the same turn
  (eval `ambiguous-task`)

#### Scenario: Ambiguous goal with a known SDK
- **WHEN** the user says "write me something useful in Qiskit" without a task
- **THEN** the hub asks for the intended outcome before handing off, and does
  not default to a demonstration circuit (eval `ambiguous-task`)

### Requirement: Lifecycle orientation

The hub SHALL present the quantum project lifecycle (frame the problem, choose
a framework, build, validate, execute on hardware when available, report) and
SHALL identify which step the current request belongs to.

#### Scenario: Where to start
- **WHEN** the user asks "what should I do first for this project"
- **THEN** the hub returns the ordered lifecycle, marks the current step, and
  names the skill that owns that step (eval `ambiguous-task`)

#### Scenario: Late-stage request
- **WHEN** the user asks how to report results after running on a simulator
- **THEN** the hub places the request in the report step, notes that hardware
  execution is a later stage, and routes as the step requires
  (eval `qiskit-task`)

### Requirement: Five-level abstraction orientation

The hub SHALL describe the quantum stack as five abstraction levels (5 domain
application, 4 algorithms, 3 syntax and languages, 2 circuits, 1 physical
control). For each request it SHALL name the primary level, the level above that
supplies the goal, and the skill or later stage that owns the primary level. At
level 3 the owner SHALL be selected by the named SDK: `qiskit-workflow`,
`pennylane-workflow` or `cirq-workflow`.

#### Scenario: Domain application request
- **WHEN** the user asks how to apply quantum computing to portfolio optimization
- **THEN** the hub places the request at level 5, asks for the intended outcome
  and the classical baseline, and names `quantum-problem-framing` as the owner
  (eval `framing-task`)

#### Scenario: Language and circuit request
- **WHEN** the user asks for a Qiskit circuit that runs a Grover search
- **THEN** the hub names level 3 for the Qiskit syntax and level 2 for the
  circuit, delegates the code to `qiskit-workflow`, and names
  `quantum-algorithms` for the level 4 algorithm choice (eval `qiskit-task`)

#### Scenario: PennyLane language request
- **WHEN** the user asks for a differentiable circuit in PennyLane
- **THEN** the hub names level 3, delegates the syntax to `pennylane-workflow`,
  and leaves the algorithm family to `quantum-algorithms`
  (eval `pennylane-vqe-gradient`)

#### Scenario: Cirq language request
- **WHEN** the user asks for a circuit written in Cirq
- **THEN** the hub names level 3, delegates the syntax to `cirq-workflow`, and
  leaves the algorithm family to `quantum-algorithms` (eval `cirq-bell-state`)

#### Scenario: Algorithm selection request
- **WHEN** the user asks which algorithm fits a problem
- **THEN** the hub names level 4, names `quantum-algorithms` as the owner, and
  leaves level 3 syntax to the framework skill named by the user
  (eval `algorithm-task`)

#### Scenario: Physical control request
- **WHEN** the user asks about pulse-level control or calibration on hardware
- **THEN** the hub places the request at level 1, states that hardware execution
  belongs to a later stage, and produces no OpenPulse code
