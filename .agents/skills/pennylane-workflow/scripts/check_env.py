"""Check the PennyLane surface this skill targets.

Requires PennyLane 0.45–0.46, the QNode, the device factory and the measurement
and gradient helpers. Exit 1 with the fix hint when an import or the version
range does not hold.

Exit codes:
    0  the environment is usable
    1  an import is missing or the version is outside 0.45–0.46
"""

from __future__ import annotations

import re
import sys

SKILL_ID = "pennylane-workflow"
FIX_HINT = "fix: uv sync --extra pennylane"
MIN_VERSION = (0, 45)
MAX_VERSION = (0, 46)


def major_minor(version: str) -> tuple[int, int] | None:
    match = re.match(r"^(\d+)\.(\d+)", version)
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def main() -> int:
    print(f"skill {SKILL_ID}")
    print(f"python {sys.version.split()[0]}")

    try:
        import pennylane as qml
        from pennylane import numpy as np
    except ImportError as error:
        print(f"pennylane import failed: {error}")
        print(FIX_HINT)
        return 1

    version = qml.__version__
    print(f"pennylane: {version}")

    current = major_minor(version)
    if current is None or not (MIN_VERSION <= current < MAX_VERSION):
        print(f"pennylane version must be >={MIN_VERSION[0]}.{MIN_VERSION[1]} "
              f"and <{MAX_VERSION[0]}.{MAX_VERSION[1]}")
        print(FIX_HINT)
        return 1

    for name in ("QNode", "device", "counts", "probs", "expval", "grad"):
        if not hasattr(qml, name):
            print(f"pennylane.{name} is missing")
            print(FIX_HINT)
            return 1

    print(f"QNode: {qml.QNode.__module__}")
    print(f"device: {qml.device.__module__}")
    print(f"grad: {qml.grad.__module__}")
    print(f"numpy interface: {np.__name__}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
