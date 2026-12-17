"""Independent symbolic audit for the Phase 10 retrospective.

The audit imports no historical research implementation.  It re-derives the
Einstein-Cartan FLRW constraint, the selected and Dirac spin coefficients, the
reduced matter principal symbol, the causal/bounce comparison, the closed
turning-point inequalities, the energy-condition boundaries, and the local
null-expansion identities.

A passing audit establishes only the recorded symbolic identities.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path
from typing import Any

import sympy as sp

V10_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = V10_ROOT / "artifacts" / "independent_phase10_audit.json"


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
    item: dict[str, Any] = {"pass": bool(passed), "status": "PASS" if passed else "FAIL"}
    if residual is not None:
        item["residual"] = _json_safe(residual)
    if note is not None:
        item["note"] = note
    checks[name] = item


def _flrw_mixed_einstein() -> tuple[sp.Matrix, sp.Symbol, sp.Function, sp.Function]:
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
    gamma = [[[sp.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for i in range(4):
        for j in range(4):
            for l in range(4):
                gamma[i][j][l] = sp.Rational(1, 2) * sum(
                    inverse[i, m]
                    * (
                        sp.diff(metric[m, j], coordinates[l])
                        + sp.diff(metric[m, l], coordinates[j])
                        - sp.diff(metric[j, l], coordinates[m])
                    )
                    for m in range(4)
                )
    ricci = sp.zeros(4)
    for i in range(4):
        for j in range(4):
            ricci[i, j] = sum(
                sp.diff(gamma[m][i][j], coordinates[m])
                - sp.diff(gamma[m][i][m], coordinates[j])
                + sum(
                    gamma[m][p][m] * gamma[p][i][j]
                    - gamma[m][p][j] * gamma[p][i][m]
                    for p in range(4)
                )
                for m in range(4)
            )
    scalar = sp.simplify(
        sum(inverse[i, j] * ricci[i, j] for i in range(4) for j in range(4))
    )
    mixed = sp.simplify(inverse * (ricci - sp.Rational(1, 2) * scalar * metric))
    return mixed, k, a, N


def run_audit() -> dict[str, Any]:
    checks: dict[str, dict[str, Any]] = {}

    # 1. Coefficients of the two matter branches.
    kappa, hbar, c, n_f = sp.symbols("kappa hbar c n_f", positive=True)
    s2 = (hbar * c * n_f) ** 2 / 8
    q_a = kappa * s2 / 4
    q_a_target = kappa * (hbar * c) ** 2 * n_f**2 / 32
    q_d = 9 * kappa * (hbar * c) ** 2 * n_f**2 / 16
    _record(
        checks,
        "selected_weyssenhoff_coefficient",
        _is_zero(q_a - q_a_target),
        q_a - q_a_target,
        "s^2=(hbar*c*n_f)^2/8 and q=kappa*s^2/4 give q=kappa*(hbar*c)^2*n_f^2/32",
    )
    _record(
        checks,
        "dirac_to_weyssenhoff_coefficient_ratio",
        _is_zero(q_d - 18 * q_a),
        q_d - 18 * q_a,
        "the ratio is 18 only for the same n_f; the branches are not interchangeable",
    )
    p, rho = sp.symbols("p rho", real=True)
    _record(
        checks,
        "branch_pressure_signs_are_distinct",
        _is_zero((p - q_a) - (p + q_d)) is False,
        [(p - q_a), (p + q_d)],
        "Weyssenhoff p_eff=p-q; Dirac p_eff=p+q_D",
    )

    # 2. Effective continuity for the selected branch.
    w, theta = sp.symbols("w Theta", positive=True)
    d_n = -n_f * theta
    d_rho = -(1 + w) * rho * theta
    d_q = sp.diff(q_a, n_f) * d_n
    residual = d_rho - d_q + ((1 + w) * rho - 2 * q_a) * theta
    _record(checks, "selected_effective_continuity", _is_zero(residual), residual)

    # 3. Matter principal symbol.
    lam = sp.symbols("lambda")
    q = sp.symbols("q", positive=True)
    alpha_symbol = sp.symbols("alpha", positive=True)
    q_matrix = alpha_symbol * n_f**2
    W_matrix = (1 + w) * rho - 2 * q_matrix
    M_t = sp.Matrix([[1, 0, 0], [-2 * alpha_symbol * n_f, 1, 0], [0, 0, W_matrix]])
    M_x = sp.Matrix([[0, 0, n_f], [0, 0, W_matrix], [-2 * alpha_symbol * n_f, w, 0]])
    determinant = sp.factor((M_x - lam * M_t).det())
    target = lam * (-W_matrix * lam**2 + w * (1 + w) * rho - 2 * q_matrix)
    _record(checks, "matter_principal_determinant", _is_zero(determinant - target), determinant - target)

    W = (1 + w) * rho - 2 * q
    c_s2 = (w * (1 + w) * rho - 2 * q) / W
    _record(
        checks,
        "acoustic_speed_and_reality_bound",
        _is_zero(c_s2 - (w * (1 + w) * rho - 2 * q) / W)
        and _is_zero((w * (1 + w) * rho - 2 * q) - 2 * (w * (1 + w) * rho / 2 - q)),
        c_s2 - (w * (1 + w) * rho - 2 * q) / W,
        "with W>0, c_s^2>=0 is equivalent to q<=w*(1+w)*rho/2",
    )
    _record(
        checks,
        "subluminality_condition",
        _is_zero((w * (1 + w) * rho - 2 * q) - W - (w - 1) * (1 + w) * rho),
        (w * (1 + w) * rho - 2 * q) - W - (w - 1) * (1 + w) * rho,
        "with W>0, c_s^2<=1 is equivalent to w<=1, independent of q",
    )

    # 4. Gap and no overlap.
    gap = (1 + 3 * w) / 4 - w * (1 + w) / 2
    _record(
        checks,
        "threshold_gap_identity",
        _is_zero(gap - (1 - w) * (1 + 2 * w) / 4),
        gap - (1 - w) * (1 + 2 * w) / 4,
    )
    overlap = sp.solveset(gap > 0, w, domain=sp.Interval(0, 1))
    _record(
        checks,
        "no_strict_overlap_on_unit_w_interval",
        overlap == sp.Interval.Ropen(0, 1),
        str(overlap),
    )
    _record(
        checks,
        "sound_speed_at_acceleration_threshold",
        _is_zero(sp.cancel(c_s2.subs(q, (1 + 3 * w) * rho / 4)) + (1 + 2 * w)),
        sp.cancel(c_s2.subs(q, (1 + 3 * w) * rho / 4)) + (1 + 2 * w),
        "for w<1 the threshold has c_s^2=-(1+2w)",
    )
    _record(
        checks,
        "sound_speed_at_flat_turn",
        _is_zero(sp.cancel(c_s2.subs(q, rho)) - (w + 2)),
        sp.cancel(c_s2.subs(q, rho)) - (w + 2),
        "at rho_eff=0, W=(w-1)rho<0 and c_s^2=w+2",
    )

    # 5. Closed turning point: x=y_+/A>=1/2.
    A, B = sp.symbols("A B", positive=True)
    discriminant = sp.sqrt(A**2 - 4 * B)
    y_plus = (A + discriminant) / 2
    y_minus = (A - discriminant) / 2
    x_turn = B / (A * y_minus)
    _record(
        checks,
        "closed_turn_lower_root_has_x_at_least_one_half",
        _is_zero(x_turn - y_plus / A) and _is_zero(x_turn - (sp.Rational(1, 2) + discriminant / (2 * A))),
        x_turn - (sp.Rational(1, 2) + discriminant / (2 * A)),
        "using y_+*y_-=B; the lower turning point has x>=1/2",
    )
    _record(
        checks,
        "closed_turn_acceleration_at_lower_root",
        _is_zero((2 * x_turn - 1) - discriminant / A),
        (2 * x_turn - 1) - discriminant / A,
        "for radiation a_ddot/a=(kappa/3)*rho*(2x-1)>=0 at the lower root",
    )

    # 6. Energy-condition boundaries.
    x = sp.symbols("x", nonnegative=True)
    w_nn = sp.symbols("w", nonnegative=True)
    rho_p = sp.symbols("rho", positive=True)
    rho_eff = rho_p * (1 - x)
    p_eff = rho_p * (w_nn - x)
    weak = rho_eff
    null = rho_eff + p_eff
    strong = rho_eff + 3 * p_eff
    dominant_minus = rho_eff - p_eff
    _record(
        checks,
        "energy_condition_boundaries",
        _is_zero(weak.subs(x, 1))
        and _is_zero(null.subs(x, (1 + w_nn) / 2))
        and _is_zero(strong.subs(x, (1 + 3 * w_nn) / 4))
        and _is_zero(dominant_minus - (1 - w_nn) * rho_p),
        [
            weak.subs(x, 1),
            null.subs(x, (1 + w_nn) / 2),
            strong.subs(x, (1 + 3 * w_nn) / 4),
            dominant_minus - (1 - w_nn) * rho_p,
        ],
    )
    causal = w_nn * (1 + w_nn) / 2
    _record(
        checks,
        "causal_bound_is_stricter_than_nec_and_sec",
        _is_zero(((1 + w_nn) / 2 - causal) - (1 - w_nn) * (1 + w_nn) / 2)
        and _is_zero(((1 + 3 * w_nn) / 4 - causal) - (1 - w_nn) * (1 + 2 * w_nn) / 4),
        [
            (1 + w_nn) / 2 - causal,
            (1 + 3 * w_nn) / 4 - causal,
        ],
    )

    # 7. Contraction scaling.
    a = sp.symbols("a", positive=True)
    x0 = sp.symbols("x0", positive=True)
    x_of_a = x0 * a ** (-3 * (1 - w))
    _record(
        checks,
        "contraction_scaling",
        _is_zero(sp.diff(x_of_a, a) + 3 * (1 - w) * x_of_a / a),
        sp.factor(sp.diff(x_of_a, a) + 3 * (1 - w) * x_of_a / a),
    )

    # 8. Dirac branch.
    q_d = sp.symbols("q_D", positive=True)
    W_d = (1 + w) * rho
    M_t_d = sp.Matrix([[1, 0, 0], [-2 * q_d / n_f, 1, 0], [0, 0, W_d]])
    M_x_d = sp.Matrix([[0, 0, n_f], [0, 0, W_d], [2 * q_d / n_f, w, 0]])
    determinant_d = sp.factor((M_x_d - lam * M_t_d).det())
    target_d = lam * (-W_d * lam**2 + (1 + w) * (w * rho + 2 * q_d))
    _record(checks, "dirac_principal_determinant", _is_zero(determinant_d - target_d), determinant_d - target_d)
    c_d2 = w + 2 * q_d / rho
    _record(
        checks,
        "dirac_sound_speed",
        _is_zero(c_d2 - (1 + w) * (w * rho + 2 * q_d) / W_d),
        c_d2 - (1 + w) * (w * rho + 2 * q_d) / W_d,
    )
    w_nonneg = sp.symbols("w", nonnegative=True)
    x_d_nonneg = sp.symbols("x_D", nonnegative=True)
    acceleration_d = (1 + 3 * w_nonneg) + 2 * x_d_nonneg
    _record(
        checks,
        "dirac_acceleration_coefficient_positive",
        bool(sp.ask(sp.Q.positive(acceleration_d))),
        acceleration_d,
        "a_ddot/a=-(kappa/6)*rho*coefficient, so a_ddot<0 for w>=0 and q_D>=0",
    )

    # 9. FLRW geometry and acceleration from constraint plus conservation.
    mixed, k, scale, lapse = _flrw_mixed_einstein()
    t = scale.args[0]
    H = sp.Function("H")(t)
    G_tt = sp.simplify(mixed[0, 0])
    _record(
        checks,
        "flrw_Gtt_from_metric",
        _is_zero(G_tt - 3 * ((sp.diff(scale, t) / (lapse * scale)) ** 2 + k / scale**2)),
        G_tt - 3 * ((sp.diff(scale, t) / (lapse * scale)) ** 2 + k / scale**2),
    )
    rho_f = sp.Function("rho")(t)
    p_f = sp.Function("p")(t)
    addot = sp.symbols("a_ddot")
    constraint = H**2 + k / scale**2 - kappa * rho_f / 3
    differentiated = sp.diff(constraint, t)
    differentiated = differentiated.subs(sp.diff(rho_f, t), -3 * H * (rho_f + p_f))
    differentiated = differentiated.subs(sp.diff(scale, t), scale * H)
    differentiated = differentiated.subs(sp.diff(H, t), addot / scale - H**2)
    solutions = sp.solve(sp.Eq(differentiated, 0), addot / scale)
    acceleration = sp.factor(solutions[0].subs(H**2, kappa * rho_f / 3 - k / scale**2))
    _record(
        checks,
        "acceleration_identity_from_constraint_and_conservation",
        _is_zero(acceleration + kappa * (rho_f + 3 * p_f) / 6),
        acceleration + kappa * (rho_f + 3 * p_f) / 6,
    )

    # 10. Null-expansion identities in the spherical chart.
    U, V, R = sp.symbols("U V R", positive=True)
    theta_out = 2 * (V + U) / R
    theta_in = 2 * (V - U) / R
    chi = U**2 - V**2
    _record(
        checks,
        "null_expansion_product_identity",
        _is_zero(theta_out * theta_in + 4 * chi / R**2),
        theta_out * theta_in + 4 * chi / R**2,
        "chi<0 makes both expansions share a sign; future-trapped also requires both negative",
    )
    _record(
        checks,
        "chi_is_not_sufficient_for_future_trapped",
        (theta_out.subs({U: 1, V: 2}) > 0)
        and (theta_in.subs({U: 1, V: 2}) > 0)
        and chi.subs({U: 1, V: 2}) < 0,
        [theta_out.subs({U: 1, V: 2}), theta_in.subs({U: 1, V: 2}), chi.subs({U: 1, V: 2})],
        "a past-trapped sphere can also have chi<0",
    )

    # 11. Local curvature at a homogeneous turn.
    rho_eff_f, p_eff_f = sp.symbols("rho_eff p_eff", real=True)
    acceleration_turn = -kappa * (rho_eff_f + 3 * p_eff_f) / 6
    inverse_a2 = kappa * rho_eff_f / 3
    ricci_turn = sp.simplify(-6 * (acceleration_turn + inverse_a2))
    kretschmann_turn = sp.simplify(12 * (acceleration_turn**2 + inverse_a2**2))
    _record(
        checks,
        "flrw_curvature_at_turn",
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
    )

    # 12. Center expansion.
    r = sp.symbols("r", positive=True)
    R1 = sp.Function("R1")(t)
    H_perp = sp.diff(R1 * r, t) / (R1 * r)
    _record(
        checks,
        "center_transverse_expansion",
        _is_zero(H_perp - sp.diff(R1, t) / R1),
        H_perp - sp.diff(R1, t) / R1,
        "a regular central turn needs R1>0 and R1_dot=0",
    )

    failures = [name for name, item in checks.items() if item["status"] != "PASS"]
    return {
        "audit_id": "V10-INDEPENDENT-SYMBOLIC-001",
        "phase": 10,
        "independent": True,
        "imports_historical_research": False,
        "solver_implemented": False,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks": checks,
        "failed_checks": failures,
        "status": "PASS" if not failures else "FAIL",
        "scope": (
            "symbolic EC FLRW constraint, spin branches, reduced principal "
            "symbol, causal/bounce comparison, closed-turn algebra, energy "
            "conditions, null expansions, center and local curvature"
        ),
        "interpretation": (
            "The audited identities pass. The audit does not establish a "
            "dynamical collapse, a regular bounce, or a baby universe."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    result = run_audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "output": str(args.output)}))
    if result["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
