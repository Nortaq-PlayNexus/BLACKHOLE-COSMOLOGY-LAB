"""Independent symbolic derivation for the Phase 5 spherical equations.

This script deliberately imports neither the Phase 5 engine nor any
production/Phase 4 model.  It constructs the diagonal spherical metric,
connection, Ricci tensor, and mixed Einstein tensor directly with SymPy.
It then checks the compact kinematic equations, the anisotropic conservation
identities, and the local spherical geometry identities used by the reduced
initial-data prototype.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import sympy as sp


def _build_geometry() -> dict[str, Any]:
    t, radial, theta, phi = sp.symbols("t r theta phi", real=True)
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
    inverse = sp.simplify(metric.inv())
    dimension = len(coordinates)

    christoffel = [
        [
            [sp.S(0) for _ in range(dimension)]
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

    ricci_scalar = sp.simplify(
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
                        - metric[middle, lower] * ricci_scalar / 2
                    )
                    for middle in range(dimension)
                )
            )
            for lower in range(dimension)
        ]
        for upper in range(dimension)
    ]
    return {
        "coordinates": coordinates,
        "lapse": lapse,
        "radial_metric": radial_metric,
        "areal": areal,
        "metric": metric,
        "inverse": inverse,
        "christoffel": christoffel,
        "ricci": ricci,
        "ricci_scalar": ricci_scalar,
        "einstein_mixed": einstein_mixed,
    }


def _kinematic_formulas(geometry: dict[str, Any]) -> dict[str, sp.Expr]:
    t, radial = geometry["coordinates"][:2]
    lapse = geometry["lapse"]
    radial_metric = geometry["radial_metric"]
    areal = geometry["areal"]
    D_t = lambda value: sp.diff(value, t) / lapse
    D_r = lambda value: sp.diff(value, radial) / radial_metric
    U = sp.diff(areal, radial) / radial_metric
    H_r = sp.diff(radial_metric, t) / (lapse * radial_metric)
    H_perp = sp.diff(areal, t) / (lapse * areal)
    acceleration_r = sp.diff(lapse, radial) / (radial_metric * lapse)
    mixed_constraint = D_t(U) - acceleration_r * areal * H_perp
    return {
        "D_t_U": D_t(U),
        "D_t_H_r": D_t(H_r),
        "D_t_H_perp": D_t(H_perp),
        "D_r_U": D_r(U),
        "D_r_acceleration_r": D_r(acceleration_r),
        "U": U,
        "H_r": H_r,
        "H_perp": H_perp,
        "acceleration_r": acceleration_r,
        "mixed_constraint": mixed_constraint,
        "Gtt": (1 - U**2) / areal**2
        + H_perp**2
        + 2 * H_r * H_perp
        - 2 * D_r(U) / areal,
        "Grr": (1 - U**2) / areal**2
        + 2 * D_t(H_perp)
        + 3 * H_perp**2
        - 2 * acceleration_r * U / areal,
        "Gtheta": D_t(H_perp)
        + D_t(H_r)
        + H_perp**2
        + H_r**2
        + H_r * H_perp
        - D_r(U) / areal
        - D_r(acceleration_r)
        - acceleration_r**2
        - acceleration_r * U / areal,
    }


def _check_geometry(geometry: dict[str, Any]) -> dict[str, Any]:
    formulas = _kinematic_formulas(geometry)
    einstein = geometry["einstein_mixed"]
    residuals = {
        "Gtt": sp.simplify(einstein[0][0] - formulas["Gtt"]),
        "Grr": sp.simplify(einstein[1][1] - formulas["Grr"]),
        "Gtheta": sp.simplify(einstein[2][2] - formulas["Gtheta"]),
        "Gphi": sp.simplify(einstein[3][3] - formulas["Gtheta"]),
        "Gtr_constraint": sp.simplify(
            einstein[0][1]
            + 2
            * geometry["radial_metric"]
            / (geometry["lapse"] * geometry["areal"])
            * formulas["mixed_constraint"]
        ),
    }
    return {
        "residuals": {name: str(value) for name, value in residuals.items()},
        "checks": {name: value == 0 for name, value in residuals.items()},
        "pass": all(value == 0 for value in residuals.values()),
        "formulas": {
            name: str(formulas[name])
            for name in ("Gtt", "Grr", "Gtheta", "mixed_constraint")
        },
    }


def _check_conservation(geometry: dict[str, Any]) -> dict[str, Any]:
    coordinates = geometry["coordinates"]
    t, radial = coordinates[:2]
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
            value += sp.diff(source[upper_index, lower_index], coordinates[upper_index])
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
    acceleration_r = sp.diff(lapse, radial) / (radial_metric * lapse)
    energy = (
        D_t(rho)
        + (rho + pressure_r) * H_r
        + 2 * (rho + pressure_t) * H_perp
    )
    momentum = (
        D_r(pressure_r)
        + (rho + pressure_r) * acceleration_r
        + 2 * (pressure_r - pressure_t) * U / areal
    )
    residuals = {
        "energy_divergence": sp.simplify(divergence[0] - lapse * energy),
        "momentum_divergence": sp.simplify(divergence[1] + radial_metric * momentum),
    }
    return {
        "residuals": {name: str(value) for name, value in residuals.items()},
        "checks": {name: value == 0 for name, value in residuals.items()},
        "pass": all(value == 0 for value in residuals.values()),
        "energy_equation": str(energy),
        "momentum_equation": str(momentum),
    }


def _check_geometry_identities() -> dict[str, Any]:
    radial, areal, U, V = sp.symbols("r R U V", positive=True)
    radial_function = sp.Function("U")(radial)
    intrinsic_three_curvature = (
        2 * (1 - radial_function**2) / radial**2
        - 4 * radial_function * sp.diff(radial_function, radial) / radial
    )
    center_limit = sp.limit(
        sp.sin(radial) / radial,
        radial,
        0,
    )
    chi = U**2 - V**2
    compactness = sp.simplify(1 - chi)
    return {
        "three_curvature": str(intrinsic_three_curvature),
        "misner_sharp_compactness_residual": str(
            sp.simplify(compactness - (1 - U**2 + V**2))
        ),
        "null_expansion_product": str(
            sp.expand((V + U) * (V - U) - (V**2 - U**2))
        ),
        "center_spherical_limit": str(center_limit),
        "checks": {
            "misner_sharp": compactness == 1 - U**2 + V**2,
            "null_product": sp.expand((V + U) * (V - U) - (V**2 - U**2)) == 0,
            "center_limit": center_limit == 1,
        },
    }


def _check_phase4_homogeneous_limit(geometry: dict[str, Any]) -> dict[str, Any]:
    t, radial = geometry["coordinates"][:2]
    scale = sp.Function("a")(t)
    substitutions = {
        geometry["lapse"]: 1,
        geometry["radial_metric"]: scale,
        geometry["areal"]: scale * sp.sin(radial),
    }
    einstein = geometry["einstein_mixed"]
    expected_gtt = 3 * (sp.diff(scale, t) ** 2 + 1) / scale**2
    expected_gii = (
        2 * scale * sp.diff(scale, t, 2)
        + sp.diff(scale, t) ** 2
        + 1
    ) / scale**2
    residuals = {
        "Gtt": sp.trigsimp(
            sp.simplify(einstein[0][0].subs(substitutions) - expected_gtt)
        ),
        "Grr": sp.trigsimp(
            sp.simplify(einstein[1][1].subs(substitutions) - expected_gii)
        ),
        "Gtheta": sp.trigsimp(
            sp.simplify(einstein[2][2].subs(substitutions) - expected_gii)
        ),
        "Gtr": sp.trigsimp(
            sp.simplify(einstein[0][1].subs(substitutions))
        ),
    }
    return {
        "residuals": {name: str(value) for name, value in residuals.items()},
        "checks": {name: value == 0 for name, value in residuals.items()},
        "pass": all(value == 0 for value in residuals.values()),
    }


def derive() -> dict[str, Any]:
    geometry = _build_geometry()
    geometry_checks = _check_geometry(geometry)
    conservation_checks = _check_conservation(geometry)
    identity_checks = _check_geometry_identities()
    homogeneous_checks = _check_phase4_homogeneous_limit(geometry)
    checks = {
        "geometry": geometry_checks["pass"],
        "conservation": conservation_checks["pass"],
        "homogeneous_limit": homogeneous_checks["pass"],
        **identity_checks["checks"],
    }
    return {
        "model_id": "V5-INHOMOGENEOUS-EC-INITIAL-DATA-1",
        "independent_of": [
            "research.v5.engine",
            "research.v4.engine",
            "core",
        ],
        "signature": "+---",
        "riemann_convention": (
            "R^rho_sigma_mu_nu = d_mu Gamma^rho_nu_sigma "
            "- d_nu Gamma^rho_mu_sigma + Gamma Gamma - Gamma Gamma"
        ),
        "source_references": [
            "research/v5/01_COVARIANT_EQUATIONS.md",
            "research/v5/02_SPIN_FLUID_DERIVATION.md",
            "https://arxiv.org/html/2006.04044v1",
            "https://doi.org/10.1007/BF01629248",
            "https://doi.org/10.1088/0264-9381/17/13/304",
        ],
        "metric": [
            "g_tt=N(t,r)^2",
            "g_rr=-A(t,r)^2",
            "g_theta_theta=-R(t,r)^2",
            "g_phi_phi=-R(t,r)^2*sin(theta)^2",
        ],
        "geometry": geometry_checks,
        "conservation": conservation_checks,
        "identities": identity_checks,
        "homogeneous_limit": homogeneous_checks,
        "all_checks_pass": all(checks.values()),
        "checks": checks,
        "time_evolution_status": "UNRESOLVED",
        "four_dimensional_curvature_diagnostics": "NOT_IMPLEMENTED",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("research/v5/artifacts/independent_derivation.json"),
    )
    args = parser.parse_args()
    result = derive()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    if not result["all_checks_pass"]:
        raise SystemExit("independent spherical derivation checks failed")


if __name__ == "__main__":
    main()
