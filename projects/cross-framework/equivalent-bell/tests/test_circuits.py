"""Exact statevector checks: the Bell amplitudes before any sampling."""

import math
import unittest

import numpy as np


class StatevectorTests(unittest.TestCase):
    def assert_bell(self, state):
        expected = np.zeros(4, dtype=complex)
        expected[0] = 1 / math.sqrt(2)
        expected[3] = 1 / math.sqrt(2)
        np.testing.assert_allclose(np.asarray(state), expected, atol=1e-10)

    def test_qiskit_bell_statevector(self):
        from equiv_bell.circuits import qiskit_statevector

        self.assert_bell(qiskit_statevector())

    def test_pennylane_bell_state(self):
        from equiv_bell.circuits import pennylane_state

        self.assert_bell(pennylane_state())

    def test_cirq_bell_state(self):
        from equiv_bell.circuits import cirq_state

        self.assert_bell(cirq_state())


if __name__ == "__main__":
    unittest.main()
