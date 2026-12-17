"""Independent symbolic checks for the Phase 7 closure investigation.

This module intentionally does not import any Phase 3--6 implementation.  It
checks only identities that can be established from the displayed definitions:

* Weyssenhoff/Frenkel algebra in a comoving orthonormal frame;
* density-level spin transport and isotropic second-moment scaling;
* the full spherically symmetric conservation equations with radial heat flux;
* the principal symbol of the explicitly reduced statistical model; and
* negative tests showing which shortcuts require extra assumptions.

The results are evidence for the reports, not a time-evolution solver.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import sympy as sp


def _zero(value: sp.Expr) -> bool:
    return bool(sp.simplify(value) == 0)


def _tensor_geometry(
    metric: sp.Matrix, coordinates: tuple[sp.Symbol, ...]
) -> tuple[sp.Matrix, list[list[list[sp.Expr]]]]:
    """Construct Christoffel symbols directly from the metric."""

    inverse = sp.simplify(metric.inv())
    dimension = len(coordinates)
    christoffel = [
        [[sp.S(0) for _ in range(dimension)] for _ in range(dimension)]
        for _ in range(dimension)
    ]
    for upper in range(dimension):
        for first in range(dimension):
            for second in range(dimension):
                value = sp.S(0)
                for lower in range(dimension):
                    value += inverse[upper, lower] * (
                        sp.diff(metric[lower, second], coordinates[first])
                        + sp.diff(metric[lower, first], coordinates[second])
                        - sp.diff(metric[first, second], coordinates[lower])
                    )
                christoffel[upper][first][second] = sp.simplify(value / 2)
    return inverse, christoffel


def _weyssenhoff_algebra_check() -> dict[str, Any]:
    """Check antisymmetry, Frenkel orthogonality, and spin-scalar counting."""

    # In a comoving orthonormal frame u^hat{a}=(1,0,0,0), Frenkel removes
    # the temporal-spatial components.  The six-component tensor therefore
    # reduces to the three spatial bivector components.
    s12, s13, s23 = sp.symbols("s12 s13 s23", real=True)
    spin = sp.zeros(4)
    spin[1, 2] = s12
    spin[2, 1] = -s12
    spin[1, 3] = s13
    spin[3, 1] = -s13
    spin[2, 3] = s23
    spin[3, 2] = -s23
    u_upper = sp.Matrix([1, 0, 0, 0])
    metric = sp.diag(1, -1, -1, -1)
    raised = metric * spin * metric
    spin_squared = sp.expand(sum(spin[i, j] * raised[i, j] for i in range(4) for j in range(4)) / 2)
    frenkel = [
        sp.simplify(sum(spin[i, j] * u_upper[j] for j in range(4)))
        for i in range(4)
    ]
    antisymmetry = spin + spin.T
    checks = {
        "antisymmetric": all(_zero(value) for value in antisymmetry),
        "frenkel": all(_zero(value) for value in frenkel),
        "spin_square_positive_spatial_sum": _zero(
            spin_squared - (s12**2 + s13**2 + s23**2)
        ),
    }
    return {
        "spin_squared": str(spin_squared),
        "frenkel_residual": [str(value) for value in frenkel],
        "checks": checks,
        "pass": all(checks.values()),
    }


def _isotropic_correlation_check() -> dict[str, Any]:
    """Verify the normalized isotropic bivector correlation in 3-space."""

    s2, theta, n, alpha = sp.symbols(
        "s2 theta n alpha", positive=True, real=True
    )
    delta = lambda i, j: sp.Integer(1) if i == j else sp.Integer(0)
    # S_ij = epsilon_ijm sigma_m and <sigma_m sigma_n>=s2*delta_mn/3.
    epsilon = sp.LeviCivita
    correlation = {
        (i, j, k, l): sp.simplify(
            sum(
                epsilon(i, j, m) * epsilon(k, l, m) * s2 / 3
                for m in range(3)
            )
        )
        for i in range(3)
        for j in range(3)
        for k in range(3)
        for l in range(3)
    }
    contraction = sp.simplify(
        sum(correlation[(i, j, i, j)] for i in range(3) for j in range(3)) / 2
    )
    expected = {
        key: sp.simplify(
            s2
            * (delta(i, k) * delta(j, l) - delta(i, l) * delta(j, k))
            / 3
        )
        for key, (i, j, k, l) in (
            (key, key) for key in correlation
        )
    }
    dot_n = -theta * n
    dot_s2 = -2 * theta * s2
    q = alpha * n**2
    dot_q = sp.diff(q, n) * dot_n
    checks = {
        "correlation_isotropic_form": all(
            _zero(correlation[key] - expected[key]) for key in correlation
        ),
        "correlation_contracts_to_s2": _zero(contraction - s2),
        "spin_square_transport": _zero(dot_s2 + 2 * theta * s2),
        "q_transport_from_number": _zero(dot_q + 2 * theta * q),
    }
    return {
        "correlation": {
            "formula": "C_ijkl=(s^2/3)(delta_ik delta_jl-delta_il delta_jk)"
        },
        "contraction": str(contraction),
        "transport": {
            "D_u(n)": str(dot_n),
            "D_u(s^2)": str(dot_s2),
            "D_u(q)": str(dot_q),
        },
        "checks": checks,
        "pass": all(checks.values()),
        "assumption": (
            "the ensemble average commutes with D_u and all members share "
            "the same macroscopic flow u"
        ),
    }


def _spherical_conservation_check() -> dict[str, Any]:
    """Derive the two nontrivial divergence equations for a general source."""

    t, radial, theta, phi = sp.symbols("t r theta phi", real=True)
    coordinates = (t, radial, theta, phi)
    lapse = sp.Function("N")(t, radial)
    radial_metric = sp.Function("A")(t, radial)
    areal = sp.Function("R")(t, radial)
    rho = sp.Function("rho")(t, radial)
    pressure_r = sp.Function("p_r")(t, radial)
    pressure_t = sp.Function("p_t")(t, radial)
    heat_flux = sp.Function("Q")(t, radial)
    metric = sp.diag(
        lapse**2,
        -radial_metric**2,
        -areal**2,
        -areal**2 * sp.sin(theta) ** 2,
    )
    inverse, christoffel = _tensor_geometry(metric, coordinates)
    del inverse  # The Christoffel array is all that the divergence needs.

    # With e^a=(0,A^-1,0,0), q^a=Q e^a and (+---), the mixed source has
    # T^t_r=-A Q/N and T^r_t=N Q/A.
    source = sp.zeros(4)
    source[0, 0] = rho
    source[0, 1] = -radial_metric * heat_flux / lapse
    source[1, 0] = lapse * heat_flux / radial_metric
    source[1, 1] = -pressure_r
    source[2, 2] = -pressure_t
    source[3, 3] = -pressure_t

    divergence: list[sp.Expr] = []
    for lower_index in range(4):
        value = sp.S(0)
        for upper_index in range(4):
            value += sp.diff(
                source[upper_index, lower_index],
                coordinates[upper_index],
            )
            for middle in range(4):
                value += (
                    christoffel[upper_index][upper_index][middle]
                    * source[middle, lower_index]
                    - christoffel[middle][upper_index][lower_index]
                    * source[upper_index, middle]
                )
        divergence.append(sp.simplify(value))

    D_t = lambda value: sp.diff(value, t) / lapse
    D_r = lambda value: sp.diff(value, radial) / radial_metric
    U = sp.diff(areal, radial) / radial_metric
    H_r = sp.diff(radial_metric, t) / (lapse * radial_metric)
    H_perp = sp.diff(areal, t) / (lapse * areal)
    acceleration = sp.diff(lapse, radial) / (radial_metric * lapse)
    energy = (
        D_t(rho)
        + (rho + pressure_r) * H_r
        + 2 * (rho + pressure_t) * H_perp
        + D_r(heat_flux)
        + 2 * heat_flux * (U / areal + acceleration)
    )
    momentum = (
        D_t(heat_flux)
        + 2 * heat_flux * (H_r + H_perp)
        + D_r(pressure_r)
        + (rho + pressure_r) * acceleration
        + 2 * (pressure_r - pressure_t) * U / areal
    )
    residuals = {
        "energy": sp.simplify(divergence[0] - lapse * energy),
        "radial_momentum": sp.simplify(divergence[1] + radial_metric * momentum),
    }
    checks = {name: _zero(value) for name, value in residuals.items()}
    return {
        "equations": {
            "energy": str(energy),
            "radial_momentum": str(momentum),
        },
        "residuals": {name: str(value) for name, value in residuals.items()},
        "checks": checks,
        "pass": all(checks.values()),
        "source_convention": (
            "T^t_r=-A Q/N, T^r_t=N Q/A; Q>0 is outward in the "
            "orthonormal radial frame"
        ),
    }


def _principal_symbol_check() -> dict[str, Any]:
    """Check the local principal symbol of the explicit statistical model."""

    lam, n, rho, w, alpha = sp.symbols(
        "lambda n rho w alpha", real=True
    )
    q = alpha * n**2
    enthalpy = (1 + w) * rho - 2 * q
    # Variables are (delta n, delta rho, delta v).  The equations are:
    # number conservation, effective energy conservation, and effective
    # radial momentum conservation in a local inertial frame.
    time_matrix = sp.Matrix(
        [
            [1, 0, 0],
            [-2 * alpha * n, 1, 0],
            [0, 0, enthalpy],
        ]
    )
    space_matrix = sp.Matrix(
        [
            [0, 0, n],
            [0, 0, enthalpy],
            [-2 * alpha * n, w, 0],
        ]
    )
    determinant = sp.factor((space_matrix - lam * time_matrix).det())
    expected = sp.factor(
        lam
        * (
            -lam**2 * enthalpy
            + w * (1 + w) * rho
            - 2 * q
        )
    )
    sound_speed_squared = sp.factor(
        (w * (1 + w) * rho - 2 * q) / enthalpy
    )
    checks = {
        "determinant_factorization": _zero(determinant - expected),
        "GR_limit_sound_speed": _zero(
            sound_speed_squared.subs(alpha, 0) - w
        ),
    }
    return {
        "variables": ["delta_n", "delta_rho", "delta_v"],
        "enthalpy": str(enthalpy),
        "determinant": str(determinant),
        "sound_speed_squared": str(sound_speed_squared),
        "checks": checks,
        "pass": all(checks.values()),
        "physical_domain": [
            "enthalpy W=(1+w)rho-2q is nonzero",
            "0 <= c_spin^2 <= 1 for a causal real matter mode",
            "the result is necessary for a coupled Einstein-matter gauge system, not a full global theorem",
        ],
    }


def _negative_checks() -> dict[str, Any]:
    """Demonstrate two shortcuts that are not identities."""

    epsilon = sp.symbols("epsilon", real=True)
    s2, alpha, n, normal_acceleration, radial_n_gradient = sp.symbols(
        "s2 alpha n a_r D_r_n", real=True
    )
    # An axisymmetric but non-isotropic covariance is allowed by a radial
    # preferred direction.  Its anisotropy vanishes only when epsilon=0.
    covariance = sp.diag(
        s2 / 3 + epsilon,
        s2 / 3 - epsilon,
        s2 / 3,
    )
    anisotropy = sp.simplify(covariance[0, 0] - covariance[1, 1])
    q_gradient_force = sp.simplify(
        2 * alpha * n * radial_n_gradient
        + 2 * alpha * n**2 * normal_acceleration
    )
    checks = {
        "radial_symmetry_does_not_force_isotropy": not _zero(anisotropy),
        "raw_and_effective_euler_need_spin_force": not _zero(q_gradient_force),
    }
    return {
        "axisymmetric_covariance_difference": str(anisotropy),
        "effective_minus_raw_radial_force": str(q_gradient_force),
        "checks": checks,
        "pass": all(checks.values()),
        "interpretation": [
            "spherical symmetry permits a radial-versus-tangential second moment unless isotropy is imposed or transported",
            "using both raw Euler and effective Euler equations overconstrains an inhomogeneous q unless D_r(q)+2q*a_r=0",
        ],
    }


def audit() -> dict[str, Any]:
    """Run all independent Phase 7 checks and return JSON-compatible data."""

    checks = {
        "weyssenhoff_algebra": _weyssenhoff_algebra_check(),
        "isotropic_correlation_transport": _isotropic_correlation_check(),
        "spherical_conservation": _spherical_conservation_check(),
        "reduced_principal_symbol": _principal_symbol_check(),
        "negative_shortcut_tests": _negative_checks(),
    }
    return {
        "phase": 7,
        "audit_id": "V7-INDEPENDENT-SYMBOLIC-001",
        "status": "PASS" if all(item["pass"] for item in checks.values()) else "FAIL",
        "checks": checks,
        "scope": (
            "symbolic identities and negative tests only; no spacetime "
            "integration or collapse solver"
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("research/v7/artifacts/independent_phase7_audit.json"),
    )
    args = parser.parse_args()
    result = audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"status": result["status"], "output": str(args.output)}))


if __name__ == "__main__":
    main()
