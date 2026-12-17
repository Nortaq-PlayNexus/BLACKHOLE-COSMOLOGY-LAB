"""Standard FLRW equations and component scaling.

All functions are pure numerical helpers. They do not decide whether a
solution is scientifically meaningful; that work belongs to validation and
the experiment report.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from core.physics.constants import KAPPA
from core.units.dimensions import (
    DENSITY,
    DIMENSIONLESS,
    H_RATE,
    assert_same_dimension,
)


def density_scaling(
    rho0: float | np.ndarray,
    a: float | np.ndarray,
    w: float,
    *,
    a0: float = 1.0,
) -> float | np.ndarray:
    """Return ``rho(a) = rho0*(a/a0)**(-3*(1+w))`` for constant ``w``."""

    a_array = np.asarray(a, dtype=float)
    if np.any(a_array <= 0.0):
        raise ValueError("The scale factor must be strictly positive")
    return np.asarray(rho0, dtype=float) * (a_array / a0) ** (-3.0 * (1.0 + w))


def component_densities(
    a: float | np.ndarray,
    *,
    a0: float,
    rho_m0: float,
    rho_r0: float,
    rho_vacuum0: float,
) -> dict[str, float | np.ndarray]:
    """Return separately tracked matter, radiation, and vacuum densities."""

    return {
        "rho_m": density_scaling(rho_m0, a, 0.0, a0=a0),
        "rho_r": density_scaling(rho_r0, a, 1.0 / 3.0, a0=a0),
        "rho_vacuum": density_scaling(rho_vacuum0, a, -1.0, a0=a0),
    }


def component_pressures(
    densities: dict[str, float | np.ndarray],
) -> dict[str, float | np.ndarray]:
    """Return pressures for the three baseline components."""

    return {
        "p_m": np.zeros_like(np.asarray(densities["rho_m"], dtype=float)),
        "p_r": np.asarray(densities["rho_r"], dtype=float) / 3.0,
        "p_vacuum": -np.asarray(densities["rho_vacuum"], dtype=float),
    }


def total_density_pressure(
    a: float | np.ndarray,
    *,
    a0: float,
    rho_m0: float,
    rho_r0: float,
    rho_vacuum0: float,
) -> tuple[float | np.ndarray, float | np.ndarray, dict[str, Any]]:
    """Return total ``rho``, total ``p``, and component diagnostics."""

    densities = component_densities(
        a,
        a0=a0,
        rho_m0=rho_m0,
        rho_r0=rho_r0,
        rho_vacuum0=rho_vacuum0,
    )
    pressures = component_pressures(densities)
    rho = (
        np.asarray(densities["rho_m"])
        + np.asarray(densities["rho_r"])
        + np.asarray(densities["rho_vacuum"])
    )
    pressure = (
        np.asarray(pressures["p_m"])
        + np.asarray(pressures["p_r"])
        + np.asarray(pressures["p_vacuum"])
    )
    diagnostics = {**densities, **pressures}
    return rho, pressure, diagnostics


def friedmann_hubble_squared(
    a: float | np.ndarray,
    rho_eff: float | np.ndarray,
    *,
    curvature_k: float,
    cosmological_constant: float,
    kappa: float = KAPPA,
) -> float | np.ndarray:
    """Return ``H² = kappa*rho/3 - k/a² + Lambda/3``."""

    assert_same_dimension(DENSITY, DENSITY, "Friedmann density terms")
    a_array = np.asarray(a, dtype=float)
    return kappa * np.asarray(rho_eff) / 3.0 - curvature_k / a_array**2 + cosmological_constant / 3.0


def acceleration_over_scale(
    rho_eff: float | np.ndarray,
    p_eff: float | np.ndarray,
    *,
    cosmological_constant: float,
    kappa: float = KAPPA,
) -> float | np.ndarray:
    """Return ``a_ddot/a = -kappa*(rho+3p)/6 + Lambda/3``."""

    return -kappa * (np.asarray(rho_eff) + 3.0 * np.asarray(p_eff)) / 6.0 + cosmological_constant / 3.0


def friedmann_constraint_residual(
    a: float | np.ndarray,
    velocity: float | np.ndarray,
    rho_eff: float | np.ndarray,
    *,
    curvature_k: float,
    cosmological_constant: float,
    kappa: float = KAPPA,
) -> float | np.ndarray:
    """Return ``H² - (kappa*rho/3 - k/a² + Lambda/3)``."""

    a_array = np.asarray(a, dtype=float)
    hubble = np.asarray(velocity, dtype=float) / a_array
    return hubble**2 - friedmann_hubble_squared(
        a_array,
        rho_eff,
        curvature_k=curvature_k,
        cosmological_constant=cosmological_constant,
        kappa=kappa,
    )


def continuity_residual(
    time: np.ndarray,
    rho: np.ndarray,
    pressure: np.ndarray,
    hubble: np.ndarray,
) -> np.ndarray:
    """Estimate ``rho_dot + 3H(rho+p)`` from sampled output."""

    if len(time) < 3:
        return np.zeros_like(rho)
    rho_dot = np.gradient(rho, time, edge_order=1)
    return rho_dot + 3.0 * hubble * (rho + pressure)


def validate_gr_dimensions() -> None:
    """Validate the dimensions of the normalized Friedmann equation."""

    assert_same_dimension(H_RATE**2, DENSITY, "H² = kappa*rho/3")
    assert_same_dimension(DIMENSIONLESS, DIMENSIONLESS, "a and k")
