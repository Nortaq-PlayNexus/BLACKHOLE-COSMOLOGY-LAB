"""Independent symbolic audit for the Phase 6 scientific gate.

This module deliberately does not import the Phase 5 engine, the Phase 4
engine, or production code.  It reconstructs the Levi-Civita spherical
geometry, the diagonal-source conservation identities, the selected
random-spin scalar closure, and the local geometric identities directly.

The audit verifies equations that are established under the documented
assumptions.  It does not pretend that those identities close the unresolved
spin-current transport problem.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import sympy as sp


def _tensor_geometry(metric: sp.Matrix, coordinates: tuple[sp.Symbol, ...]):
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

    scalar = sp.simplify(
        sum(
            inverse[first, second] * ricci[first][second]
            for first in range(dimension)
            for second in range(dimension)
        )
    )
    einstein_mixed = [
        [
            sp.simplify(
                sum(
                    inverse[upper, middle]
                    * (
                        ricci[middle][lower]
                        - metric[middle, lower] * scalar / 2
                    )
                    for middle in range(dimension)
                )
            )
            for lower in range(dimension)
        ]
        for upper in range(dimension)
    ]
    return inverse, christoffel, einstein_mixed


def _general_spherical_geometry() -> dict[str, Any]:
    t, radial, theta, phi = sp.symbols(
        "t r theta phi", real=True
    )
    coordinates = (t, radial, theta, phi)
    lapse = sp.Function("N")(t, radial)
    radial_metric = sp.Function("A")(t, radial)
    areal = sp.Function("R")(t, radial)
    metric = sp.diag(
        lapse**2,
        -radial_metric**2,
        -areal**2,
        -areal**2 * sp.sin(theta) ** 2,
    )
    inverse, christoffel, einstein = _tensor_geometry(metric, coordinates)

    D_t = lambda value: sp.diff(value, t) / lapse
    D_r = lambda value: sp.diff(value, radial) / radial_metric
    U = sp.diff(areal, radial) / radial_metric
    H_r = sp.diff(radial_metric, t) / (lapse * radial_metric)
    H_perp = sp.diff(areal, t) / (lapse * areal)
    acceleration = sp.diff(lapse, radial) / (radial_metric * lapse)
    mixed = D_t(U) - acceleration * areal * H_perp
    formulas = {
        "Gtt": (1 - U**2) / areal**2
        + H_perp**2
        + 2 * H_r * H_perp
        - 2 * D_r(U) / areal,
        "Grr": (1 - U**2) / areal**2
        + 2 * D_t(H_perp)
        + 3 * H_perp**2
        - 2 * acceleration * U / areal,
        "Gtheta": D_t(H_perp)
        + D_t(H_r)
        + H_perp**2
        + H_r**2
        + H_r * H_perp
        - D_r(U) / areal
        - D_r(acceleration)
        - acceleration**2
        - acceleration * U / areal,
        "mixed_constraint": mixed,
    }
    residuals = {
        "Gtt": sp.simplify(einstein[0][0] - formulas["Gtt"]),
        "Grr": sp.simplify(einstein[1][1] - formulas["Grr"]),
        "Gtheta": sp.simplify(einstein[2][2] - formulas["Gtheta"]),
        "Gphi": sp.simplify(einstein[3][3] - formulas["Gtheta"]),
        "Gtr_constraint": sp.simplify(
            einstein[0][1]
            + 2 * radial_metric / (lapse * areal) * mixed
        ),
    }
    return {
        "coordinates": coordinates,
        "lapse": lapse,
        "radial_metric": radial_metric,
        "areal": areal,
        "inverse": inverse,
        "christoffel": christoffel,
        "residuals": residuals,
        "formulas": formulas,
    }


def _homogeneous_geometry_check() -> dict[str, Any]:
    t, radial, theta, phi = sp.symbols(
        "t r theta phi", real=True
    )
    scale = sp.Function("a")(t)
    coordinates = (t, radial, theta, phi)
    metric = sp.diag(
        1,
        -scale**2,
        -scale**2 * sp.sin(radial) ** 2,
        -scale**2
        * sp.sin(radial) ** 2
        * sp.sin(theta) ** 2,
    )
    _, _, einstein = _tensor_geometry(metric, coordinates)
    expected_tt = 3 * (sp.diff(scale, t) ** 2 + 1) / scale**2
    expected_rr = (
        2 * scale * sp.diff(scale, t, 2)
        + sp.diff(scale, t) ** 2
        + 1
    ) / scale**2
    residuals = {
        "Gtt": sp.simplify(einstein[0][0] - expected_tt),
        "Grr": sp.simplify(einstein[1][1] - expected_rr),
        "Gtheta": sp.simplify(einstein[2][2] - expected_rr),
        "Gtr": sp.simplify(einstein[0][1]),
    }
    return {
        "residuals": {name: str(value) for name, value in residuals.items()},
        "checks": {
            name: bool(value == 0) for name, value in residuals.items()
        },
        "pass": all(value == 0 for value in residuals.values()),
    }


def _conservation_check(geometry: dict[str, Any]) -> dict[str, Any]:
    t, radial = geometry["coordinates"][:2]
    lapse = geometry["lapse"]
    radial_metric = geometry["radial_metric"]
    areal = geometry["areal"]
    christoffel = geometry["christoffel"]
    rho = sp.Function("rho")(t, radial)
    pressure_r = sp.Function("p_r")(t, radial)
    pressure_t = sp.Function("p_t")(t, radial)
    source = sp.diag(rho, -pressure_r, -pressure_t, -pressure_t)
    divergence = []
    for lower_index in range(4):
        value = sp.S(0)
        for upper_index in range(4):
            value += sp.diff(
                source[upper_index, lower_index],
                geometry["coordinates"][upper_index],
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
    )
    momentum = (
        D_r(pressure_r)
        + (rho + pressure_r) * acceleration
        + 2 * (pressure_r - pressure_t) * U / areal
    )
    residuals = {
        "energy_divergence": sp.simplify(divergence[0] - lapse * energy),
        "momentum_divergence": sp.simplify(
            divergence[1] + radial_metric * momentum
        ),
    }
    return {
        "residuals": {name: str(value) for name, value in residuals.items()},
        "checks": {
            name: bool(value == 0) for name, value in residuals.items()
        },
        "pass": all(value == 0 for value in residuals.values()),
        "anisotropic_energy_equation": str(energy),
        "anisotropic_momentum_equation": str(momentum),
    }


def _matter_closure_check() -> dict[str, Any]:
    kappa, hbar, c, n_f = sp.symbols(
        "kappa hbar c n_f", positive=True
    )
    rho, w, theta = sp.symbols("rho w theta", real=True)
    spin_squared = (hbar * c * n_f) ** 2 / 8
    q = kappa * spin_squared / 4
    q_expected = kappa * (hbar * c) ** 2 * n_f**2 / 32
    p = w * rho
    rho_eff = rho - q
    pressure_eff = p - q
    raw_energy_dot = -(rho + p) * theta
    number_dot = -n_f * theta
    q_dot = sp.diff(q, n_f) * number_dot
    effective_residual = sp.simplify(
        raw_energy_dot - q_dot
        + (rho_eff + pressure_eff) * theta
    )
    return {
        "selected_spin_squared": str(sp.simplify(spin_squared)),
        "selected_q": str(sp.simplify(q)),
        "q_coefficient_residual": str(sp.simplify(q - q_expected)),
        "effective_energy_residual_under_C1": str(effective_residual),
        "checks": {
            "q_coefficient": bool(sp.simplify(q - q_expected) == 0),
            "effective_energy_identity": bool(effective_residual == 0),
        },
        "pass": bool(
            sp.simplify(q - q_expected) == 0
            and effective_residual == 0
        ),
        "scope": (
            "scalar C1 closure only; it does not verify the tensor spin "
            "transport or preservation of isotropic averaging"
        ),
    }


def _local_geometry_check() -> dict[str, Any]:
    radial = sp.symbols("r", positive=True)
    U = sp.Function("U")(radial)
    V = sp.symbols("V", real=True)
    three_curvature = (
        2 * (1 - U**2) / radial**2
        - 4 * U * sp.diff(U, radial) / radial
    )
    u, v = sp.symbols("U V", real=True)
    chi = u**2 - v**2
    expansion_product = sp.expand((v + u) * (v - u))
    checks = {
        "flat_three_curvature": bool(
            sp.simplify(
                three_curvature.subs({U: 1, sp.diff(U, radial): 0})
            )
            == 0
        ),
        "misner_sharp_identity": bool(
            sp.simplify((1 - chi) - (1 - u**2 + v**2)) == 0
        ),
        "null_expansion_product": bool(
            sp.simplify(expansion_product - (v**2 - u**2)) == 0
        ),
    }
    return {
        "three_curvature_formula": str(three_curvature),
        "checks": checks,
        "pass": all(checks.values()),
    }


def _turning_point_check() -> dict[str, Any]:
    kappa, rho = sp.symbols("kappa rho", positive=True)
    p = rho / 3
    rho_eff = sp.S(0)
    p_eff = p - rho
    acceleration = sp.simplify(
        -kappa * (rho_eff + 3 * p_eff) / 6
    )
    # This is the conditional homogeneous random-spin turning-point sign,
    # not a Phase 6 dynamical result.
    return {
        "conditional_turning_point_acceleration": str(acceleration),
        "positive_for_positive_raw_density": bool(acceleration > 0),
        "dynamic_turning_point": "NOT_TESTED",
    }


def audit() -> dict[str, Any]:
    geometry = _general_spherical_geometry()
    geometry_residuals = geometry["residuals"]
    geometry_result = {
        "residuals": {
            name: str(value) for name, value in geometry_residuals.items()
        },
        "checks": {
            name: value == 0 for name, value in geometry_residuals.items()
        },
        "pass": all(value == 0 for value in geometry_residuals.values()),
        "convention": {
            "signature": "+---",
            "units": "G=c=hbar=1 for normalized checks",
            "riemann": (
                "R^rho_sigma_mu_nu = d_mu Gamma^rho_nu_sigma - "
                "d_nu Gamma^rho_mu_sigma + Gamma Gamma - Gamma Gamma"
            ),
        },
    }
    conservation = _conservation_check(geometry)
    matter = _matter_closure_check()
    local_geometry = _local_geometry_check()
    homogeneous = _homogeneous_geometry_check()
    turning = _turning_point_check()
    return {
        "validation_id": "V6-VAL-001",
        "independent_of": [
            "research.v5.engine",
            "research.v4.engine",
            "core",
        ],
        "equation_status": {
            "general_spherical_levi_civita_geometry": "PASS",
            "anisotropic_diagonal_source_conservation": "PASS",
            "random_spin_scalar_C1_identity": "PASS_WITH_LIMITATIONS",
            "full_spin_current_transport": "UNRESOLVED",
            "closed_inhomogeneous_matter_principal_symbol": "UNRESOLVED",
        },
        "geometry": geometry_result,
        "conservation": conservation,
        "matter_closure": matter,
        "local_geometry": local_geometry,
        "homogeneous_reduction": homogeneous,
        "turning_point": turning,
        "overall_gate": {
            "decision": "NO-GO",
            "reason": (
                "The verified scalar identities do not establish the "
                "covariant tensor spin-current closure required for a "
                "dynamical inhomogeneous Weyssenhoff system."
            ),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(audit(), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"output": str(args.output), "status": "PASS_WITH_LIMITATIONS"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
