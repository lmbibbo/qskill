"""Sampled checks for the Bell circuit: support, frequencies, reproducibility."""

from bell_state.runner import run


def test_sampled_counts_match_bell_distribution() -> None:
    result = run(shots=1024, seed=7)
    counts = result["counts"]

    assert result["shots"] == 1024
    assert sum(counts.values()) == 1024
    assert set(counts) <= {"00", "11"}

    # At 1024 shots the standard error at p=0.5 is 0.015625, so a 0.05
    # window is about 3.2 SE, the routine acceptance band.
    for bitstring, count in counts.items():
        assert abs(count / 1024 - 0.5) <= 0.05, bitstring


def test_same_seed_reproduces_counts() -> None:
    assert run(shots=1024, seed=7)["counts"] == run(shots=1024, seed=7)["counts"]
