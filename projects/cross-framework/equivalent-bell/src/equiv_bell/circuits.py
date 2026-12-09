"""Level 2: the same Bell circuit expressed in Qiskit, PennyLane and Cirq.

Each builder returns either an exact statevector (for the correctness check) or
a sampled-counts interface (for the distribution check). Framework syntax stays
in the framework-specific function; the shared intent is H on qubit 0, CNOT
0 -> 1, then measure both qubits.
"""

from __future__ import annotations

SHOTS = 4096
SEED = 7


def qiskit_bell_circuit(measure: bool = True):
    """Return the two-qubit Bell circuit in Qiskit."""
    from qiskit import QuantumCircuit

    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    if measure:
        circuit.measure_all()
    return circuit


def qiskit_statevector():
    """Exact statevector of the unmeasured Bell circuit."""
    from qiskit.quantum_info import Statevector

    return Statevector.from_instruction(qiskit_bell_circuit(measure=False))


def pennylane_bell_qnode(shots: int = SHOTS, seed: int = SEED):
    """Return a finite-shot PennyLane QNode that samples the Bell state."""
    import pennylane as qml

    device = qml.device("default.qubit", wires=2, seed=seed)

    @qml.set_shots(shots=shots)
    @qml.qnode(device)
    def bell():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        return qml.counts()

    return bell


def pennylane_state():
    """Exact statevector of the Bell circuit as a PennyLane QNode result."""
    import pennylane as qml

    device = qml.device("default.qubit", wires=2)

    @qml.qnode(device)
    def bell_state():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        return qml.state()

    return bell_state()


def cirq_bell_circuit(measure: bool = True):
    """Return the qubits and the two-qubit Bell circuit in Cirq."""
    import cirq

    q0, q1 = cirq.LineQubit.range(2)
    operations = [cirq.H(q0), cirq.CNOT(q0, q1)]
    if measure:
        operations.append(cirq.measure(q0, q1, key="m"))
    return q0, q1, cirq.Circuit(*operations)


def cirq_state():
    """Exact statevector of the unmeasured Bell circuit."""
    import cirq

    _, _, circuit = cirq_bell_circuit(measure=False)
    return cirq.Simulator().simulate(circuit).final_state_vector
