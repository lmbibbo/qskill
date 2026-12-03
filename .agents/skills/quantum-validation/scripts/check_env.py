"""Report the environment this validation skill needs.

The validation method is SDK-neutral, but its executable examples are exercised
through the Qiskit workflow. Report the Python version and whether Qiskit is
available; exit 1 with the fix hint when it is not.

Exit codes:
    0  Qiskit is importable
    1  Qiskit is missing; the hint says how to install it
"""

from __future__ import annotations

import sys

SKILL_ID = "quantum-validation"
FIX_HINT = "fix: uv sync --extra qiskit"


def main() -> int:
    print(f"skill {SKILL_ID}")
    print(f"python {sys.version.split()[0]}")
    try:
        import qiskit
    except ImportError:
        print("qiskit: not importable (needed by the executable examples)")
        print(FIX_HINT)
        return 1
    print(f"qiskit: {qiskit.__version__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
