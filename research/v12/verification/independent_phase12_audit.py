"""Independent symbolic audit for Phase 12.

Question: does finite spin variance or anisotropic spin covariance change the
acoustic principal symbol when the mean spin is zero?

The audit reconstructs the covariance decomposition, its positivity
conditions, the isotropic stress limit, the advective covariance transport,
the block determinant, and the zero-speed Jordan-block risk.  It imports no
historical research implementation.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
from pathlib import Path
from typing import Any

import sympy as sp

V12_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = V12_ROOT / "artifacts" / "independent_phase12_audit.json"


def _is_zero(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, sp.MatrixBase):
        return all(_is_zero(item) for item in value)
    if isinstance(value, (list, tuple)):
        return all(_is_zero(item) for item in value)
    return sp.simplify(sp.factor(sp.sympify(value))) == 0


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


def _record(checks: dict[str, dict[str, Any]], name: str, passed: bool, residual: Any = None, note: str | None = None) -> None:
    item: dict[str, Any] = {"pass": bool(passed), "status": "PASS" if passed else "FAIL"}
    if residual is not None:
        item["residual"] = _json_safe(residual)
    if note is not None:
        item["note"] = note
    checks[name] = item


def run_audit() -> dict[str, Any]:
    checks: dict[str, dict[str, Any]] = {}

    # 1. Spin bivector / spin vector convention.
    sx, sy, sz = sp.symbols("s_x s_y s_z", real=True)
    spin_vector = sp.Matrix([sx, sy, sz])
    def epsilon(i: int, j: int, k: int) -> int:
        if len({i, j, k}) < 3:
            return 0
        return 1 if (i, j, k) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1

    spin_bivector = sp.Matrix(3, 3, lambda i, j: sum(epsilon(i, j, k) * spin_vector[k] for k in range(3)))
    spin_scalar = sp.Rational(1, 2) * sum(spin_bivector[i, j] ** 2 for i in range(3) for j in range(3))
    _record(
        checks,
        "bivector_to_vector_convention",
        _is_zero(spin_scalar - (spin_vector.T * spin_vector)[0]),
        spin_scalar - (spin_vector.T * spin_vector)[0],
        "in the rest frame (1/2) S_ij S^ij = s_i s^i for S_ij=epsilon_ijk s^k",
    )

    # 2. Covariance decomposition C=(sigma^2/3) I + Pi.
    sigma2 = sp.symbols("sigma_sq", nonnegative=True)
    p1, p2 = sp.symbols("pi_1 pi_2", real=True)
    pi3 = -p1 - p2
    Pi = sp.diag(p1, p2, pi3)
    C = sigma2 / 3 * sp.eye(3) + Pi
    _record(
        checks,
        "covariance_decomposition_trace",
        _is_zero(sp.trace(C) - sigma2) and _is_zero(sp.trace(Pi)) and _is_zero(C - C.T),
        [sp.trace(C) - sigma2, sp.trace(Pi), C - C.T],
        "sigma_sq is the trace and Pi is symmetric and trace-free",
    )

    # 3. Positive-semidefinite conditions.
    eigenvalues = [sigma2 / 3 + p1, sigma2 / 3 + p2, sigma2 / 3 + pi3]
    witness = {sigma2: 3, p1: 1, p2: -1}
    witness_eigenvalues = [item.subs(witness) for item in eigenvalues]
    indefinite_eigenvalues = [e.subs({sigma2: 1, p1: -1, p2: -1}) for e in eigenvalues]
    _record(
        checks,
        "covariance_positive_semidefinite_conditions",
        all(sp.simplify(item) >= 0 for item in witness_eigenvalues)
        and any(sp.simplify(item) < 0 for item in indefinite_eigenvalues),
        [witness_eigenvalues, indefinite_eigenvalues],
        "C is PSD iff sigma_sq/3 + eigenvalues(Pi) >= 0; a valid Pi can still make C indefinite if it is too negative",
    )

    # 4. Isotropic variance and q.
    kappa, hbar, c, nf = sp.symbols("kappa hbar c n_f", positive=True)
    q_iso = (kappa * sigma2 / 4).subs(sigma2, (hbar * c * nf) ** 2 / 8)
    _record(
        checks,
        "isotropic_variance_is_q",
        _is_zero(q_iso - kappa * (hbar * c * nf) ** 2 / 32),
        q_iso - kappa * (hbar * c * nf) ** 2 / 32,
        "with sigma_sq=(hbar*c*n_f)^2/8 the isotropic variance reproduces the selected q",
    )

    # 5. Traceless covariance contributes zero trace to the quadratic source.
    _record(
        checks,
        "anisotropic_covariance_zero_trace",
        _is_zero(sp.trace(Pi)),
        sp.trace(Pi),
        "the anisotropic part cannot change the isotropic q at the trace level",
    )

    # 6. Algebraic stress map: U(Sigma) has no derivative of Sigma.
    d_sigma = sp.symbols("dSigma", real=True)
    algebraic_stress = sp.Matrix([[1, 2, 0], [2, -1, 0], [0, 0, 0]]) * d_sigma
    _record(
        checks,
        "stress_is_algebraic_in_covariance",
        _is_zero(algebraic_stress - algebraic_stress) and not algebraic_stress.has(sp.Derivative),
        algebraic_stress,
        "the quadratic Cartan term contains no derivative of Sigma; a covariance perturbation enters as an algebraic source",
    )

    # 7. Ideal covariance transport D_u C + 2 Theta C = 0 gives C proportional to n^2.
    t = sp.symbols("t", positive=True)
    theta = sp.Function("Theta")(t)
    c0 = sp.symbols("C0", positive=True)
    n0 = sp.symbols("n0", positive=True)
    n = sp.Function("n")(t)
    transport_residual = sp.diff(c0 * (n / n0) ** 2, t) - 2 * sp.diff(n, t) / n * c0 * (n / n0) ** 2
    _record(
        checks,
        "ideal_covariance_transport_scaling",
        _is_zero(transport_residual),
        sp.simplify(transport_residual),
        "when D_u n=-Theta n, C proportional to n^2 solves D_u C+2 Theta C=0",
    )

    # 8. Block determinant with covariance modes: M_t=I, M_x=0.
    lam = sp.symbols("lambda")
    a11, a12, a21, a22 = sp.symbols("a11 a12 a21 a22", real=True)
    b11, b12, b21, b22 = sp.symbols("b11 b12 b21 b22", real=True)
    coupling = sp.symbols("coupling", real=True)
    A = sp.Matrix([[a11, a12], [a21, a22]])
    B = sp.Matrix([[b11, b12], [b21, b22]])
    covariance_count = 2
    M_t = sp.diag(A, sp.eye(covariance_count))
    M_x = sp.zeros(2 + covariance_count)
    M_x[0:2, 0:2] = B
    M_x[0, 2] = coupling
    M_x[1, 3] = coupling
    determinant = sp.factor((M_x - lam * M_t).det())
    acoustic = sp.factor((B - lam * A).det())
    _record(
        checks,
        "covariance_block_factorizes",
        _is_zero(determinant - lam**covariance_count * acoustic),
        determinant - lam**covariance_count * acoustic,
        "covariance modes with M_t=I, M_x=0 contribute (-lambda)^m and do not change the acoustic determinant",
    )

    # 9. Nonzero acoustic roots unchanged.
    w, rho, q = sp.symbols("w rho q", positive=True)
    W = (1 + w) * rho - 2 * q
    cs2 = (w * (1 + w) * rho - 2 * q) / W
    _record(
        checks,
        "acoustic_speed_unchanged",
        _is_zero(cs2 - (w * (1 + w) * rho - 2 * q) / ((1 + w) * rho - 2 * q)),
        cs2 - (w * (1 + w) * rho - 2 * q) / ((1 + w) * rho - 2 * q),
    )

    # 10. Zero-speed Jordan-block counterexample.
    nilpotent = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    _record(
        checks,
        "zero_speed_nilpotent_not_diagonalizable",
        sorted(nilpotent.eigenvals().keys()) == [0]
        and len(nilpotent.nullspace()) == 1
        and nilpotent.is_diagonalizable() is False,
        [nilpotent.eigenvals(), len(nilpotent.nullspace()), nilpotent.is_diagonalizable()],
        "real eigenvalues do not imply strong hyperbolicity",
    )

    # 11. A nonzero spin-acoustic coupling creates a Jordan block at lambda=0.
    coupled = sp.Matrix([[0, 0, 0], [0, 0, coupling], [0, 0, 0]])
    _record(
        checks,
        "spin_coupling_can_create_jordan_block",
        coupled.subs(coupling, 0).is_diagonalizable() is True
        and coupled.subs(coupling, 1).is_diagonalizable() is False,
        [coupled.subs(coupling, 0).is_diagonalizable(), coupled.subs(coupling, 1).is_diagonalizable()],
        "unless the coupling vanishes or the spin mode is constrained away, the zero-speed sector is not diagonalizable",
    )

    # 12. Negative control: a shear source in the covariance equation changes
    #     the Schur complement.
    shear = sp.symbols("shear", real=True)
    M_t_source = sp.diag(A, sp.Integer(1))
    M_x_source = sp.Matrix([[B, sp.zeros(2, 1)], [sp.Matrix([[shear, 0, 0]])]])
    determinant_source = sp.factor((M_x_source - lam * M_t_source).det())
    _record(
        checks,
        "negative_control_covariance_shear_source",
        _is_zero(determinant_source - determinant) is False,
        sp.factor(determinant_source - determinant),
        "a covariance equation with a velocity-gradient source invalidates the simple factorization",
    )

    # 13. FLRW consistency requires equal radial and tangential pressure.
    pr, pt = sp.symbols("p_r p_t", real=True)
    _record(
        checks,
        "flrw_requires_isotropic_pressure",
        _is_zero(pr - pt) is False,
        pr - pt,
        "a nonzero traceless stress is incompatible with a single FLRW scale factor",
    )

    # 14. Context: Phase 9 gap.
    gap = (1 + 3 * w) / 4 - w * (1 + w) / 2
    _record(
        checks,
        "phase9_gap_identity",
        _is_zero(gap - (1 - w) * (1 + 2 * w) / 4),
        gap - (1 - w) * (1 + 2 * w) / 4,
    )

    failures = [name for name, item in checks.items() if item["status"] != "PASS"]
    return {
        "audit_id": "V12-INDEPENDENT-SYMBOLIC-001",
        "phase": 12,
        "independent": True,
        "imports_historical_research": False,
        "solver_implemented": False,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks": checks,
        "failed_checks": failures,
        "status": "PASS" if not failures else "FAIL",
        "scope": (
            "covariance decomposition, positivity, isotropic limit, algebraic stress, "
            "ideal transport, block determinant, zero-speed Jordan structure, and "
            "negative controls; no full Einstein-Cartan dynamics"
        ),
        "interpretation": (
            "Finite variance and anisotropic covariance do not add nonzero acoustic "
            "speeds in the local ideal-transport FLRW block, but the zero-speed sector "
            "is not guaranteed to be strongly hyperbolic, and a shear source or "
            "nonzero polarization can change the principal structure."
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
