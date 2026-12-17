"""Source-derived effective Einstein–Cartan spin-fluid equations."""

from __future__ import annotations

from typing import Any

import numpy as np

from core.equations.gr import acceleration_over_scale, friedmann_hubble_squared
from core.physics.constants import KAPPA, source_spin_alpha


def fermion_number_density(
    a: float | np.ndarray,
    n0: float,
    *,
    a0: float = 1.0,
) -> float | np.ndarray:
    """Return conserved ``n_f = n_f0*(a/a0)^(-3)``."""

    a_array = np.asarray(a, dtype=float)
    if np.any(a_array <= 0.0):
        raise ValueError("The scale factor must be strictly positive")
    return np.asarray(n0, dtype=float) * (a_array / a0) ** -3.0


def spin_density_squared(
    number_density: float | np.ndarray,
    *,
    hbar_times_c: float = 1.0,
) -> float | np.ndarray:
    """Return the source convention ``s² = (hbar*c*n_f)²/8``."""

    return (hbar_times_c * np.asarray(number_density, dtype=float)) ** 2 / 8.0


def spin_correction(
    a: float | np.ndarray,
    n0: float,
    *,
    a0: float = 1.0,
    alpha: float | None = None,
    kappa: float = KAPPA,
) -> float | np.ndarray:
    """Return ``alpha*n_f² = kappa*s²/4`` without mixing conventions."""

    coefficient = source_spin_alpha(kappa) if alpha is None else alpha
    number_density = fermion_number_density(a, n0, a0=a0)
    return coefficient * np.asarray(number_density) ** 2


def effective_source(
    a: float | np.ndarray,
    *,
    a0: float,
    rho_m0: float,
    rho_r0: float,
    rho_vacuum0: float,
    spin_number_density0: float,
    spin_alpha: float,
) -> tuple[float | np.ndarray, float | np.ndarray, dict[str, Any]]:
    """Return ``rho_eff``, ``p_eff``, and source component diagnostics."""

    from core.equations.gr import total_density_pressure

    rho, pressure, components = total_density_pressure(
        a,
        a0=a0,
        rho_m0=rho_m0,
        rho_r0=rho_r0,
        rho_vacuum0=rho_vacuum0,
    )
    number_density = fermion_number_density(a, spin_number_density0, a0=a0)
    correction = spin_alpha * np.asarray(number_density) ** 2
    rho_eff = np.asarray(rho) - correction
    p_eff = np.asarray(pressure) - correction
    components.update(
        {
            "n_f": np.asarray(number_density),
            "spin_correction": correction,
            "rho_total": np.asarray(rho),
            "p_total": np.asarray(pressure),
            "rho_eff": rho_eff,
            "p_eff": p_eff,
        }
    )
    return rho_eff, p_eff, components


def ec_friedmann_hubble_squared(
    a: float | np.ndarray,
    rho_eff: float | np.ndarray,
    *,
    curvature_k: float,
    cosmological_constant: float,
    kappa: float = KAPPA,
) -> float | np.ndarray:
    """Return the source-effective Friedmann constraint."""

    return friedmann_hubble_squared(
        a,
        rho_eff,
        curvature_k=curvature_k,
        cosmological_constant=cosmological_constant,
        kappa=kappa,
    )


def ec_acceleration_over_scale(
    rho_eff: float | np.ndarray,
    p_eff: float | np.ndarray,
    *,
    cosmological_constant: float,
    kappa: float = KAPPA,
) -> float | np.ndarray:
    """Return the acceleration using effective spin-fluid sources."""

    return acceleration_over_scale(
        rho_eff,
        p_eff,
        cosmological_constant=cosmological_constant,
        kappa=kappa,
    )
