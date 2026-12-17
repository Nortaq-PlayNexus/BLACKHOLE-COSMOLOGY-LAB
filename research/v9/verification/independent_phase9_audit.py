"""Independent symbolic verification for Phase 9.

The audit imports no earlier research phase.  It rebuilds the reduced matter
principal symbol, the homogeneous acceleration identity, the parameter-space
comparison, the separate Dirac branch, and the local curvature expressions from
their defining algebra.

A passing audit establishes only the listed symbolic identities.  It does not
establish a collapse solution, a bounce, a horizon, or a junction.
"""

from __future__ import annotations

import argparse
import json
import math
import platform
import sys
from pathlib import Path
from typing import Any

import sympy as sp

PHASE9_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = PHASE9_ROOT / "artifacts" / "independent_phase9_audit.json"


def _is_zero(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, (list, tuple)):
        return all(_is_zero(item) for item in value)
    expression = sp.sympify(value)
    return sp.simplify(sp.trigsimp(sp.factor(expression))) == 0


def _json_safe(value: Any) -> Any:
    if isinstance(value, sp.Basic):
        return str(value)
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    return value


def _record(
    checks: dict[str, dict[str, Any]],
    name: str,
    passed: bool,
    residual: Any = None,
    note: str | None = None,
) -> None:
    item: dict[str, Any] = {
        "pass": bool(passed),
        "status": "PASS" if passed else "FAIL",
    }
    if residual is not None:
        item["residual"] = _json_safe(residual)
    if note is not None:
        item["note"] = note
    checks[name] = item


def _metric_objects() -> tuple[list[sp.Symbol], sp.Matrix, sp.Matrix, list[list[list[sp.Expr]]]]:
    """Return FLRW coordinates, metric, inverse, and Christoffel symbols."""

    t, r, theta, phi = sp.symbols("t r theta phi", real=True)
    coordinates = [t, r, theta, phi]
    a = sp.Function("a")(t)
    N = sp.Function("N")(t)
    k = sp.symbols("k", real=True)
    metric = sp.Matrix(
        [
            [N**2, 0, 0, 0],
            [0, -a**2 / (1 - k * r**2), 0, 0],
            [0, 0, -a**2 * r**2, 0],
            [0, 0, 0, -a**2 * r**2 * sp.sin(theta) ** 2],
        ]
    )
    inverse = metric.inv()
    christoffel = [[[sp.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            for l in range(4):
                christoffel[i][j][l] = sp.Rational(1, 2) * sum(
                    inverse[i, m]
                    * (
                        sp.diff(metric[m, j], coordinates[l])
                        + sp.diff(metric[m, l], coordinates[j])
                        - sp.diff(metric[j, l], coordinates[m])
                    )
                    for m in range(4)
                )
    return coordinates, metric, inverse, christoffel


def _flrw_einstein_tensor() -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Symbol, sp.Symbol, sp.Function, sp.Function]:
    coordinates, metric, inverse, christoffel = _metric_objects()
    ricci = sp.zeros(4)
    for i in range(4):
        for j in range(4):
            ricci[i, j] = sum(
                sp.diff(christoffel[m][i][j], coordinates[m])
                - sp.diff(christoffel[m][i][m], coordinates[j])
                + sum(
                    christoffel[m][p][m] * christoffel[p][i][j]
                    - christoffel[m][p][j] * christoffel[p][i][m]
                    for p in range(4)
                )
                for m in range(4)
            )
    ricci_scalar = sp.simplify(
        sum(inverse[i, j] * ricci[i, j] for i in range(4) for j in range(4))
    )
    einstein = ricci - sp.Rational(1, 2) * ricci_scalar * metric
    mixed = sp.simplify(inverse * einstein)
    t = coordinates[0]
    k = sp.symbols("k", real=True)
    return mixed, metric, inverse, t, k, sp.Function("a")(t), sp.Function("N")(t)


def run_audit() -> dict[str, Any]:
    """Run all independent symbolic checks and return a JSON-safe result."""

    checks: dict[str, dict[str, Any]] = {}

    # 1. Selected spin coefficient.
    kappa, hbar, c, n_f, s2 = sp.symbols("kappa hbar c n_f s2", positive=True)
    alpha = kappa * (hbar * c) ** 2 / 32
    q_from_s2 = kappa * ((hbar * c * n_f) ** 2 / 8) / 4
    q_from_nf = alpha * n_f**2
    _record(
        checks,
        "selected_spin_coefficient",
        _is_zero(q_from_s2 - q_from_nf),
        q_from_s2 - q_from_nf,
        "q=kappa*s^2/4 and s^2=(hbar*c*n_f)^2/8 imply q=kappa*(hbar*c)^2*n_f^2/32",
    )

    # 2. Isotropic second moment contraction.
    delta = lambda i, j: sp.Integer(1) if i == j else sp.Integer(0)
    correlation = [
        [
            [
                [
                    s2 / 3 * (delta(i, k) * delta(j, l) - delta(i, l) * delta(j, k))
                    for l in range(3)
                ]
                for k in range(3)
            ]
            for j in range(3)
        ]
        for i in range(3)
    ]
    contraction = sp.Rational(1, 2) * sum(
        correlation[i][j][i][j] for i in range(3) for j in range(3)
    )
    _record(
        checks,
        "isotropic_second_moment_contraction",
        _is_zero(contraction - s2),
        contraction - s2,
        "the random-spin second moment has the declared scalar magnitude",
    )

    # 3. Effective continuity from raw continuity, number conservation, and q
    #    proportional to n^2.
    n, rho, w, theta, q = sp.symbols("n rho w Theta q", positive=True)
    q_expression = alpha * n**2
    dn = -n * theta
    drho = -(1 + w) * rho * theta
    dq = sp.diff(q_expression, n) * dn
    effective_residual = drho - dq + ((1 + w) * rho - 2 * q_expression) * theta
    _record(
        checks,
        "particle_number_transport",
        _is_zero(dn + n * theta),
        dn + n * theta,
    )
    _record(
        checks,
        "spin_correction_transport",
        _is_zero(dq + 2 * q_expression * theta),
        dq + 2 * q_expression * theta,
    )
    _record(
        checks,
        "effective_continuity_identity",
        _is_zero(effective_residual),
        effective_residual,
        "raw rho plus number conservation plus q proportional to n^2 gives effective continuity",
    )

    # 4. Principal symbol with a general q(n), then the selected q=alpha*n^2.
    lam = sp.symbols("lambda")
    q_prime = sp.symbols("q_prime", real=True)
    W = (1 + w) * rho - 2 * q
    matter_time = sp.Matrix([[1, 0, 0], [-q_prime, 1, 0], [0, 0, W]])
    matter_space = sp.Matrix([[0, 0, n], [0, 0, W], [-q_prime, w, 0]])
    determinant_general = sp.factor((matter_space - lam * matter_time).det())
    general_target = lam * (
        -W * lam**2
        + w * (1 + w) * rho
        - 2 * w * q
        + n * q_prime * (w - 1)
    )
    _record(
        checks,
        "principal_determinant_general_q_of_n",
        _is_zero(determinant_general - general_target),
        determinant_general - general_target,
        "for general q(n), the symbol retains the q-dependence of W and the n*q_prime term",
    )
    determinant_selected = sp.factor(
        determinant_general.subs(q_prime, 2 * alpha * n).subs(q, alpha * n**2)
    )
    selected_q = alpha * n**2
    selected_target = lam * (
        -((1 + w) * rho - 2 * selected_q) * lam**2
        + w * (1 + w) * rho
        - 2 * selected_q
    )
    _record(
        checks,
        "principal_determinant_selected_weyssenhoff",
        _is_zero(determinant_selected - selected_target),
        determinant_selected - selected_target,
        "q_prime=2*alpha*n is required by q=alpha*n^2",
    )

    # 5. Acoustic speed and its exact causal-domain equivalence.
    sound_speed_squared = (w * (1 + w) * rho - 2 * q) / W
    _record(
        checks,
        "acoustic_speed_from_symbol",
        _is_zero(
            sound_speed_squared
            - (w * (1 + w) * rho - 2 * q) / ((1 + w) * rho - 2 * q)
        ),
        sound_speed_squared - (w * (1 + w) * rho - 2 * q) / ((1 + w) * rho - 2 * q),
    )
    numerator = w * (1 + w) * rho - 2 * q
    bound = w * (1 + w) * rho / 2
    _record(
        checks,
        "sound_speed_reality_equivalence",
        _is_zero(numerator - 2 * (bound - q)),
        numerator - 2 * (bound - q),
        "with W>0, c_s^2>=0 is equivalent to q<=w*(1+w)*rho/2",
    )
    _record(
        checks,
        "sound_speed_subluminality_equivalence",
        _is_zero((numerator - W) - (w - 1) * (1 + w) * rho),
        (numerator - W) - (w - 1) * (1 + w) * rho,
        "with W>0, c_s^2<=1 is equivalent to w<=1, independent of q",
    )
    _record(
        checks,
        "W_positive_under_causal_bound",
        _is_zero(W.subs(q, bound) - (1 + w) * (1 - w) * rho),
        W.subs(q, bound) - (1 + w) * (1 - w) * rho,
        "W>0 follows from the causal bound for 0<=w<1",
    )

    # 6. Values at the positive-acceleration threshold and at a flat turn.
    q_threshold = (1 + 3 * w) * rho / 4
    _record(
        checks,
        "sound_speed_at_bounce_threshold",
        _is_zero(sp.cancel(sound_speed_squared.subs(q, q_threshold)) + (1 + 2 * w)),
        sp.cancel(sound_speed_squared.subs(q, q_threshold)) + (1 + 2 * w),
        "for w<1, c_s^2=-(1+2w) at x=(1+3w)/4; this is negative for w>=0",
    )
    _record(
        checks,
        "flat_turn_sound_speed",
        _is_zero(sp.cancel(sound_speed_squared.subs(q, rho)) - (w + 2)),
        sp.cancel(sound_speed_squared.subs(q, rho)) - (w + 2),
        "a flat turning point has rho_eff=0, W=(w-1)rho<0, and c_s^2=w+2>1 for w>=0",
    )
    _record(
        checks,
        "effective_density_at_threshold",
        _is_zero((rho - q_threshold) - 3 * (1 - w) * rho / 4),
        (rho - q_threshold) - 3 * (1 - w) * rho / 4,
        "the threshold alone is not a turning point: rho_eff is positive for w<1",
    )

    # 7. Exact gap and absence of overlap.
    gap = (1 + 3 * w) / 4 - w * (1 + w) / 2
    _record(
        checks,
        "threshold_minus_causal_bound",
        _is_zero(gap - (1 - w) * (1 + 2 * w) / 4),
        gap - (1 - w) * (1 + 2 * w) / 4,
    )
    overlap_set = sp.solveset(gap > 0, w, domain=sp.Interval(0, 1))
    _record(
        checks,
        "no_overlap_for_0_le_w_lt_1",
        overlap_set == sp.Interval.Ropen(0, 1),
        str(overlap_set),
        "the gap is strictly positive exactly on 0<=w<1",
    )

    # 8. Energy-condition boundaries and their relation to the causal bound.
    x = sp.symbols("x", nonnegative=True)
    w_nonnegative = sp.symbols("w", nonnegative=True)
    rho_positive = sp.symbols("rho", positive=True)
    rho_eff = rho_positive * (1 - x)
    p_eff = rho_positive * (w_nonnegative - x)
    weak = rho_eff
    null = rho_eff + p_eff
    strong = rho_eff + 3 * p_eff
    dominant_minus = rho_eff - p_eff
    dominant_plus = rho_eff + p_eff
    _record(
        checks,
        "energy_condition_boundaries",
        _is_zero(weak.subs(x, 1))
        and _is_zero(null.subs(x, (1 + w_nonnegative) / 2))
        and _is_zero(strong.subs(x, (1 + 3 * w_nonnegative) / 4))
        and _is_zero(dominant_minus - (1 - w_nonnegative) * rho_positive)
        and _is_zero(dominant_plus - null),
        [
            weak.subs(x, 1),
            null.subs(x, (1 + w_nonnegative) / 2),
            strong.subs(x, (1 + 3 * w_nonnegative) / 4),
            dominant_minus - (1 - w_nonnegative) * rho_positive,
            dominant_plus - null,
        ],
        "WEC x<=1, NEC x<=(1+w)/2, SEC x<=(1+3w)/4, DEC adds the NEC for 0<=w<=1",
    )
    causal = w_nonnegative * (1 + w_nonnegative) / 2
    _record(
        checks,
        "causal_bound_stricter_than_null_and_strong",
        _is_zero(
            ((1 + w_nonnegative) / 2 - causal)
            - (1 - w_nonnegative) * (1 + w_nonnegative) / 2
        )
        and _is_zero(
            ((1 + 3 * w_nonnegative) / 4 - causal)
            - (1 - w_nonnegative) * (1 + 2 * w_nonnegative) / 4
        ),
        [
            (1 + w_nonnegative) / 2 - causal,
            (1 + 3 * w_nonnegative) / 4 - causal,
        ],
        "for 0<=w<1 the causal bound is stricter than both NEC and SEC",
    )

    # 9. Contraction scaling of x=q/rho.
    scale = sp.symbols("a", positive=True)
    x0 = sp.symbols("x0", positive=True)
    x_of_a = x0 * scale ** (-3 * (1 - w))
    _record(
        checks,
        "x_scaling_during_contraction",
        _is_zero(sp.diff(x_of_a, scale) + 3 * (1 - w) * x_of_a / scale),
        sp.factor(sp.diff(x_of_a, scale) + 3 * (1 - w) * x_of_a / scale),
        "for 0<=w<1, dx/da<0, so x increases as a decreases",
    )

    # 10. Closed turning point written with y=rho_eff/rho.
    y = sp.symbols("y", positive=True)
    y_causal_min = 1 - w * (1 + w) / 2
    y_bounce_max = 1 - (1 + 3 * w) / 4
    _record(
        checks,
        "closed_turn_causal_and_bounce_ranges_do_not_overlap",
        _is_zero((y_causal_min - y_bounce_max) - (1 - w) * (1 + 2 * w) / 4),
        y_causal_min - y_bounce_max,
        "for 0<=w<1, the causal lower bound on y exceeds the bounce upper bound",
    )

    # 11. Separate Dirac-spinor branch.
    q_D = sp.symbols("q_D", positive=True)
    W_D = (1 + w) * rho
    dirac_time = sp.Matrix([[1, 0, 0], [-q_prime, 1, 0], [0, 0, W_D]])
    dirac_space = sp.Matrix([[0, 0, n], [0, 0, W_D], [q_prime, w, 0]])
    dirac_determinant = sp.factor((dirac_space - lam * dirac_time).det())
    dirac_selected = sp.factor(dirac_determinant.subs(q_prime, 2 * q_D / n))
    dirac_target = lam * (-W_D * lam**2 + (1 + w) * (w * rho + 2 * q_D))
    _record(
        checks,
        "dirac_branch_principal_determinant",
        _is_zero(dirac_selected - dirac_target),
        dirac_selected - dirac_target,
        "p_eff=p+q_D and rho_eff=rho-q_D give W_D=(1+w)rho",
    )
    dirac_speed_squared = w + 2 * q_D / rho
    _record(
        checks,
        "dirac_branch_sound_speed",
        _is_zero(
            dirac_speed_squared
            - ((1 + w) * (w * rho + 2 * q_D)) / ((1 + w) * rho)
        ),
        dirac_speed_squared - ((1 + w) * (w * rho + 2 * q_D)) / ((1 + w) * rho),
    )
    w_nonneg = sp.symbols("w", nonnegative=True)
    x_D_nonneg = sp.symbols("x_D", nonnegative=True)
    dirac_acceleration_coefficient = (1 + 3 * w_nonneg) + 2 * x_D_nonneg
    _record(
        checks,
        "dirac_acceleration_positive_for_nonnegative_w",
        bool(sp.ask(sp.Q.positive(dirac_acceleration_coefficient))),
        dirac_acceleration_coefficient,
        "the coefficient of -kappa*rho/6 is positive, so a''<0 for w>=0 and q_D>=0",
    )

    # 12. FLRW geometry and the acceleration identity from constraint plus
    #     conservation, independently of the spatial Einstein equation sign.
    mixed_einstein, metric, inverse, t, k, a, N = _flrw_einstein_tensor()
    G_tt = sp.simplify(mixed_einstein[0, 0])
    H = sp.Function("H")(t)
    H_from_metric = sp.diff(a, t) / (N * a)
    _record(
        checks,
        "flrw_Gtt_from_metric",
        _is_zero(G_tt - 3 * (H_from_metric**2 + k / a**2)),
        G_tt - 3 * (H_from_metric**2 + k / a**2),
        "G^t_t=3*(H^2+k/a^2) in the project signature",
    )
    rho_f = sp.Function("rho")(t)
    p_f = sp.Function("p")(t)
    addot = sp.symbols("a_ddot")
    constraint = H**2 + k / a**2 - kappa * rho_f / 3
    differentiated = sp.diff(constraint, t)
    differentiated = differentiated.subs(sp.diff(rho_f, t), -3 * H * (rho_f + p_f))
    differentiated = differentiated.subs(sp.diff(a, t), a * H)
    differentiated = differentiated.subs(sp.diff(H, t), addot / a - H**2)
    acceleration_solutions = sp.solve(sp.Eq(differentiated, 0), addot / a)
    acceleration_from_constraint = sp.factor(
        acceleration_solutions[0].subs(H**2, kappa * rho_f / 3 - k / a**2)
    )
    _record(
        checks,
        "acceleration_from_constraint_and_conservation",
        _is_zero(acceleration_from_constraint + kappa * (rho_f + 3 * p_f) / 6),
        acceleration_from_constraint + kappa * (rho_f + 3 * p_f) / 6,
        "differentiating H^2+k/a^2=kappa*rho/3 and using rho_dot=-3H(rho+p) gives a_ddot/a=-(kappa/6)(rho+3p)",
    )

    # 13. Center behavior of the transverse expansion.
    r = sp.symbols("r", positive=True)
    R1 = sp.Function("R1")(t)
    areal_radius = R1 * r
    H_perp = sp.diff(areal_radius, t) / areal_radius
    _record(
        checks,
        "center_transverse_expansion",
        _is_zero(H_perp - sp.diff(R1, t) / R1),
        H_perp - sp.diff(R1, t) / R1,
        "a central areal turn requires R1_dot=0 with R1>0; R1=0 would be a caustic, not a regular center",
    )

    # 14. Homogeneous FLRW curvature at a turning point.
    rho_eff_f = sp.symbols("rho_eff", real=True)
    p_eff_f = sp.symbols("p_eff", real=True)
    acceleration_turn = -kappa * (rho_eff_f + 3 * p_eff_f) / 6
    inverse_a_squared = kappa * rho_eff_f / 3
    ricci_turn = sp.simplify(-6 * (acceleration_turn + inverse_a_squared))
    kretschmann_turn = sp.simplify(
        12 * (acceleration_turn**2 + inverse_a_squared**2)
    )
    _record(
        checks,
        "flrw_curvature_at_turning_point",
        _is_zero(ricci_turn - kappa * (3 * p_eff_f - rho_eff_f))
        and _is_zero(
            kretschmann_turn
            - (
                kappa**2 * (rho_eff_f + 3 * p_eff_f) ** 2 / 3
                + 4 * kappa**2 * rho_eff_f**2 / 3
            )
        ),
        [
            ricci_turn - kappa * (3 * p_eff_f - rho_eff_f),
            kretschmann_turn
            - (
                kappa**2 * (rho_eff_f + 3 * p_eff_f) ** 2 / 3
                + 4 * kappa**2 * rho_eff_f**2 / 3
            ),
        ],
        "finite values at one instant are necessary but not sufficient for a regular spacetime",
    )

    failures = [name for name, item in checks.items() if item["status"] != "PASS"]
    return {
        "audit_id": "V9-INDEPENDENT-SYMBOLIC-001",
        "phase": 9,
        "independent": True,
        "imports_historical_validation": False,
        "solver_implemented": False,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks": checks,
        "failed_checks": failures,
        "status": "PASS" if not failures else "FAIL",
        "scope": (
            "symbolic matter-block, homogeneous acceleration, parameter-space, "
            "Dirac-branch, center, and local curvature identities only; no "
            "spacetime integration or collapse solver"
        ),
        "interpretation": (
            "The selected reduced inequalities are internally consistent and the "
            "causal bound precedes the positive-acceleration threshold for "
            "0<=w<1. This does not establish a dynamical collapse or bounce."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    result = run_audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": result["status"], "output": str(args.output)}))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
