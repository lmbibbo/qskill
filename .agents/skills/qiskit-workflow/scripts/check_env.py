"""Check the Qiskit surface this skill targets.

Requires Qiskit 2.4–2.5, the circuit class and the statevector sampler. Exit 1
with the fix hint when an import or the version range does not hold.

Exit codes:
    0  the environment is usable
    1  an import is missing or the version is outside 2.4–2.5
"""

from __future__ import annotations

import re
import sys

SKILL_ID = "qiskit-workflow"
FIX_HINT = "fix: uv sync --extra qiskit"
MIN_VERSION = (2, 4)
MAX_VERSION = (2, 5)


def major_minor(version: str) -> tuple[int, int] | None:
    match = re.match(r"^(\d+)\.(\d+)", version)
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def main() -> int:
    print(f"skill {SKILL_ID}")
    print(f"python {sys.version.split()[0]}")

    try:
        import qiskit
        from qiskit import QuantumCircuit
        from qiskit.primitives import StatevectorSampler
    except ImportError as error:
        print(f"qiskit import failed: {error}")
        print(FIX_HINT)
        return 1

    version = qiskit.__version__
    print(f"qiskit: {version}")

    current = major_minor(version)
    if current is None or not (MIN_VERSION <= current < MAX_VERSION):
        print(f"qiskit version must be >={MIN_VERSION[0]}.{MIN_VERSION[1]} "
              f"and <{MAX_VERSION[0]}.{MAX_VERSION[1]}")
        print(FIX_HINT)
        return 1

    print(f"QuantumCircuit: {QuantumCircuit.__module__}")
    print(f"StatevectorSampler: {StatevectorSampler.__module__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
