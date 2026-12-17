"""Closed-FLRW/Tolman-patch geometry and local horizon diagnostics."""

from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np


@dataclass(frozen=True)
class GeometrySnapshot:
    """Geometric quantities for one `(a, dot(a), R)` point."""

    scale_factor: float
    velocity: float
    radial_coordinate: float
    areal_radius: float
    proper_radial_distance: float
    radial_metric_coefficient: float
    radial_areal_derivative: float
    spatial_scalar_curvature: float
    misner_sharp_mass: float
    compactness: float
    gradient_norm: float
    outgoing_expansion: float | None
    ingoing_expansion: float | None
    apparent_horizon_indicator: float
    trapped: bool
    anti_trapped: bool


def _validate_patch_coordinate(radial_coordinate: float) -> float:
    radial = float(radial_coordinate)
    if not math.isfinite(radial):
        raise ValueError("radial_coordinate must be finite")
    if not 0.0 <= radial < math.pi / 2.0:
        raise ValueError("radial_coordinate must lie in [0, pi/2)")
    return radial


def _validate_scale(scale_factor: float) -> float:
    scale = float(scale_factor)
    if not math.isfinite(scale) or scale <= 0.0:
        raise ValueError("scale_factor must be finite and positive")
    return scale


def areal_radius(scale_factor: float, radial_coordinate: float) -> float:
    scale = _validate_scale(scale_factor)
    radial = _validate_patch_coordinate(radial_coordinate)
    return float(scale * math.sin(radial))


def proper_radial_distance(scale_factor: float, radial_coordinate: float) -> float:
    scale = _validate_scale(scale_factor)
    radial = _validate_patch_coordinate(radial_coordinate)
    return float(scale * radial)


def spatial_scalar_curvature(scale_factor: float) -> float:
    scale = _validate_scale(scale_factor)
    return float(6.0 / scale**2)


def radial_areal_derivative(scale_factor: float, radial_coordinate: float) -> float:
    scale = _validate_scale(scale_factor)
    radial = _validate_patch_coordinate(radial_coordinate)
    return float(scale * math.cos(radial))


def gradient_norm(
    scale_factor: float,
    velocity: float,
    radial_coordinate: float,
) -> float:
    _validate_scale(scale_factor)
    radial = _validate_patch_coordinate(radial_coordinate)
    return float(
        velocity**2 * math.sin(radial) ** 2 - math.cos(radial) ** 2
    )


def compactness(
    scale_factor: float,
    velocity: float,
    radial_coordinate: float,
) -> float:
    del scale_factor
    radial = _validate_patch_coordinate(radial_coordinate)
    return float((1.0 + velocity**2) * math.sin(radial) ** 2)


def misner_sharp_mass(
    scale_factor: float,
    velocity: float,
    radial_coordinate: float,
) -> float:
    radius = areal_radius(scale_factor, radial_coordinate)
    return float(radius * compactness(scale_factor, velocity, radial_coordinate) / 2.0)


def null_expansions(
    scale_factor: float,
    velocity: float,
    radial_coordinate: float,
) -> tuple[float | None, float | None]:
    """Return outgoing/ingoing expansions in the chosen null normalization.

    The expansion of a zero-area center is not defined as a finite scalar;
    the two numerator signs remain available through ``GeometrySnapshot``.
    """

    scale = _validate_scale(scale_factor)
    radial = _validate_patch_coordinate(radial_coordinate)
    radius = scale * math.sin(radial)
    if radius == 0.0:
        return None, None
    outgoing = 2.0 * (
        velocity * math.sin(radial) + math.cos(radial)
    ) / radius
    ingoing = 2.0 * (
        velocity * math.sin(radial) - math.cos(radial)
    ) / radius
    return float(outgoing), float(ingoing)


def curvature_scalars(
    scale_factor: float,
    velocity: float,
    acceleration: float,
    curvature_k: float = 1.0,
) -> tuple[float, float]:
    """Return Levi–Civita Ricci and Kretschmann scalars."""

    scale = _validate_scale(scale_factor)
    curvature_scale = (velocity**2 + curvature_k) / scale**2
    acceleration_scale = acceleration / scale
    ricci = -6.0 * (acceleration_scale + curvature_scale)
    kretschmann = 12.0 * (acceleration_scale**2 + curvature_scale**2)
    return float(ricci), float(kretschmann)


def snapshot(
    scale_factor: float,
    velocity: float,
    radial_coordinate: float,
    *,
    trapped_tolerance: float = 0.0,
) -> GeometrySnapshot:
    scale = _validate_scale(scale_factor)
    radial = _validate_patch_coordinate(radial_coordinate)
    radius = areal_radius(scale, radial)
    proper_distance = proper_radial_distance(scale, radial)
    gradient = gradient_norm(scale, velocity, radial)
    compact = 1.0 + gradient
    outgoing, ingoing = null_expansions(scale, velocity, radial)
    outgoing_numerator = velocity * math.sin(radial) + math.cos(radial)
    ingoing_numerator = velocity * math.sin(radial) - math.cos(radial)
    trapped = (
        outgoing_numerator < -trapped_tolerance
        and ingoing_numerator < -trapped_tolerance
    )
    anti_trapped = (
        outgoing_numerator > trapped_tolerance
        and ingoing_numerator > trapped_tolerance
    )
    return GeometrySnapshot(
        scale_factor=scale,
        velocity=float(velocity),
        radial_coordinate=radial,
        areal_radius=radius,
        proper_radial_distance=proper_distance,
        radial_metric_coefficient=scale**2,
        radial_areal_derivative=radial_areal_derivative(scale, radial),
        spatial_scalar_curvature=spatial_scalar_curvature(scale),
        misner_sharp_mass=misner_sharp_mass(scale, velocity, radial),
        compactness=compact,
        gradient_norm=gradient,
        outgoing_expansion=outgoing,
        ingoing_expansion=ingoing,
        apparent_horizon_indicator=compact - 1.0,
        trapped=trapped,
        anti_trapped=anti_trapped,
    )


def radial_profile(
    scale_factor: float,
    velocity: float,
    radial_coordinates: np.ndarray,
) -> dict[str, np.ndarray]:
    """Return a vectorized profile for the regular one-patch interval."""

    scale = _validate_scale(scale_factor)
    radial = np.asarray(radial_coordinates, dtype=float)
    if np.any(~np.isfinite(radial)) or np.any(radial < 0.0) or np.any(
        radial >= math.pi / 2.0
    ):
        raise ValueError("radial_coordinates must lie in [0, pi/2)")
    radius = scale * np.sin(radial)
    compact = (1.0 + velocity**2) * np.sin(radial) ** 2
    return {
        "R": radial,
        "areal_radius": radius,
        "proper_radial_distance": scale * radial,
        "radial_metric_coefficient": np.full_like(radial, scale**2),
        "radial_areal_derivative": scale * np.cos(radial),
        "compactness": compact,
        "apparent_horizon_indicator": compact - 1.0,
        "outgoing_expansion_numerator": velocity * np.sin(radial) + np.cos(radial),
        "ingoing_expansion_numerator": velocity * np.sin(radial) - np.cos(radial),
    }
