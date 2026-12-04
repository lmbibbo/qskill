"""Check the environment the framing skill needs.

The framing method is SDK-neutral; the Qiskit check keeps the executable
examples in the linked skills runnable. Exit 1 with the fix hint when Qiskit is
missing.

Exit codes:
    0  Qiskit is importable
    1  Qiskit is missing; the hint says how to install it
"""

from __future__ import annotations

import sys

SKILL_ID = "quantum-problem-framing"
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
