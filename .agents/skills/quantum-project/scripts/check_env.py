"""Report the environment the quantum-project hub hands off to.

The hub itself has no Python snippets, but the specialist skills it routes to
need Qiskit. Report the surface without raising when Qiskit is absent; exit 1
with the fix hint so an incomplete environment is visible.

Exit codes:
    0  Qiskit is importable
    1  Qiskit is missing; the hint says how to install it
"""

from __future__ import annotations

import sys

SKILL_ID = "quantum-project"
FIX_HINT = "fix: uv sync --extra qiskit"


def main() -> int:
    print(f"skill {SKILL_ID}")
    print(f"python {sys.version.split()[0]}")
    try:
        import qiskit
    except ImportError:
        print("qiskit: not importable")
        print(FIX_HINT)
        return 1
    print(f"qiskit: {qiskit.__version__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
