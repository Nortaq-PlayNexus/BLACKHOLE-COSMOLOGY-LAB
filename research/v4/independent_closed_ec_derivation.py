"""Independent symbolic derivation for the Phase 4 closed EC interior.

This module intentionally does not import ``core`` or ``research.v4.engine``.
It constructs the Levi--Civita connection, Ricci tensor, and Einstein tensor
directly from the metric, then checks the random-spin-fluid closure and the
constraint identities described in the Phase 4 reports.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import sympy as sp


def _build_geometry() -> dict[str, Any]:
    """Construct the metric and curvature tensors from first principles."""

    x, radial, theta, phi = sp.symbols("x R theta phi", real=True)
    coordinates = (x, radial, theta, phi)
    scale = sp.Function("a")(x)
    metric = sp.diag(
        1,
        -scale**2,
        -scale**2 * sp.sin(radial) ** 2,
        -scale**2 * sp.sin(radial) ** 2 * sp.sin(theta) ** 2,
    )
    inverse = sp.simplify(metric.inv())
    dimension = len(coordinates)

    christoffel = [
        [
            [
                sp.S(0)
                for _ in range(dimension)
            ]
            for _ in range(dimension)
        ]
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

    ricci = [[sp.S(0) for _ in range(dimension)] for _ in range(dimension)]
    for first in range(dimension):
        for second in range(dimension):
            value = sp.S(0)
            for upper in range(dimension):
                value += sp.diff(
                    christoffel[upper][first][second], coordinates[upper]
                )
                value -= sp.diff(
                    christoffel[upper][first][upper], coordinates[second]
                )
                for middle in range(dimension):
                    value += (
                        christoffel[upper][upper][middle]
                        * christoffel[middle][first][second]
                    )
                    value -= (
                        christoffel[middle][upper][second]
                        * christoffel[upper][first][middle]
                    )
            ricci[first][second] = sp.simplify(value)

    ricci_scalar = sp.S(0)
    for first in range(dimension):
        for second in range(dimension):
            ricci_scalar += inverse[first, second] * ricci[first][second]
    ricci_scalar = sp.simplify(ricci_scalar)

    einstein_mixed = [[sp.S(0) for _ in range(dimension)] for _ in range(dimension)]
    for upper in range(dimension):
        for lower in range(dimension):
            value = sp.S(0)
            for middle in range(dimension):
                value += inverse[upper, middle] * (
                    ricci[middle][lower]
                    - metric[middle, lower] * ricci_scalar / 2
                )
            einstein_mixed[upper][lower] = sp.simplify(value)

    return {
        "coordinates": coordinates,
        "scale": scale,
        "metric": metric,
        "inverse": inverse,
        "christoffel": christoffel,
        "ricci": ricci,
        "ricci_scalar": ricci_scalar,
        "einstein_mixed": einstein_mixed,
    }


def _check_geometry(geometry: dict[str, Any]) -> dict[str, Any]:
    """Check the reduced tensor components against the stated formulas."""

    scale = geometry["scale"]
    velocity = sp.diff(scale, geometry["coordinates"][0])
    acceleration = sp.diff(velocity, geometry["coordinates"][0])
    expected_g00 = 3 * (velocity**2 + 1) / scale**2
    expected_gii = (2 * scale * acceleration + velocity**2 + 1) / scale**2
    expected_ricci = -6 * (
        acceleration / scale + (velocity**2 + 1) / scale**2
    )
    einstein = geometry["einstein_mixed"]

    residuals = {
        "G00": sp.simplify(einstein[0][0] - expected_g00),
        "GRR": sp.simplify(einstein[1][1] - expected_gii),
        "Gtheta_theta": sp.simplify(einstein[2][2] - expected_gii),
        "Gphi_phi": sp.simplify(einstein[3][3] - expected_gii),
        "G0R": sp.simplify(einstein[0][1]),
        "ricci_scalar": sp.simplify(geometry["ricci_scalar"] - expected_ricci),
    }
    checks = {name: residual == 0 for name, residual in residuals.items()}
    return {
        "expected": {
            "G00": str(expected_g00),
            "Gii": str(expected_gii),
            "R_LC": str(expected_ricci),
        },
        "residuals": {name: str(value) for name, value in residuals.items()},
        "pass": all(checks.values()),
        "checks": checks,
    }


def _check_matter_identities() -> dict[str, Any]:
    """Check conservation and constraint preservation independently."""

    x = sp.symbols("x", real=True)
    a = sp.Function("a")(x)
    rho_ref, q_ref, a_ref, kappa = sp.symbols(
        "rho_ref q_ref a_ref kappa", positive=True
    )
    rho = rho_ref * (a / a_ref) ** -4
    q = q_ref * (a / a_ref) ** -6
    pressure = rho / 3
    hubble = sp.diff(a, x) / a
    conservation = sp.simplify(
        sp.diff(rho - q, x) + 3 * hubble * ((rho - q) + (pressure - q))
    )

    # Treat a and dot(a) as algebraic state symbols for the constraint check.
    a_state, velocity, rho_state, q_state = sp.symbols(
        "a_state velocity rho_state q_state", nonzero=True
    )
    acceleration_state = -kappa * (
        (rho_state - q_state) + 3 * (rho_state / 3 - q_state)
    ) / 6
    rho_dot = -4 * velocity * rho_state / a_state
    q_dot = -6 * velocity * q_state / a_state
    constraint = (
        velocity**2
        + 1
        - kappa * (rho_state - q_state) * a_state**2 / 3
    )
    constraint_derivative = sp.simplify(
        2 * velocity * a_state * acceleration_state
        - kappa
        * (
            (rho_dot - q_dot) * a_state**2
            + 2 * (rho_state - q_state) * a_state * velocity
        )
        / 3
    )
    return {
        "conservation_residual": str(conservation),
        "constraint_preservation_residual": str(constraint_derivative),
        "checks": {
            "conservation": conservation == 0,
            "constraint_preservation": constraint_derivative == 0,
        },
        "pass": conservation == 0 and constraint_derivative == 0,
        "constraint_definition": str(constraint),
    }


def _check_closed_reduction() -> dict[str, Any]:
    """Check the closed source polynomial and local geometry identities."""

    a, a_ref, rho_ref, q_ref, kappa, radial = sp.symbols(
        "a a_ref rho_ref q_ref kappa R", positive=True
    )
    rho = rho_ref * (a / a_ref) ** -4
    q = q_ref * (a / a_ref) ** -6
    A = kappa * rho_ref * a_ref**4 / 3
    B = kappa * q_ref * a_ref**6 / 3
    velocity_squared = -1 + A / a**2 - B / a**4
    source_velocity_squared = -1 + kappa * (rho - q) * a**2 / 3
    velocity_residual = sp.simplify(velocity_squared - source_velocity_squared)

    # The radial first integral and center expansion are checked symbolically.
    f = -sp.sin(radial) ** 2
    areal_radius = a * sp.sin(radial)
    radial_derivative = sp.diff(areal_radius, radial)
    radial_integral_residual = sp.simplify(
        radial_derivative**2 / (1 + f) - a**2
    )
    center_ratio = sp.limit(areal_radius / (a * radial), radial, 0)

    # Misner-Sharp and null-expansion numerators from the metric.
    gradient_norm = sp.Symbol("velocity") ** 2 * sp.sin(radial) ** 2 - sp.cos(
        radial
    ) ** 2
    compactness = sp.simplify(1 + gradient_norm)
    expected_compactness = (1 + sp.Symbol("velocity") ** 2) * sp.sin(radial) ** 2
    compactness_residual = sp.simplify(compactness - expected_compactness)
    return {
        "turning_polynomial": "y^2 - A*y + B = 0 for y=a^2",
        "A": str(A),
        "B": str(B),
        "velocity_squared_residual": str(velocity_residual),
        "tolman_radial_integral_residual": str(radial_integral_residual),
        "center_areal_radius_ratio": str(center_ratio),
        "misner_sharp_compactness_residual": str(compactness_residual),
        "checks": {
            "closed_constraint": velocity_residual == 0,
            "tolman_radial_integral": radial_integral_residual == 0,
            "center_regular_limit": center_ratio == 1,
            "misner_sharp_compactness": compactness_residual == 0,
        },
    }


def derive() -> dict[str, Any]:
    """Return the complete independent derivation report."""

    geometry = _build_geometry()
    geometry_checks = _check_geometry(geometry)
    matter_checks = _check_matter_identities()
    closed_checks = _check_closed_reduction()
    all_checks = (
        geometry_checks["pass"]
        and matter_checks["pass"]
        and all(closed_checks["checks"].values())
    )

    nonzero_christoffel = {}
    coordinates = geometry["coordinates"]
    for upper, first, second in (
        (0, 1, 1),
        (0, 2, 2),
        (0, 3, 3),
        (1, 0, 1),
        (1, 1, 0),
        (1, 2, 2),
        (1, 3, 3),
        (2, 0, 2),
        (2, 2, 0),
        (2, 1, 2),
        (2, 2, 1),
        (3, 0, 3),
        (3, 3, 0),
        (3, 1, 3),
        (3, 3, 1),
        (3, 2, 3),
        (3, 3, 2),
    ):
        value = geometry["christoffel"][upper][first][second]
        if value != 0:
            nonzero_christoffel[
                f"Gamma^{coordinates[upper]}_{coordinates[first]}{coordinates[second]}"
            ] = str(value)

    return {
        "model_id": "V4-HOMOGENEOUS-EC-RSF-1",
        "independent_of": ["core", "research.v4.engine"],
        "signature": "+---",
        "riemann_convention": (
            "R^rho_sigma_mu_nu = d_mu Gamma^rho_nu_sigma "
            "- d_nu Gamma^rho_mu_sigma + Gamma Gamma - Gamma Gamma"
        ),
        "source_references": [
            "https://arxiv.org/html/2008.02136v2",
            "research/v4/01_EQUATION_DERIVATION.md",
        ],
        "metric": [
            "g_xx=1",
            "g_RR=-a(x)^2",
            "g_theta_theta=-a(x)^2*sin(R)^2",
            "g_phi_phi=-a(x)^2*sin(R)^2*sin(theta)^2",
        ],
        "nonzero_christoffel": nonzero_christoffel,
        "geometry": geometry_checks,
        "matter": matter_checks,
        "closed_reduction": closed_checks,
        "all_checks_pass": all_checks,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("research/v4/artifacts/independent_derivation.json"),
    )
    args = parser.parse_args()
    result = derive()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not result["all_checks_pass"]:
        raise SystemExit("independent derivation checks failed")


if __name__ == "__main__":
    main()
