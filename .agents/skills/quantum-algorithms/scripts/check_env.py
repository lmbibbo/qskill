"""Check the Qiskit surface the algorithm references need.

Requires Qiskit 2.4-2.5 and the statevector, operator and Pauli classes used by
the executable references. Exit 1 with the fix hint when an import fails or the
version is outside the pinned range.

Exit codes:
    0  the environment is usable
    1  an import is missing or the version is outside 2.4-2.5
"""

from __future__ import annotations

import re
import sys

SKILL_ID = "quantum-algorithms"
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
        from qiskit.circuit import Parameter
        from qiskit.quantum_info import Operator, SparsePauliOp, Statevector
    except ImportError as error:
        print(f"qiskit import failed: {error}")
        print(FIX_HINT)
        return 1

    version = major_minor(qiskit.__version__)
    if version is None or not (MIN_VERSION <= version < MAX_VERSION):
        print(f"qiskit {qiskit.__version__} is outside 2.4-2.5")
        print(FIX_HINT)
        return 1

    for symbol in (QuantumCircuit, Parameter, Operator, SparsePauliOp, Statevector):
        print(f"available: {symbol.__name__}")
    print(f"qiskit: {qiskit.__version__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
