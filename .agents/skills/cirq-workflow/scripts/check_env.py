"""Check the Cirq surface this skill targets.

Requires Cirq 1.7–1.8, the circuit, simulator, measurement and gate-set
transformation surface. Exit 1 with the fix hint when an import or the version
range does not hold.

Exit codes:
    0  the environment is usable
    1  an import is missing or the version is outside 1.7–1.8
"""

from __future__ import annotations

import re
import sys

SKILL_ID = "cirq-workflow"
FIX_HINT = "fix: uv sync --extra cirq"
MIN_VERSION = (1, 7)
MAX_VERSION = (1, 8)


def major_minor(version: str) -> tuple[int, int] | None:
    match = re.match(r"^(\d+)\.(\d+)", version)
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def main() -> int:
    print(f"skill {SKILL_ID}")
    print(f"python {sys.version.split()[0]}")

    try:
        import cirq
    except ImportError as error:
        print(f"cirq import failed: {error}")
        print(FIX_HINT)
        return 1

    version = cirq.__version__
    print(f"cirq: {version}")

    current = major_minor(version)
    if current is None or not (MIN_VERSION <= current < MAX_VERSION):
        print(f"cirq version must be >={MIN_VERSION[0]}.{MIN_VERSION[1]} "
              f"and <{MAX_VERSION[0]}.{MAX_VERSION[1]}")
        print(FIX_HINT)
        return 1

    for name in (
        "Circuit",
        "Moment",
        "LineQubit",
        "GridQubit",
        "Simulator",
        "measure",
        "optimize_for_target_gateset",
        "CZTargetGateset",
    ):
        if not hasattr(cirq, name):
            print(f"cirq.{name} is missing")
            print(FIX_HINT)
            return 1

    print(f"Circuit: {cirq.Circuit.__module__}")
    print(f"Simulator: {cirq.Simulator.__module__}")
    print(f"optimize_for_target_gateset: "
          f"{cirq.optimize_for_target_gateset.__module__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
