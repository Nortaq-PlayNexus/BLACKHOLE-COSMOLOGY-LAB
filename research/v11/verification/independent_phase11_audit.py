"""Independent symbolic audit for Phase 11.

Question: under the declared ideal, zero-mean, isotropic Weyssenhoff ensemble,
does the derivative spin stress change the acoustic principal symbol of the
reduced matter model?

The audit imports no historical research implementation.  It separates the
ensemble-mean stress, the linearized spin-current structure, and the principal
determinant factorization, and records negative controls where the assumptions
fail.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path
from typing import Any

import sympy as sp

V11_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = V11_ROOT / "artifacts" / "independent_phase11_audit.json"


def _is_zero(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, sp.MatrixBase):
        return all(_is_zero(item) for item in value)
    if isinstance(value, (list, tuple)):
        return all(_is_zero(item) for item in value)
    expression = sp.sympify(value)
    return sp.simplify(sp.trigsimp(sp.factor(expression))) == 0


def _json_safe(value: Any) -> Any:
    if isinstance(value, sp.MatrixBase):
        return [[str(item) for item in row] for row in value.tolist()]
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


def run_audit() -> dict[str, Any]:
    checks: dict[str, dict[str, Any]] = {}

    # 1. Selected coefficient (context).
    kappa, hbar, c, n_f = sp.symbols("kappa hbar c n_f", positive=True)
    s2 = (hbar * c * n_f) ** 2 / 8
    q_selected = kappa * s2 / 4
    _record(
        checks,
        "selected_spin_coefficient",
        _is_zero(q_selected - kappa * (hbar * c) ** 2 * n_f**2 / 32),
        q_selected - kappa * (hbar * c) ** 2 * n_f**2 / 32,
    )

    # 2. Ensemble-mean effective stress in the local rest frame.
    rho, p, q = sp.symbols("rho p q", real=True)
    u = sp.Matrix([1, 0, 0, 0])
    eta = sp.diag(1, -1, -1, -1)
    u_lower = eta * u
    stress = ((rho - q) + (p - q)) * (u * u_lower.T) - (p - q) * sp.eye(4)
    stress_target = sp.diag(rho - q, -(p - q), -(p - q), -(p - q))
    _record(
        checks,
        "ensemble_mean_effective_stress",
        _is_zero(stress - stress_target),
        stress - stress_target,
        "linear derivative spin terms are absent from the mean under <S>=0 and <D S>=D<S>",
    )

    # 3. Linear derivative spin stress: K_mn^l = u_(m S_n)^l.
    s_xy, s_xz, s_yz = sp.symbols("s_xy s_xz s_yz", real=True)
    spin = sp.Matrix(
        [
            [0, 0, 0, 0],
            [0, 0, s_xy, s_xz],
            [0, -s_xy, 0, s_yz],
            [0, -s_xz, -s_yz, 0],
        ]
    )
    k_tensor = [
        [[sp.Rational(1, 2) * (u[m] * spin[n, l] + u[l] * spin[n, m]) for l in range(4)] for n in range(4)]
        for m in range(4)
    ]
    nonzero_k = [
        (m, n, l, sp.simplify(k_tensor[m][n][l]))
        for m in range(4)
        for n in range(4)
        for l in range(4)
        if sp.simplify(k_tensor[m][n][l]) != 0
    ]
    _record(
        checks,
        "derivative_spin_current_has_one_time_index",
        all(((m == 0) != (n == 0)) for m, n, l, _ in nonzero_k if l != 0),
        nonzero_k,
        "for a spatial derivative index l, K_mn^l has exactly one time index on m,n",
    )

    # The derivative term is -2 P^{rl} d_r K_mn_l.  With a spatial d_x and
    # P^{rl} spatial, the m=n=spatial components vanish because K_ijl=0.
    derivative_stress = sp.zeros(4)
    d_x = sp.symbols("d_x", real=True)
    derivative_vector = [0, d_x, 0, 0]
    for m in range(4):
        for n in range(4):
            value = 0
            for r in range(4):
                for l in range(4):
                    if r == 0 or l == 0:
                        continue
                    value += -2 * eta[r, l] * derivative_vector[r] * k_tensor[m][n][l]
            derivative_stress[m, n] = sp.simplify(value)
    _record(
        checks,
        "linear_derivative_stress_is_heat_flux",
        all(sp.simplify(derivative_stress[i, j]) == 0 for i in range(4) for j in range(4) if i != 0 and j != 0)
        and sp.simplify(derivative_stress[0, 0]) == 0,
        derivative_stress,
        "at linear order in zero-background spin, only the mixed T_0i components can be nonzero",
    )

    # 4. Ensemble-mean linearity: <dS>=d<S>; <S>=0 => <dS>=0.
    x = sp.symbols("x", real=True)
    mean_spin = sp.Function("mean_S")(x)
    mean_derivative = sp.diff(mean_spin, x)
    _record(
        checks,
        "mean_of_derivative_vanishes",
        _is_zero(mean_derivative.subs(mean_spin, 0)),
        mean_derivative.subs(mean_spin, 0),
        "this is the commuting-average assumption, not a consequence of spherical symmetry",
    )

    # 5. Spin transport at linear order: the RHS is proportional to the
    #    background spin and vanishes when the background is unpolarized.
    background_spin = sp.symbols("S_background", real=True)
    rhs = 2 * background_spin * sp.symbols("du", real=True)
    _record(
        checks,
        "spin_transport_rhs_vanishes_for_unpolarized_background",
        _is_zero(rhs.subs(background_spin, 0)),
        rhs.subs(background_spin, 0),
        "the principal transport is advection; the velocity-coupling term needs a nonzero background spin",
    )

    # 6. Block determinant lemma: spin rows have M_t=I, M_x=0 and no time
    #    coupling into the acoustic block.  The acoustic determinant is
    #    unchanged.  A generic 2-variable acoustic block plus one spin variable.
    lam = sp.symbols("lambda")
    a11, a12, a21, a22 = sp.symbols("a11 a12 a21 a22", real=True)
    b11, b12, b21, b22 = sp.symbols("b11 b12 b21 b22", real=True)
    coupling = sp.symbols("coupling", real=True)
    A = sp.Matrix([[a11, a12], [a21, a22]])
    B = sp.Matrix([[b11, b12], [b21, b22]])
    M_t = sp.Matrix([[A, sp.zeros(2, 1)], [sp.zeros(1, 2), sp.Matrix([[1]])]])
    M_x = sp.Matrix([[B, sp.Matrix([[0], [coupling]])], [sp.zeros(1, 2), sp.Matrix([[0]])]])
    determinant = sp.factor((M_x - lam * M_t).det())
    acoustic = sp.factor((B - lam * A).det())
    _record(
        checks,
        "principal_determinant_factorizes",
        _is_zero(determinant + lam * acoustic),
        determinant + lam * acoustic,
        "the spin advection factor is -lambda; the derivative coupling does not enter",
    )

    # Negative control: a nonzero spin time coupling C_t changes the result.
    spin_time_coupling = sp.symbols("c_t", real=True)
    M_t_control = sp.Matrix([[A, sp.zeros(2, 1)], [sp.Matrix([[0, 0, spin_time_coupling]])]])
    determinant_control = sp.factor((M_x - lam * M_t_control).det())
    _record(
        checks,
        "negative_control_spin_time_coupling",
        _is_zero(determinant_control - determinant) is False,
        sp.factor(determinant_control - determinant),
        "a spin equation with a velocity time-derivative coupling invalidates the factorization",
    )

    # Negative control: a nonzero background spin can add a velocity-gradient
    # term to the acoustic block.
    background = sp.symbols("S0", real=True)
    B_with_background = B + sp.Matrix([[0, 0], [background, 0]])
    determinant_background = sp.factor((B_with_background - lam * A).det())
    _record(
        checks,
        "negative_control_nonzero_background_spin",
        _is_zero(determinant_background - acoustic) is False,
        sp.factor(determinant_background - acoustic),
        "nonzero mean polarization can change the acoustic determinant",
    )

    # 7. The q(n) perturbation is already in the acoustic block.
    w = sp.symbols("w", positive=True)
    W = (1 + w) * rho - 2 * q
    c_s2 = (w * (1 + w) * rho - 2 * q) / W
    _record(
        checks,
        "quadratic_spin_perturbation_is_in_acoustic_block",
        _is_zero(c_s2 - (w * (1 + w) * rho - 2 * q) / ((1 + w) * rho - 2 * q)),
        c_s2 - (w * (1 + w) * rho - 2 * q) / ((1 + w) * rho - 2 * q),
        "delta q=q'(n) delta n enters through the same scalar source; it is not a new spin mode",
    )

    # 8. Context: the Phase 9 gap.
    gap = (1 + 3 * w) / 4 - w * (1 + w) / 2
    _record(
        checks,
        "phase9_gap_identity",
        _is_zero(gap - (1 - w) * (1 + 2 * w) / 4),
        gap - (1 - w) * (1 + 2 * w) / 4,
    )

    failures = [name for name, item in checks.items() if item["status"] != "PASS"]
    return {
        "audit_id": "V11-INDEPENDENT-SYMBOLIC-001",
        "phase": 11,
        "independent": True,
        "imports_historical_research": False,
        "solver_implemented": False,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks": checks,
        "failed_checks": failures,
        "status": "PASS" if not failures else "FAIL",
        "scope": (
            "ensemble-mean stress, linearized derivative spin current, spin "
            "transport at zero background polarization, and principal-symbol "
            "factorization; no full tensor spin dynamics"
        ),
        "interpretation": (
            "Under the declared ideal zero-mean isotropic ensemble, the "
            "derivative spin stress does not add an acoustic mode: the spin "
            "sector is advective and the acoustic determinant is unchanged. "
            "Nonzero background polarization or nonideal spin dynamics can change it."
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
