"""Check the specific-spin to spacetime-spin-density factor."""

import json
import sympy as sp


def run_checks() -> dict[str, object]:
    s11, s12, s13, s22, s23, s33 = sp.symbols("s11 s12 s13 s22 s23 s33", real=True)
    sigma = sp.Matrix([[s11, s12, s13], [s12, s22, s23], [s13, s23, s33]])
    eta = sp.diag(1, -1, -1, -1)
    basis = [sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0]), sp.Matrix([0, 0, 0, 1])]
    spin = sp.zeros(4)
    for i in range(3):
        for j in range(3):
            spin += sp.Rational(1, 2) * sigma[i, j] * (basis[i] * basis[j].T)
    spin_squared = sp.Rational(1, 2) * sum(
        spin[m, n] * eta[m, a] * eta[n, b] * spin[a, b]
        for m in range(4) for n in range(4) for a in range(4) for b in range(4)
    )
    specific_squared = sp.Rational(1, 2) * sum(sigma[i, j] ** 2 for i in range(3) for j in range(3))
    return {
        "spin_density_squared": str(sp.factor(spin_squared)),
        "specific_spin_squared": str(sp.factor(specific_squared)),
        "factor": str(sp.factor(spin_squared / specific_squared)),
        "relation_holds": sp.simplify(spin_squared - specific_squared / 4) == 0,
    }


def main() -> int:
    result = run_checks()
    print(json.dumps(result, indent=2))
    return 0 if result["relation_holds"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
