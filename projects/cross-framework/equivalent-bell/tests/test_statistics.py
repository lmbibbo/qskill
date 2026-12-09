"""Seeded sampling checks: reproducibility and cross-framework TVD."""

import unittest

from equiv_bell.runner import (
    IDEAL,
    SHOTS,
    TOLERANCE,
    sample_cirq,
    sample_pennylane,
    sample_qiskit,
    tvd,
)

SAMPLERS = {
    "qiskit": sample_qiskit,
    "pennylane": sample_pennylane,
    "cirq": sample_cirq,
}


class SamplingTests(unittest.TestCase):
    def test_counts_sum_to_shots_and_only_bell_states(self):
        for name, sampler in SAMPLERS.items():
            counts = sampler()
            self.assertEqual(sum(counts.values()), SHOTS, name)
            self.assertLessEqual(set(counts), {"00", "11"}, (name, counts))

    def test_total_variation_distance_within_tolerance(self):
        for name, sampler in SAMPLERS.items():
            distance = tvd(sampler(), IDEAL, SHOTS)
            self.assertLessEqual(distance, TOLERANCE, (name, distance))

    def test_seeded_runs_reproduce(self):
        for name, sampler in SAMPLERS.items():
            self.assertEqual(sampler(), sampler(), name)


if __name__ == "__main__":
    unittest.main()
