"""Sample the Bell-state circuit with the Qiskit 2.x statevector sampler."""

from __future__ import annotations

import argparse
import json
import platform
from pathlib import Path
from typing import Any

import qiskit
from qiskit.primitives import StatevectorSampler

from bell_state.circuits import bell_circuit

# Fixed so the recorded evidence stays reproducible; the eval case is dated
# 2026-12-03.
EVIDENCE_DATE = "2026-12-03"


def run(shots: int = 1024, seed: int = 7) -> dict[str, Any]:
    """Sample the Bell circuit and return the counts with run metadata."""
    circuit = bell_circuit()
    result = StatevectorSampler(seed=seed).run([circuit], shots=shots).result()[0]
    counts = result.data.meas.get_counts()

    return {
        "counts": dict(sorted(counts.items())),
        "shots": shots,
        "seed": seed,
        "qiskit_version": qiskit.__version__,
        "python_version": platform.python_version(),
        "date": EVIDENCE_DATE,
    }


def main(argv: list[str] | None = None) -> int:
    """Write the sampled result to a JSON file."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shots", type=int, default=1024)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--out", type=Path, default=Path("results/metadata.json"))
    args = parser.parse_args(argv)

    payload = run(shots=args.shots, seed=args.seed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
