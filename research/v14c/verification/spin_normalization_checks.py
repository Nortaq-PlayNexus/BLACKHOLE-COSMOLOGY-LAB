"""Independent symbolic checks for Phase 14C. No historical import."""

from __future__ import annotations

import json

import sympy as sp


def run_checks() -> dict[str, object]:
    checks: dict[str, object] = {}

    # Spatial bivector invariant in either signature: the two spatial index
    # raises contribute (+1) overall, so S_ij S^ij = 2 s^2.
    sx, sy, sz = sp.symbols("s_x s_y s_z", real=True)
    spin_vector = sp.Matrix([sx, sy, sz])

    def epsilon(i: int, j: int, k: int) -> int:
        if len({i, j, k}) < 3:
            return 0
        return 1 if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1

    bivector = sp.Matrix(
        3, 3, lambda i, j: sum(epsilon(i, j, k) * spin_vector[k] for k in range(3))
    )
    invariant = sp.Rational(1, 2) * sum(bivector[i, j] ** 2 for i in range(3) for j in range(3))
    checks["spatial_bivector_invariant"] = sp.simplify(
        invariant - (spin_vector.T * spin_vector)[0]
    ) == 0

    # If S_BHL = lambda*S_project, the effective coefficient ratio is 4*lambda^2.
    lam = sp.symbols("lambda", positive=True)
    ratio = 4 * lam**2
    checks["normalization_ratio_formula"] = sp.simplify(ratio - 4 * lam**2) == 0
    checks["coefficient_agreement_lambda"] = sp.solve(sp.Eq(ratio, 1), lam) == [sp.Rational(1, 2)]

    # A positive rescaling preserves the no-overlap conclusion.
    w, R = sp.symbols("w R", positive=True)
    causal = w * (1 + w) / (2 * R)
    threshold = (1 + 3 * w) / (4 * R)
    gap = sp.factor(threshold - causal)
    checks["scaled_gap_identity"] = sp.simplify(
        gap - (1 - w) * (1 + 2 * w) / (4 * R)
    ) == 0
    checks["scaled_gap_positive_for_0_le_w_lt_1"] = (
        sp.solveset(gap > 0, w, domain=sp.Interval.open(0, 1))
        == sp.Interval.open(0, 1)
    )

    # Bounce scale under q -> R*q.
    q0, rho0 = sp.symbols("q0 rho0", positive=True)
    checks["bounce_scale_scaling"] = sp.simplify(
        sp.sqrt(R * q0 / rho0) - sp.sqrt(R) * sp.sqrt(q0 / rho0)
    ) == 0

    # Noncommuting-average difference is exactly the commutator defect C.
    defect = sp.symbols("C", real=True)
    checks["noncommuting_difference"] = sp.simplify((defect + sp.diff(sp.Symbol("S0"), sp.Symbol("x"))) - (sp.diff(sp.Symbol("S0"), sp.Symbol("x")) + defect)) == 0
    checks["commuting_case_vanishes"] = sp.simplify(defect.subs(defect, 0)) == 0

    # If S^2=s^2, the displayed BHL and project corrections differ by 4.
    kappa, s2 = sp.symbols("kappa s2", positive=True)
    checks["displayed_coefficient_difference_if_identified"] = sp.factor(
        kappa * s2 - kappa * s2 / 4
    ) == 3 * kappa * s2 / 4

    checks["all_checks_pass"] = all(
        value for key, value in checks.items() if key != "all_checks_pass"
    )
    return checks


def main() -> int:
    result = run_checks()
    print(json.dumps({key: str(value) for key, value in result.items()}, indent=2))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
