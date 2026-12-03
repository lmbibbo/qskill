"""Circuit construction for the Bell-state evidence project."""

from qiskit import QuantumCircuit


def bell_circuit() -> QuantumCircuit:
    """Return a measured two-qubit circuit preparing the Bell state."""
    circuit = QuantumCircuit(2)
    circuit.h(0)
    circuit.cx(0, 1)
    circuit.measure_all()
    return circuit
