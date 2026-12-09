"""Write the 4-queens evidence record."""

from __future__ import annotations

import argparse
import json
import platform
from datetime import date
from pathlib import Path

from .model import N, NQ, PERMUTATIONS, board
from .qaoa import run


def evidence() -> dict:
    import qiskit
    import scipy

    result = run()
    return {
        "case": "quantum-algorithms/four-queens",
        "skill": "quantum-algorithms",
        "date": date.today().isoformat(),
        "n": N,
        "qubits": NQ,
        "valid_indices": result["valid_indices"],
        "valid_permutations": [
            list(PERMUTATIONS[index]) for index in result["valid_indices"]
        ],
        "valid_boards": [
            board(PERMUTATIONS[index]).tolist() for index in result["valid_indices"]
        ],
        "qaoa": {
            "reps": result["reps"],
            "seed": result["seed"],
            "energy": result["energy"],
            "valid_probability": result["valid_probability"],
            "top_indices": result["top_indices"],
        },
        "versions": {
            "python": platform.python_version(),
            "qiskit": qiskit.__version__,
            "scipy": scipy.__version__,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("results/metadata.json"))
    args = parser.parse_args()

    record = evidence()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")

    print(f"valid placements: {len(record['valid_indices'])}")
    print(f"valid_probability = {record['qaoa']['valid_probability']:.4f}")
    print(f"top indices: {record['qaoa']['top_indices']}")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
