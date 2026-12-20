"""Explicit Frenkel-only counterexample for the PBO derivative-spin divergence."""

import json
import sympy as sp


def run_checks() -> dict[str, object]:
    t, x, y, z = sp.symbols("t x y z", real=True)
    c, A = sp.symbols("c A", positive=True)
    coords = [t, x, y, z]
    eta = sp.diag(1, -1, -1, -1)
    u = sp.Matrix([1, 0, 0, 0])
    h = eta - u * u.T
    S = sp.Matrix([[0, 0, 0, 0], [0, 0, A * t * x**2, 0], [0, -A * t * x**2, 0, 0], [0, 0, 0, 0]])

    D = sp.zeros(4)
    for m in range(4):
        for n in range(4):
            value = 0
            for alpha in range(4):
                for beta in range(4):
                    mixed = sp.Rational(1, 2) * (u[m] * S[n, beta] + u[beta] * S[n, m])
                    value += -2 * c * h[alpha, beta] * sp.diff(mixed, coords[alpha])
            D[m, n] = sp.simplify(value)

    divergence = [
        sp.simplify(
            sum(eta[mu, alpha] * sp.diff(D[mu, nu], coords[alpha]) for mu in range(4) for alpha in range(4))
        )
        for nu in range(4)
    ]

    frenkel = all(sp.simplify(S[m, n] * u[n]) == 0 for m in range(4) for n in range(4))
    antisymmetric = sp.simplify(S + S.T) == sp.zeros(4)
    normalized = sp.simplify((u.T * eta * u)[0] - 1) == 0
    return {
        "spin_tensor": [[str(S[i, j]) for j in range(4)] for i in range(4)],
        "frenkel_satisfied": frenkel,
        "antisymmetric": antisymmetric,
        "velocity_normalized": normalized,
        "D": [[str(D[i, j]) for j in range(4)] for i in range(4)],
        "D_02": str(D[0, 2]),
        "divergence": [str(item) for item in divergence],
        "divergence_2": str(divergence[2]),
        "nonzero_divergence": sp.simplify(divergence[2]) != 0,
        "no_transport_assumed": True,
    }


def main() -> int:
    result = run_checks()
    print(json.dumps(result, indent=2))
    ok = (
        result["frenkel_satisfied"]
        and result["antisymmetric"]
        and result["velocity_normalized"]
        and result["nonzero_divergence"]
    )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
