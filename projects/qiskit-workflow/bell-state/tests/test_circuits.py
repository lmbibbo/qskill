"""Exact statevector check for the Bell circuit."""

import math

import pytest
from qiskit.quantum_info import Statevector

from bell_state.circuits import bell_circuit


def test_bell_state_amplitudes() -> None:
    circuit = bell_circuit().remove_final_measurements(inplace=False)
    statevector = Statevector.from_instruction(circuit)
    amplitudes = statevector.data

    assert amplitudes[0] == pytest.approx(1 / math.sqrt(2))
    assert amplitudes[3] == pytest.approx(1 / math.sqrt(2))
    assert amplitudes[1] == pytest.approx(0.0)
    assert amplitudes[2] == pytest.approx(0.0)
