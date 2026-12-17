"""Documented regular radial profiles for the Phase 5 initial-data prototype."""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Mapping

import numpy as np


@dataclass(frozen=True)
class ProfileValues:
    """Raw profile values and analytic radial derivatives."""

    raw_density_factor: np.ndarray
    raw_density_factor_r: np.ndarray
    number_density_factor: np.ndarray
    number_density_factor_r: np.ndarray
    velocity: np.ndarray
    velocity_r: np.ndarray
    parameters: dict[str, float | str]
    warnings: list[str]


def _param(
    parameters: Mapping[str, float],
    name: str,
    default: float,
) -> float:
    value = float(parameters.get(name, default))
    if not math.isfinite(value):
        raise ValueError(f"profile parameter {name} must be finite")
    return value


def _gaussian_bump(
    radius: np.ndarray,
    surface_radius: float,
    *,
    amplitude: float,
    width: float,
) -> tuple[np.ndarray, np.ndarray]:
    if width <= 0.0:
        raise ValueError("profile width must be positive")
    x = radius / surface_radius
    exponent = np.exp(-((x / width) ** 2))
    factor = 1.0 + amplitude * exponent
    derivative = amplitude * exponent * (-2.0 * x / width**2) / surface_radius
    return factor, derivative


def _taper(
    radius: np.ndarray,
    surface_radius: float,
) -> tuple[np.ndarray, np.ndarray]:
    x = radius / surface_radius
    one_minus = 1.0 - x**2
    factor = one_minus**2
    derivative = -4.0 * x * one_minus / surface_radius
    return factor, derivative


def evaluate_profile(
    name: str,
    radius: np.ndarray,
    surface_radius: float,
    parameters: Mapping[str, float] | None = None,
) -> ProfileValues:
    """Evaluate one named profile without stochastic or tuned data."""

    options = parameters or {}
    radius = np.asarray(radius, dtype=float)
    if radius.ndim != 1 or radius.size < 3:
        raise ValueError("radius must be a one-dimensional grid with >=3 points")
    if not np.all(np.isfinite(radius)):
        raise ValueError("radius must be finite")
    if surface_radius <= 0.0 or not math.isfinite(surface_radius):
        raise ValueError("surface_radius must be finite and positive")
    if radius[0] < 0.0 or radius[-1] > surface_radius:
        raise ValueError("radius must lie inside the declared surface")
    if np.any(np.diff(radius) <= 0.0):
        raise ValueError("radius must be strictly increasing")

    density_factor = np.ones_like(radius)
    density_factor_r = np.zeros_like(radius)
    number_factor = np.ones_like(radius)
    number_factor_r = np.zeros_like(radius)
    warnings: list[str] = []

    if name == "homogeneous":
        pass
    elif name == "central_density":
        amp = _param(options, "density_amplitude", 0.35)
        width = _param(options, "density_width", 0.35)
        density_factor, density_factor_r = _gaussian_bump(
            radius, surface_radius, amplitude=amp, width=width
        )
    elif name == "fermion_number":
        amp = _param(options, "number_amplitude", 0.35)
        width = _param(options, "number_width", 0.40)
        number_factor, number_factor_r = _gaussian_bump(
            radius, surface_radius, amplitude=amp, width=width
        )
    elif name == "spin_correction":
        amp = _param(options, "number_amplitude", 0.70)
        width = _param(options, "number_width", 0.45)
        number_factor, number_factor_r = _gaussian_bump(
            radius, surface_radius, amplitude=amp, width=width
        )
    elif name == "pressure_gradient":
        amplitude = _param(options, "density_amplitude", 0.25)
        x = radius / surface_radius
        density_factor = 1.0 + amplitude * x**2
        density_factor_r = 2.0 * amplitude * x / surface_radius
        warnings.append(
            "radial pressure gradient is supported only through the "
            "initial lapse closure"
        )
    elif name == "surface_taper":
        density_factor, density_factor_r = _taper(radius, surface_radius)
        number_factor, number_factor_r = _taper(radius, surface_radius)
    elif name == "invalid_center":
        amplitude = _param(options, "density_amplitude", 0.20)
        x = radius / surface_radius
        density_factor = 1.0 + amplitude * x
        density_factor_r = np.full_like(radius, amplitude / surface_radius)
        warnings.append("deliberate nonzero central density gradient")
    elif name == "invalid_negative_density":
        amplitude = _param(options, "density_amplitude", 1.50)
        width = _param(options, "density_width", 0.30)
        density_factor, density_factor_r = _gaussian_bump(
            radius, surface_radius, amplitude=-amplitude, width=width
        )
        warnings.append("deliberate negative raw-density core")
    else:
        raise ValueError(f"unknown radial profile {name!r}")

    velocity_scale = _param(options, "velocity_scale", 0.0)
    velocity_shape = _param(options, "velocity_shape", 0.0)
    x = radius / surface_radius
    velocity = velocity_scale * radius * (1.0 + velocity_shape * x**2)
    velocity_r = velocity_scale * (1.0 + 3.0 * velocity_shape * x**2)

    if name == "invalid_center":
        center_velocity = _param(options, "center_velocity", -0.10)
        velocity = velocity + center_velocity
        warnings.append("deliberate nonzero central areal velocity")

    serial_parameters: dict[str, float | str] = {
        "profile_name": name,
        "velocity_scale": velocity_scale,
        "velocity_shape": velocity_shape,
    }
    serial_parameters.update(
        {str(key): float(value) for key, value in options.items()}
    )
    return ProfileValues(
        raw_density_factor=density_factor,
        raw_density_factor_r=density_factor_r,
        number_density_factor=number_factor,
        number_density_factor_r=number_factor_r,
        velocity=velocity,
        velocity_r=velocity_r,
        parameters=serial_parameters,
        warnings=warnings,
    )
