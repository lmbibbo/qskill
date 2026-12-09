"""Level 3: sample the Bell state in three SDKs and compare distributions.

The same 4096 shots and seed are used per framework, but each SDK has its own
random number generator, so the frameworks are compared statistically with the
total variation distance rather than bit for bit.
"""

from __future__ import annotations

import argparse
import json
import platform
from datetime import date
from pathlib import Path

SHOTS = 4096
SEED = 7
N_QUBITS = 2
IDEAL = {"00": 0.5, "11": 0.5}
TOLERANCE = 0.05


def normalize(counts: dict, n: int = N_QUBITS) -> dict[str, int]:
    """Normalize Qiskit/PennyLane strings and Cirq integers to n-bit strings."""
    out: dict[str, int] = {}
    for key, value in counts.items():
        if isinstance(key, int):
            bits = format(key, f"0{n}b")
        else:
            bits = str(key).replace(" ", "")
            if bits.startswith("0x"):
                bits = format(int(bits, 16), f"0{n}b")
            else:
                bits = bits.zfill(n)
        out[bits] = out.get(bits, 0) + int(value)
    return out


def tvd(counts: dict[str, int], ideal: dict[str, float], shots: int) -> float:
    """Total variation distance between sampled counts and an ideal distribution."""
    keys = set(counts) | set(ideal)
    return 0.5 * sum(abs(counts.get(k, 0) / shots - ideal.get(k, 0.0)) for k in keys)


def sample_qiskit() -> dict[str, int]:
    from qiskit.primitives import StatevectorSampler

    from .circuits import qiskit_bell_circuit

    counts = (
        StatevectorSampler(seed=SEED)
        .run([qiskit_bell_circuit()], shots=SHOTS)
        .result()[0]
        .data.meas.get_counts()
    )
    return normalize(counts)


def sample_pennylane() -> dict[str, int]:
    from .circuits import pennylane_bell_qnode

    return normalize(pennylane_bell_qnode()())


def sample_cirq() -> dict[str, int]:
    import cirq

    from .circuits import cirq_bell_circuit

    _, _, circuit = cirq_bell_circuit()
    histogram = cirq.Simulator(seed=SEED).run(
        circuit, repetitions=SHOTS
    ).histogram(key="m")
    return normalize(histogram)


def _versions() -> dict[str, str]:
    import cirq
    import pennylane
    import qiskit

    return {
        "python": platform.python_version(),
        "qiskit": qiskit.__version__,
        "pennylane": pennylane.__version__,
        "cirq": cirq.__version__,
    }


def run() -> dict:
    samples = {
        "qiskit": sample_qiskit(),
        "pennylane": sample_pennylane(),
        "cirq": sample_cirq(),
    }
    distances = {name: tvd(counts, IDEAL, SHOTS) for name, counts in samples.items()}
    return {
        "case": "cross-framework/equivalent-bell",
        "skill": "cross-framework",
        "date": date.today().isoformat(),
        "seed": SEED,
        "shots": SHOTS,
        "tolerance": TOLERANCE,
        "ideal": IDEAL,
        "counts": samples,
        "tvd": distances,
        "versions": _versions(),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results/metadata.json"))
    args = parser.parse_args()

    result = run()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    for name, distance in result["tvd"].items():
        print(f"{name}: TVD={distance:.4f} counts={result['counts'][name]}")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
