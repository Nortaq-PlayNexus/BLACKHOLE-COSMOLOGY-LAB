"""Independent symbolic gate audit for Phase 8.

This module deliberately does not import production code or any Phase 3--7
validation module.  It reconstructs the displayed identities from the
definitions recorded in the Phase 8 reports and emits a compact JSON receipt.
It is an analytical audit, not a spacetime evolution solver.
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


def _is_zero(expr: Any) -> bool:
    """Return a conservative symbolic-zero decision."""

    simplified = sp.simplify(sp.trigsimp(expr))
    return simplified == 0 or simplified.is_zero is True


def _record(
    checks: dict[str, dict[str, Any]],
    name: str,
    passed: bool,
    expression: Any = None,
    note: str | None = None,
) -> None:
    item: dict[str, Any] = {"status": "PASS" if passed else "FAIL"}
    if expression is not None:
        if isinstance(expression, (list, tuple)):
            display = [
                str(sp.simplify(sp.trigsimp(value))) for value in expression
            ]
        else:
            display = str(sp.simplify(sp.trigsimp(expression)))
        item["residual"] = display
    if note:
        item["note"] = note
    checks[name] = item


def _metric_objects() -> tuple[
    list[sp.Symbol],
    sp.Matrix,
    sp.Matrix,
    list[list[list[sp.Expr]]],
]:
    """Construct the diagonal spherical metric and Christoffel symbols."""

    t, r, theta, phi = sp.symbols("t r theta phi", real=True)
    coords = [t, r, theta, phi]
    N = sp.Function("N")(t, r)
    A = sp.Function("A")(t, r)
    R = sp.Function("R")(t, r)
    metric = sp.diag(N**2, -A**2, -R**2, -R**2 * sp.sin(theta) ** 2)
    inverse = sp.diag(
        N ** -2,
        -A ** -2,
        -R ** -2,
        -(R**2 * sp.sin(theta) ** 2) ** -1,
    )
    gamma: list[list[list[sp.Expr]]] = [
        [[sp.S.Zero for _ in range(4)] for _ in range(4)] for _ in range(4)
    ]
    for upper in range(4):
        for lower_a in range(4):
            for lower_b in range(4):
                gamma[upper][lower_a][lower_b] = sum(
                    inverse[upper, d]
                    * (
                        sp.diff(metric[d, lower_b], coords[lower_a])
                        + sp.diff(metric[d, lower_a], coords[lower_b])
                        - sp.diff(metric[lower_a, lower_b], coords[d])
                    )
                    / 2
                    for d in range(4)
                )
    return coords, metric, inverse, gamma


def _einstein_mixed(
    coords: list[sp.Symbol],
    metric_inverse: sp.Matrix,
    gamma: list[list[list[sp.Expr]]],
) -> list[list[sp.Expr]]:
    """Build the mixed Levi--Civita Einstein tensor directly."""

    ricci = [[sp.S.Zero for _ in range(4)] for _ in range(4)]
    for lower_a in range(4):
        for lower_b in range(4):
            value = sp.S.Zero
            for upper in range(4):
                value += (
                    sp.diff(gamma[upper][lower_a][lower_b], coords[upper])
                    - sp.diff(gamma[upper][lower_a][upper], coords[lower_b])
                )
                for inner in range(4):
                    value += (
                        gamma[upper][upper][inner]
                        * gamma[inner][lower_a][lower_b]
                        - gamma[upper][lower_b][inner]
                        * gamma[inner][lower_a][upper]
                    )
            ricci[lower_a][lower_b] = value

    scalar = sum(
        metric_inverse[a, b] * ricci[a][b]
        for a in range(4)
        for b in range(4)
    )
    mixed: list[list[sp.Expr]] = [[sp.S.Zero for _ in range(4)] for _ in range(4)]
    for upper in range(4):
        for lower in range(4):
            mixed[upper][lower] = sum(
                metric_inverse[upper, c] * ricci[c][lower] for c in range(4)
            ) - (scalar / 2 if upper == lower else sp.S.Zero)
    return mixed


def _source_divergence(
    coords: list[sp.Symbol],
    gamma: list[list[list[sp.Expr]]],
    source: sp.Matrix,
) -> list[sp.Expr]:
    """Compute the covariant divergence of a mixed source."""

    divergence: list[sp.Expr] = []
    for lower in range(4):
        value = sp.S.Zero
        for upper in range(4):
            value += sp.diff(source[upper, lower], coords[upper])
            for inner in range(4):
                value += (
                    gamma[upper][upper][inner] * source[inner, lower]
                    - gamma[inner][upper][lower] * source[upper, inner]
                )
        divergence.append(value)
    return divergence


def run_audit() -> dict[str, Any]:
    """Run every independent analytical check and return a JSON-safe result."""

    checks: dict[str, dict[str, Any]] = {}

    # Fixed project convention and spin correlation.
    kappa, hbar, c, nf, s2 = sp.symbols(
        "kappa hbar c n_f s2", nonzero=True
    )
    alpha = kappa * (hbar * c) ** 2 / 32
    s2_from_nf = (hbar * c * nf) ** 2 / 8
    q_from_s2 = kappa * s2_from_nf / 4
    q_from_nf = alpha * nf**2
    _record(
        checks,
        "selected_spin_coefficient",
        _is_zero(q_from_s2 - q_from_nf),
        q_from_s2 - q_from_nf,
        "q=kappa*s^2/4 with s^2=(hbar*c*n_f)^2/8",
    )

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
        "isotropic_spin_correlation_contraction",
        _is_zero(contraction - s2),
        contraction - s2,
    )

    # Scalar transport identities and the effective continuity identity.
    n, rho, w, theta_expansion, q = sp.symbols(
        "n rho w Theta q", nonzero=True
    )
    q_expr = alpha * n**2
    dn = -n * theta_expansion
    drho = -(1 + w) * rho * theta_expansion
    dq = sp.diff(q_expr, n) * dn
    effective_residual = (
        drho
        - dq
        + ((1 + w) * rho - 2 * q_expr) * theta_expansion
    )
    _record(checks, "particle_number_transport", _is_zero(dn + n * theta_expansion), dn + n * theta_expansion)
    _record(checks, "spin_correction_scaling", _is_zero(dq + 2 * q_expr * theta_expansion), dq + 2 * q_expr * theta_expansion)
    _record(
        checks,
        "effective_continuity_identity",
        _is_zero(effective_residual),
        effective_residual,
    )

    # Principal symbol of the explicitly reduced matter block.
    velocity = sp.symbols("v")
    lam = sp.symbols("lambda")
    q_matter = alpha * n**2
    W = (1 + w) * rho - 2 * q_matter
    matter_time = sp.Matrix(
        [
            [1, 0, 0],
            [-2 * alpha * n, 1, 0],
            [0, 0, W],
        ]
    )
    matter_space = sp.Matrix(
        [
            [0, 0, n],
            [0, 0, W],
            [-2 * alpha * n, w, 0],
        ]
    )
    determinant = sp.factor((matter_space - lam * matter_time).det())
    determinant_target = lam * (
        -lam**2 * W + w * (1 + w) * rho - 2 * q_matter
    )
    _record(
        checks,
        "reduced_matter_principal_determinant",
        _is_zero(determinant - determinant_target),
        determinant - determinant_target,
    )
    W_symbolic = (1 + w) * rho - 2 * q
    sound_speed = (w * (1 + w) * rho - 2 * q) / W_symbolic
    _record(
        checks,
        "zero_spin_sound_speed_limit",
        _is_zero(sound_speed.subs(q, 0) - w),
        sound_speed.subs(q, 0) - w,
    )

    # The raw/effective Euler equations cannot both be imposed generically.
    dp, dq_symbol, acceleration = sp.symbols("D_r_p D_r_q a_r")
    p_symbol = sp.symbols("p")
    raw_euler = dp + (rho + p_symbol) * acceleration
    effective_euler = (
        dp
        - dq_symbol
        + (rho + p_symbol - 2 * q) * acceleration
    )
    _record(
        checks,
        "raw_effective_euler_difference",
        _is_zero(
            raw_euler
            - effective_euler
            - (dq_symbol + 2 * q * acceleration)
        ),
        raw_euler - effective_euler - (dq_symbol + 2 * q * acceleration),
    )

    # Spherical geometry and general source divergence.
    coords, metric, inverse, gamma = _metric_objects()
    t, r, theta_coord, _phi = coords
    N = sp.Function("N")(t, r)
    A = sp.Function("A")(t, r)
    R = sp.Function("R")(t, r)
    rho_f = sp.Function("rho")(t, r)
    p_r = sp.Function("p_r")(t, r)
    p_t = sp.Function("p_t")(t, r)
    Q = sp.Function("Q")(t, r)
    D_t = lambda value: sp.diff(value, t) / N
    D_r = lambda value: sp.diff(value, r) / A
    U = sp.diff(R, r) / A
    H_r = sp.diff(A, t) / (N * A)
    H_perp = sp.diff(R, t) / (N * R)
    a_r = sp.diff(N, r) / (A * N)

    einstein = _einstein_mixed(coords, inverse, gamma)
    geometry_targets = [
        (1 - U**2) / R**2
        + H_perp**2
        + 2 * H_r * H_perp
        - 2 * D_r(U) / R,
        (1 - U**2) / R**2
        + 2 * D_t(H_perp)
        + 3 * H_perp**2
        - 2 * a_r * U / R,
        D_t(H_perp)
        + D_t(H_r)
        + H_perp**2
        + H_r**2
        + H_r * H_perp
        - D_r(U) / R
        - D_r(a_r)
        - a_r**2
        - a_r * U / R,
    ]
    geometry_components = [einstein[0][0], einstein[1][1], einstein[2][2]]
    for name, actual, target in zip(
        ("G^t_t", "G^r_r", "G^theta_theta"),
        geometry_components,
        geometry_targets,
    ):
        residual = sp.trigsimp(sp.factor(actual - target))
        _record(checks, f"geometry_{name}", _is_zero(residual), residual)

    mixed_target = -2 * A / (N * R) * (D_t(U) - a_r * R * H_perp)
    mixed_residual = sp.trigsimp(sp.factor(einstein[0][1] - mixed_target))
    _record(checks, "geometry_Gt_r", _is_zero(mixed_residual), mixed_residual)

    source = sp.Matrix(
        [
            [rho_f, -A * Q / N, 0, 0],
            [N * Q / A, -p_r, 0, 0],
            [0, 0, -p_t, 0],
            [0, 0, 0, -p_t],
        ]
    )
    divergence = _source_divergence(coords, gamma, source)
    conservation_targets = [
        N
        * (
            D_t(rho_f)
            + (rho_f + p_r) * H_r
            + 2 * (rho_f + p_t) * H_perp
            + D_r(Q)
            + 2 * Q * (U / R + a_r)
        ),
        -A
        * (
            D_t(Q)
            + 2 * Q * (H_r + H_perp)
            + D_r(p_r)
            + (rho_f + p_r) * a_r
            + 2 * (p_r - p_t) * U / R
        ),
    ]
    for index, target in enumerate(conservation_targets):
        residual = sp.trigsimp(sp.factor(divergence[index] - target))
        _record(
            checks,
            f"source_divergence_component_{index}",
            _is_zero(residual),
            residual,
        )
    _record(
        checks,
        "angular_source_divergence_zero",
        _is_zero(divergence[2]) and _is_zero(divergence[3]),
        [sp.trigsimp(divergence[2]), sp.trigsimp(divergence[3])],
    )

    # Homogeneous closed-FLRW specialization of the independently reconstructed
    # geometric formulas.
    scale = sp.Function("a")(t)
    homog_U = sp.cos(r)
    homog_H = sp.diff(scale, t) / scale
    homog_Dt_H = sp.diff(homog_H, t)
    homog_Dr_U = -sp.sin(r) / scale
    homogeneous_G00 = (
        (1 - homog_U**2) / (scale * sp.sin(r)) ** 2
        + homog_H**2
        + 2 * homog_H**2
        - 2 * homog_Dr_U / (scale * sp.sin(r))
    )
    homogeneous_target = 3 * (sp.diff(scale, t) ** 2 + 1) / scale**2
    _record(
        checks,
        "homogeneous_Gtt_reduction",
        _is_zero(homogeneous_G00 - homogeneous_target),
        homogeneous_G00 - homogeneous_target,
    )
    homogeneous_Grr = (
        (1 - homog_U**2) / (scale * sp.sin(r)) ** 2
        + 2 * homog_Dt_H
        + 3 * homog_H**2
    )
    homogeneous_pressure_target = (
        2 * sp.diff(scale, t, 2) / scale
        + (sp.diff(scale, t) / scale) ** 2
        + 1 / scale**2
    )
    _record(
        checks,
        "homogeneous_pressure_geometry_reduction",
        _is_zero(homogeneous_Grr - homogeneous_pressure_target),
        homogeneous_Grr - homogeneous_pressure_target,
    )

    # Spherical symmetry does not force an isotropic covariance.
    epsilon = sp.symbols("epsilon")
    sigma_parallel = s2 / 3 + 2 * epsilon
    sigma_perpendicular = s2 / 3 - epsilon
    covariance_trace = sigma_parallel + 2 * sigma_perpendicular
    covariance_difference = sigma_parallel - sigma_perpendicular
    _record(
        checks,
        "axisymmetric_covariance_same_scalar",
        _is_zero(covariance_trace - s2),
        covariance_trace - s2,
        "same scalar spin magnitude but unequal radial/tangential variances",
    )
    _record(
        checks,
        "axisymmetric_covariance_not_isotropic",
        _is_zero(covariance_difference.subs(epsilon, 1)) is False,
        covariance_difference,
    )

    # Center parity and regularity orders.
    r_symbol = sp.symbols("r", nonnegative=True)
    A2, R1, R3, Q1, P2 = sp.symbols("A2 R1 R3 Q1 P2", nonzero=True)
    A_center = 1 + A2 * r_symbol**2
    R_center = r_symbol + R3 * r_symbol**3
    U_center = sp.diff(R_center, r_symbol) / A_center
    Q_center = Q1 * r_symbol
    delta_p_center = P2 * r_symbol**2
    center_checks = [
        sp.limit(U_center, r_symbol, 0) - 1,
        sp.limit(Q_center / r_symbol, r_symbol, 0) - Q1,
        sp.limit(delta_p_center / r_symbol**2, r_symbol, 0) - P2,
    ]
    _record(
        checks,
        "regular_center_orders",
        all(_is_zero(item) for item in center_checks),
        center_checks,
    )

    # Compare the sufficient causal matter domain with the positive-acceleration
    # turning threshold.
    rho_positive, w_domain = sp.symbols("rho_positive w_domain", positive=True)
    sound_bound = w_domain * (1 + w_domain) * rho_positive / 2
    bounce_threshold = (1 + 3 * w_domain) * rho_positive / 4
    threshold_difference = sp.factor(bounce_threshold - sound_bound)
    expected_difference = (
        (1 - w_domain) * (1 + 2 * w_domain) * rho_positive / 4
    )
    _record(
        checks,
        "bounce_threshold_minus_sound_bound",
        _is_zero(threshold_difference - expected_difference),
        threshold_difference - expected_difference,
    )
    _record(
        checks,
        "radiation_thresholds",
        math.isclose(float(sound_bound.subs(w_domain, sp.Rational(1, 3)) / rho_positive), 2 / 9)
        and math.isclose(float(bounce_threshold.subs(w_domain, sp.Rational(1, 3)) / rho_positive), 1 / 2),
        [sound_bound.subs(w_domain, sp.Rational(1, 3)), bounce_threshold.subs(w_domain, sp.Rational(1, 3))],
    )

    failures = [name for name, item in checks.items() if item["status"] != "PASS"]
    return {
        "audit_id": "V8-INDEPENDENT-AUDIT-001",
        "phase": 8,
        "independent": True,
        "imports_historical_validation": False,
        "solver_implemented": False,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks": checks,
        "failed_checks": failures,
        "status": "PASS" if not failures else "FAIL",
        "interpretation": (
            "Analytical identities pass; this does not establish a dynamical "
            "collapse solver, bounce, horizon, or exterior."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="optional JSON output path",
    )
    args = parser.parse_args()
    result = run_audit()
    encoded = json.dumps(result, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    else:
        print(encoded)
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
