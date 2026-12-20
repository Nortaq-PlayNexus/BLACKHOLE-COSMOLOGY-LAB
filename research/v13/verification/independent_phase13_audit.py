"""Independent constrained-principal-symbol audit for Phase 13.

The audit tests whether the Phase 12 zero-speed Jordan block is intrinsic,
constraint-removable, gauge-removable, or formulation-dependent.  It uses
controlled matrices and does not import a historical implementation.

It cannot decide the full Einstein-Cartan-Weyssenhoff constraint algebra
because no complete constrained matter symbol exists in the repository.
"""

from __future__ import annotations

import argparse
import json
import platform
import random
import sys
from pathlib import Path
from typing import Any

import sympy as sp

V13_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT = V13_ROOT / "artifacts" / "independent_phase13_audit.json"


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

    # 1. Unconstrained zero-speed toy from Phase 12.
    coupled = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 0, 0]])
    _record(
        checks,
        "unconstrained_zero_speed_not_diagonalizable",
        coupled.eigenvals() == {0: 3}
        and len(coupled.nullspace()) == 2
        and coupled.is_diagonalizable() is False,
        [coupled.eigenvals(), len(coupled.nullspace()), coupled.is_diagonalizable()],
    )

    # 2. Constraint removing the spin variable.
    spin_removed = coupled[[0, 1], [0, 1]]
    _record(
        checks,
        "constraint_removing_spin_mode_diagonalizes",
        spin_removed.is_diagonalizable() is True,
        [spin_removed, spin_removed.is_diagonalizable()],
    )

    # 3. Constraint removing the coupled acoustic variable.
    acoustic_removed = coupled[[0, 2], [0, 2]]
    _record(
        checks,
        "constraint_removing_coupled_acoustic_mode_diagonalizes",
        acoustic_removed.is_diagonalizable() is True,
        [acoustic_removed, acoustic_removed.is_diagonalizable()],
    )

    # 4. Naive substitution versus propagated constraint.
    #    Constraint y3=y2.  Naive reduction gives z'=z (wrong spectrum).
    #    Constraint propagation gives z'=0 and z=0.
    naive = sp.Matrix([[0, 0], [0, 1]])
    propagated = sp.Matrix([[0, 0], [0, 0]])
    _record(
        checks,
        "naive_constraint_substitution_changes_spectrum",
        sorted(naive.eigenvals().keys()) != sorted(propagated.eigenvals().keys()),
        [naive.eigenvals(), propagated.eigenvals()],
        "a constraint must be propagated; substituting it into only one equation can invent or remove modes",
    )

    # 5. A Jordan block can be removed by a gauge quotient.
    jordan = sp.Matrix([[0, 1], [0, 0]])
    gauge_subspace = sp.Matrix([[1], [0]])
    quotient_representative = sp.Matrix([[0]])
    _record(
        checks,
        "gauge_quotient_can_remove_jordan_block",
        jordan.is_diagonalizable() is False
        and _is_zero(jordan * gauge_subspace)
        and quotient_representative.is_diagonalizable() is True,
        [jordan.is_diagonalizable(), jordan * gauge_subspace],
        "the same Jordan block can look like a gauge artifact if its kernel is quotiented out",
    )

    # 6. Matrix data alone cannot distinguish gauge from physical.
    _record(
        checks,
        "jordan_block_alone_does_not_classify_physicality",
        jordan.is_diagonalizable() is False and _is_zero(jordan * gauge_subspace),
        jordan,
        "a constraint algebra or conserved charge is needed to decide whether the quotient is legitimate",
    )

    # 7. Known strongly hyperbolic control: 1D wave equation in first order.
    wave = sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]])
    eigenvectors = wave.eigenvects()
    _record(
        checks,
        "wave_equation_strongly_hyperbolic_control",
        sorted(wave.eigenvals().keys()) == [-1, 0, 1]
        and sum(int(item[1]) for item in eigenvectors) == 3
        and wave.is_diagonalizable() is True,
        [wave.eigenvals(), [item[1] for item in eigenvectors]],
        "real eigenvalues plus a complete eigenbasis for the standard wave control",
    )

    # 8. Deliberately defective control.
    defective = sp.Matrix([[0, 1], [0, 0]])
    _record(
        checks,
        "defective_control_not_diagonalizable",
        defective.is_diagonalizable() is False,
        defective,
    )

    # 9. Spin degrees of freedom under the Frenkel condition.
    s_01, s_02, s_03, s_12, s_13, s_23 = sp.symbols("s01 s02 s03 s12 s13 s23", real=True)
    spin = sp.Matrix([[0, s_01, s_02, s_03], [-s_01, 0, s_12, s_13], [-s_02, -s_12, 0, s_23], [-s_03, -s_13, -s_23, 0]])
    frenkel_symbols = [spin[0, i] for i in range(1, 4)]
    spin_constrained = spin.subs({s_01: 0, s_02: 0, s_03: 0})
    independent_entries = {
        str(spin_constrained[i, j])
        for i in range(4)
        for j in range(i + 1, 4)
        if spin_constrained[i, j] != 0
    }
    _record(
        checks,
        "frenkel_condition_leaves_three_spin_components",
        set(frenkel_symbols) == {s_01, s_02, s_03}
        and len(independent_entries) == 3,
        [frenkel_symbols, sorted(independent_entries)],
        "the Frenkel condition imposes S_0i=0, leaving S_ij (three independent spatial components)",
    )

    # 10. Naive degrees-of-freedom count.
    metric_dof = 10 - 4 - 4
    spin_dof = 3
    covariance_dof = 6
    _record(
        checks,
        "naive_degree_of_freedom_count",
        metric_dof == 2 and spin_dof == 3 and covariance_dof == 6,
        {"metric": metric_dof, "spin": spin_dof, "covariance": covariance_dof},
        "this count assumes four diffeomorphisms and four gravitational constraints; the constrained spin algebra is not derived",
    )

    # 11. Regression context: the Phase 9 gap.
    w = sp.symbols("w", real=True)
    gap = (1 + 3 * w) / 4 - w * (1 + w) / 2
    _record(
        checks,
        "phase9_gap_identity",
        _is_zero(gap - (1 - w) * (1 + 2 * w) / 4),
        gap - (1 - w) * (1 + 2 * w) / 4,
    )

    # 12. Known hyperbolic control has a positive symmetrizer.
    symmetrizer_wave = sp.eye(3)
    _record(
        checks,
        "wave_control_has_symmetrizer",
        _is_zero(symmetrizer_wave * wave - (symmetrizer_wave * wave).T)
        and all(item > 0 for item in symmetrizer_wave.eigenvals()),
        symmetrizer_wave * wave - (symmetrizer_wave * wave).T,
    )

    # 13. The defective control has no positive-definite symmetrizer.
    s11, s12, s22 = sp.symbols("s11 s12 s22", real=True)
    symmetrizer_defective = sp.Matrix([[s11, s12], [s12, s22]])
    symmetrizer_equations = list(symmetrizer_defective * defective - (symmetrizer_defective * defective).T)
    solutions = sp.solve(symmetrizer_equations, [s11, s12, s22], dict=True)
    _record(
        checks,
        "defective_control_has_no_positive_symmetrizer",
        all(solution.get(s11, 0) == 0 for solution in solutions),
        [symmetrizer_equations, solutions],
        "positive definiteness requires s11>0, but the symmetry equations force s11=0",
    )

    # 14. A constraint projection can remove the Jordan block.
    projection = sp.diag(1, 0, 0)
    projected = projection * coupled * projection
    _record(
        checks,
        "constraint_projection_can_diagonalize",
        projected.is_diagonalizable() is True,
        projected,
    )

    # 15. Anisotropic covariance gives direction-dependent background scalars.
    theta, phi = sp.symbols("theta phi", real=True)
    pi1, pi2 = sp.symbols("pi1 pi2", real=True)
    pi_tensor = sp.diag(pi1, pi2, -pi1 - pi2)
    direction_1 = sp.Matrix([sp.sin(theta) * sp.cos(phi), sp.sin(theta) * sp.sin(phi), sp.cos(theta)])
    direction_2 = sp.Matrix([0, 0, 1])
    scalar_1 = sp.simplify((direction_1.T * pi_tensor * direction_1)[0])
    scalar_2 = sp.simplify((direction_2.T * pi_tensor * direction_2)[0])
    witness = {pi1: 1, pi2: 2, theta: sp.pi / 4, phi: 0}
    _record(
        checks,
        "anisotropic_covariance_is_direction_dependent",
        sp.simplify((scalar_1 - scalar_2).subs(witness)) != 0,
        (scalar_1 - scalar_2).subs(witness),
        "the scalar n^T Pi n depends on direction when Pi is nonzero",
    )

    # 16. Seeded PSD sweep of admissible covariance matrices.
    rng = random.Random(0)
    sweep_count = 100
    accepted = 0
    for _ in range(sweep_count):
        raw = sp.Matrix(3, 3, lambda i, j: rng.uniform(-1, 1) if i <= j else 0)
        raw = raw + raw.T - sp.diag(*[raw[i, i] for i in range(3)])
        raw = sp.Matrix(3, 3, lambda i, j: raw[i, j] if i <= j else raw[j, i])
        anis = raw - sp.trace(raw) / 3 * sp.eye(3)
        min_eigenvalue = min(float(item) for item in anis.eigenvals())
        variance = 3 * max(0.0, -min_eigenvalue) + 1.0e-6
        covariance = variance / 3 * sp.eye(3) + anis
        if all(float(item) >= -1.0e-12 for item in covariance.eigenvals()):
            accepted += 1
    _record(
        checks,
        "seeded_psd_covariance_sweep",
        accepted == sweep_count,
        {"accepted": accepted, "total": sweep_count, "seed": 0},
        "the construction enforces sigma^2/3+eigenvalues(Pi)>=0",
    )

    failures = [name for name, item in checks.items() if item["status"] != "PASS"]
    return {
        "audit_id": "V13-INDEPENDENT-SYMBOLIC-001",
        "phase": 13,
        "independent": True,
        "imports_historical_research": False,
        "solver_implemented": False,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "checks": checks,
        "failed_checks": failures,
        "status": "PASS" if not failures else "FAIL",
        "scope": (
            "controlled zero-speed matrices, constraint/gauge quotients, constraint propagation, "
            "known hyperbolic and defective controls, Frenkel spin count, and naive DOF count"
        ),
        "interpretation": (
            "The Phase 12 Jordan block is not intrinsic from matrix data alone: it can be removed "
            "by a constraint or a gauge quotient, or can persist depending on the constraint algebra. "
            "No complete constrained EC-Weyssenhoff symbol exists here, so the physical case is undecided."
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
