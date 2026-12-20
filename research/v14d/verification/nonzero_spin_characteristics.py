"""Restricted nonzero-background-spin characteristic example.

This is a two-variable toy: M_t=I, M_x=[[0,S0],[0,0]].  It demonstrates the
Jordan structure, not the full Einstein-Cartan principal symbol.
"""

from __future__ import annotations

import json

import sympy as sp


def run_checks() -> dict[str, object]:
    s0 = sp.symbols("S0", real=True)
    matrix = sp.Matrix([[0, s0], [0, 0]])
    cases = {}
    for value in (0, 1, -1):
        specialized = matrix.subs(s0, value)
        cases[str(value)] = {
            "eigenvalues": {str(key): int(count) for key, count in specialized.eigenvals().items()},
            "diagonalizable": bool(specialized.is_diagonalizable()),
            "jordan": str(specialized.jordan_form()[1]),
        }
    return {
        "matrix": str(matrix),
        "cases": cases,
        "interpretation": (
            "At S0=0 the zero-speed sector is diagonal. At S0!=0 it is a 2x2 "
            "Jordan block, so real eigenvalues alone do not imply strong "
            "hyperbolicity."
        ),
    }


def main() -> int:
    result = run_checks()
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
