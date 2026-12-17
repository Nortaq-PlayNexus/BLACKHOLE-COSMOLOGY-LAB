"""Independent symbolic and dimensional audit for the Phase 3 EC review.

This module deliberately does not import ``core``.  It checks the algebra
starting with the Cartan-reduced spin-fluid expressions, and keeps the
random-spin-fluid and Dirac-spinor reductions as separate representations.
The checks are diagnostic records, not a replacement for a covariant
derivation.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import sympy as sp


Dimension = tuple[int, int, int]  # (mass, length, time)


def _dimension_add(left: Dimension, right: Dimension) -> Dimension:
    return tuple(a + b for a, b in zip(left, right))  # type: ignore[return-value]


def _dimension_scale(value: Dimension, power: int) -> Dimension:
    return tuple(power * item for item in value)  # type: ignore[return-value]


def _dimension_equal(left: Dimension, right: Dimension) -> bool:
    return left == right


def _identity(value: sp.Expr) -> dict[str, Any]:
    simplified = sp.simplify(value)
    return {
        "expression": sp.sstr(simplified),
        "zero": bool(simplified == 0),
    }


def run_symbolic_audit() -> dict[str, Any]:
    """Return exact algebraic, conservation, and dimension checks."""

    kappa, hbar, c, n = sp.symbols(
        "kappa hbar c n", positive=True, finite=True
    )
    s_squared = sp.symbols("s_squared", positive=True, finite=True)
    alpha_spin, alpha_dirac = sp.symbols(
        "alpha_spin alpha_dirac", positive=True, finite=True
    )
    a, a0, rho0, q0, adot = sp.symbols(
        "a a0 rho0 q0 adot", positive=True, finite=True
    )
    pressure_sign = sp.symbols("pressure_sign", real=True)

    s_definition = (hbar * c * n) ** 2 / 8
    q_from_spin = kappa * s_definition / 4
    alpha_definition = kappa * (hbar * c) ** 2 / 32
    rho = rho0 * (a / a0) ** -4
    q = q0 * (a / a0) ** -6
    pressure = rho / 3
    hubble = adot / a

    rho_spin = rho - q
    p_spin = pressure - q
    spin_continuity = sp.diff(rho_spin, a) * adot + 3 * hubble * (
        rho_spin + p_spin
    )

    rho_dirac = rho - q
    p_dirac = pressure + q
    dirac_continuity = sp.diff(rho_dirac, a) * adot + 3 * hubble * (
        rho_dirac + p_dirac
    )

    rho_b, p_b = sp.symbols("rho_b p_b", positive=True, finite=True)
    p_rad_b = rho_b / 3
    q_b = rho_b
    rho_eff_b = rho_b - q_b
    p_eff_b = p_rad_b - q_b
    acceleration_b = -kappa * (rho_eff_b + 3 * p_eff_b) / 6

    # Base SI dimensions are represented by (M, L, T).
    dimensions: dict[str, Dimension] = {
        "G": (-1, 3, -2),
        "c": (0, 1, -1),
        "hbar": (1, 2, -1),
        "kappa=G/c^4": (-1, -1, 2),
        "n_f": (0, -3, 0),
        "hbar*c": (1, 3, -2),
        "s^2": (2, 0, -4),
        "alpha": (1, 5, -2),
        "rho_or_p": (1, -1, -2),
        "q=alpha*n_f^2": (1, -1, -2),
        "H": (0, 0, -1),
        "H^2": (0, 0, -2),
        "kappa*rho curvature": (0, -2, 0),
        "c^2*kappa*rho": (0, 0, -2),
    }
    expected_dimensions = {
        "s^2": _dimension_scale(
            _dimension_add(dimensions["hbar*c"], dimensions["n_f"]), 2
        ),
        "alpha": _dimension_add(
            dimensions["kappa=G/c^4"],
            _dimension_scale(dimensions["hbar*c"], 2),
        ),
        "q=alpha*n_f^2": _dimension_add(
            dimensions["alpha"], _dimension_scale(dimensions["n_f"], 2)
        ),
        "H^2": _dimension_scale(dimensions["H"], 2),
        "kappa*rho curvature": _dimension_add(
            dimensions["kappa=G/c^4"], dimensions["rho_or_p"]
        ),
        "c^2*kappa*rho": _dimension_add(
            _dimension_scale(dimensions["c"], 2),
            _dimension_add(
                dimensions["kappa=G/c^4"], dimensions["rho_or_p"]
            ),
        ),
    }
    dimension_checks = {
        name: {
            "declared": list(dimensions[name]),
            "derived": list(expected_dimensions[name]),
            "passed": _dimension_equal(dimensions[name], expected_dimensions[name]),
        }
        for name in expected_dimensions
    }

    return {
        "status": "independent symbolic audit",
        "assumptions": {
            "signature": "+---",
            "raw_radiation_scaling": "rho=rho0*(a/a0)^(-4), p=rho/3",
            "conserved_number_scaling": "n=n0*(a/a0)^(-3), q=q0*(a/a0)^(-6)",
            "geometric_units_for_dynamics": "G=c=hbar=1",
            "dimension_basis": "(mass, length, time)",
        },
        "cartan_to_spin_fluid": {
            "s_squared_definition": sp.sstr(s_definition),
            "q_definition": sp.sstr(q_from_spin),
            "alpha_definition": sp.sstr(alpha_definition),
            "q_minus_alpha_n_squared": _identity(
                q_from_spin - alpha_definition * n**2
            ),
        },
        "convention_comparison": {
            "spin_fluid": {
                "rho_eff": "rho - q",
                "p_eff": "p - q",
                "alpha": "kappa*(hbar*c)^2/32",
                "continuity_under_conserved_n": _identity(spin_continuity),
            },
            "dirac_spinor": {
                "rho_eff": "rho - q",
                "p_eff": "p + q",
                "alpha": "9*kappa*(hbar*c)^2/16",
                "coefficient_ratio_to_spin_fluid": "18",
                "continuity_under_conserved_n": _identity(dirac_continuity),
                "general_pressure_sign_residual": sp.sstr(
                    sp.factor(
                        sp.diff(rho - q, a) * adot
                        + 3 * hubble * (rho - q + pressure + pressure_sign * q)
                    )
                ),
            },
            "interpretation": (
                "The Dirac pressure sign cannot be substituted into the "
                "spin-fluid model while retaining both radiation a^-4 and "
                "conserved-number a^-3 scalings: the residual is 6*H*q."
            ),
        },
        "bounce_algebra": {
            "constraint_condition": "rho_eff=0 in flat Lambda=0 model",
            "analytic_scale_factor": "a_b=a0*sqrt(q0/rho0)",
            "rho_eff_at_bounce": sp.sstr(sp.simplify(rho_eff_b)),
            "p_eff_at_bounce": sp.sstr(sp.simplify(p_eff_b)),
            "acceleration_over_a_at_bounce": sp.sstr(
                sp.simplify(acceleration_b)
            ),
            "positive_acceleration_identity": _identity(
                acceleration_b - kappa * rho_b / 3
            ),
        },
        "coefficient_comparison": {
            "alpha_dirac_over_alpha_spin": sp.sstr(
                sp.Rational(9, 16) / sp.Rational(1, 32)
            ),
            "pressure_sign_is_invariant_under_positive_number_rescaling": True,
        },
        "dimension_checks": dimension_checks,
        "all_dimension_checks_pass": all(
            check["passed"] for check in dimension_checks.values()
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run_symbolic_audit()
    encoded = json.dumps(result, indent=2, sort_keys=True)
    print(encoded)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    return 0 if result["all_dimension_checks_pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
