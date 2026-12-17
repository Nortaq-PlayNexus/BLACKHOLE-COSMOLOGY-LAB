"""Local spherical geometry diagnostics for a regular initial slice."""

from __future__ import annotations

import numpy as np


def _arrays(*values: np.ndarray) -> tuple[np.ndarray, ...]:
    arrays = tuple(np.asarray(value, dtype=float) for value in values)
    if not arrays:
        raise ValueError("at least one array is required")
    shape = arrays[0].shape
    if any(array.shape != shape for array in arrays):
        raise ValueError("geometry arrays must have identical shapes")
    return arrays


def misner_sharp_mass(
    radius: np.ndarray,
    radial_derivative_norm: np.ndarray,
    areal_velocity: np.ndarray,
) -> np.ndarray:
    """Return m from 1-2m/R = U^2-V^2 in G=c=1 units."""

    radius, radial_derivative_norm, areal_velocity = _arrays(
        radius, radial_derivative_norm, areal_velocity
    )
    return radius * (1.0 - radial_derivative_norm**2 + areal_velocity**2) / 2.0


def apparent_horizon_indicator(
    radial_derivative_norm: np.ndarray,
    areal_velocity: np.ndarray,
) -> np.ndarray:
    """Return chi=-g^ab R_a R_b = U^2-V^2."""

    radial_derivative_norm, areal_velocity = _arrays(
        radial_derivative_norm, areal_velocity
    )
    return radial_derivative_norm**2 - areal_velocity**2


def null_expansions(
    radius: np.ndarray,
    radial_derivative_norm: np.ndarray,
    areal_velocity: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Return expansions in the selected future-null normalization.

    The center has zero area and therefore receives NaN rather than an
    invented finite expansion scalar.
    """

    radius, radial_derivative_norm, areal_velocity = _arrays(
        radius, radial_derivative_norm, areal_velocity
    )
    outgoing = np.full_like(radius, np.nan)
    ingoing = np.full_like(radius, np.nan)
    noncenter = radius > 0.0
    outgoing[noncenter] = 2.0 * (
        areal_velocity[noncenter] + radial_derivative_norm[noncenter]
    ) / radius[noncenter]
    ingoing[noncenter] = 2.0 * (
        areal_velocity[noncenter] - radial_derivative_norm[noncenter]
    ) / radius[noncenter]
    return outgoing, ingoing


def intrinsic_scalar_curvature(
    radius: np.ndarray,
    radial_derivative_norm: np.ndarray,
    radial_derivative_norm_r: np.ndarray,
    *,
    center_limit: float,
) -> np.ndarray:
    """Return the scalar curvature of dl^2=A^2 dr^2+r^2 dOmega^2."""

    radius, radial_derivative_norm, radial_derivative_norm_r = _arrays(
        radius, radial_derivative_norm, radial_derivative_norm_r
    )
    result = np.full_like(radius, np.nan)
    noncenter = radius > 0.0
    result[noncenter] = (
        2.0 * (1.0 - radial_derivative_norm[noncenter] ** 2)
        / radius[noncenter] ** 2
        - 4.0
        * radial_derivative_norm[noncenter]
        * radial_derivative_norm_r[noncenter]
        / radius[noncenter]
    )
    result[~noncenter] = center_limit
    return result
