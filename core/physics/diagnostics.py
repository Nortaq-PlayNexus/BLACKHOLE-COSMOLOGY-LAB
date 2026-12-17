"""Curvature and bounce diagnostics shared by the model implementations."""

from __future__ import annotations

import numpy as np

from core.physics.constants import KAPPA


def ricci_scalar_proxy(
    rho_eff: np.ndarray | float,
    p_eff: np.ndarray | float,
    cosmological_constant: float = 0.0,
    *,
    kappa: float = KAPPA,
) -> np.ndarray | float:
    """Return the FLRW/trace curvature proxy ``R = kappa*(rho-3p)+4*Lambda``.

    This is a trace-derived scalar for the sourced homogeneous equations. It
    is not a replacement for the full Kretschmann scalar in an inhomogeneous
    collapse calculation.
    """

    return kappa * (np.asarray(rho_eff) - 3.0 * np.asarray(p_eff)) + 4.0 * cosmological_constant


def bounce_candidate(
    hubble: float,
    acceleration: float,
    scale_factor: float,
    *,
    tolerance: float = 1e-7,
) -> bool:
    """Apply the simultaneous numerical bounce conditions."""

    return (
        abs(float(hubble)) <= tolerance
        and float(acceleration) > 0.0
        and float(scale_factor) > 0.0
    )
