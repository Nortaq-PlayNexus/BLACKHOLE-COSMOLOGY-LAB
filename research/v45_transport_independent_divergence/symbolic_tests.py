"""Transport-independent check with constant u in flat spacetime."""

import json
import sympy as sp


def run_checks() -> dict[str, object]:
    t, x, y, z = sp.symbols("t x y z", real=True)
    c = sp.symbols("c", positive=True)
    coords = [t, x, y, z]
    eta = sp.diag(1, -1, -1, -1)
    u = sp.Matrix([1, 0, 0, 0])
    sxy = sp.Function("sxy")(t, x, y, z)
    sxz = sp.Function("sxz")(t, x, y, z)
    syz = sp.Function("syz")(t, x, y, z)
    S = sp.Matrix([[0, 0, 0, 0], [0, 0, sxy, sxz], [0, -sxy, 0, syz], [0, -sxz, -syz, 0]])
    h = eta - u * u.T

    D = sp.zeros(4)
    for m in range(4):
        for n in range(4):
            value = 0
            for alpha in range(4):
                for beta in range(4):
                    if h[alpha, beta] == 0:
                        continue
                    mixed = sp.Rational(1, 2) * (
                        u[m] * S[n, beta] + u[beta] * S[n, m]
                    )
                    value += -2 * c * h[alpha, beta] * sp.diff(mixed, coords[alpha])
            D[m, n] = sp.simplify(value)

    divergence = [
        sp.simplify(
            sum(
                eta[mu, alpha] * sp.diff(D[mu, nu], coords[alpha])
                for mu in range(4)
                for alpha in range(4)
            )
        )
        for nu in range(4)
    ]

    expected_flux = [0, c * (sp.diff(sxy, y) + sp.diff(sxz, z)), c * (-sp.diff(sxy, x) + sp.diff(syz, z)), c * (-sp.diff(sxz, x) - sp.diff(syz, y))]
    return {
        "D": [[str(D[i, j]) for j in range(4)] for i in range(4)],
        "D_pure_flux": all(sp.simplify(D[i, j]) == 0 for i in range(4) for j in range(4) if not (i == 0 and j != 0)),
        "D_flux_matches": all(sp.simplify(D[0, j] - expected_flux[j]) == 0 for j in range(1, 4)),
        "divergence": [str(item) for item in divergence],
        "divergence_is_time_derivative_of_flux": all(sp.simplify(divergence[j] - sp.diff(D[0, j], t)) == 0 for j in range(1, 4)),
        "divergence_generically_nonzero": any(sp.simplify(divergence[j]) != 0 for j in range(1, 4)),
    }


def main() -> int:
    result = run_checks()
    print(json.dumps(result, indent=2))
    return 0 if result["D_pure_flux"] and result["D_flux_matches"] and result["divergence_is_time_derivative_of_flux"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
