"""Frenkel tilt consistency check from BHL Eq. (29). No historical import."""

import json
import sympy as sp


def run_checks() -> dict[str, object]:
    s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)
    a1, a2, a3 = sp.symbols("A1 A2 A3", real=True)
    s = sp.Matrix([s1, s2, s3])
    A = sp.Matrix([a1, a2, a3])
    S = sp.Matrix([[0, s3, -s2], [-s3, 0, s1], [s2, -s1, 0]])
    checks = {
        "spin_tensor_definition": sp.simplify(S * A - A.cross(s)) == sp.zeros(3, 1),
        "acceleration_parallel_condition": sp.simplify((S * A).dot(s)) == 0,
    }
    checks["all_checks_pass"] = all(checks.values())
    return checks


def main() -> int:
    result = run_checks()
    print(json.dumps({key: str(value) for key, value in result.items()}, indent=2))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
