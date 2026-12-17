"""Validated parameter metadata and deterministic sweep helpers."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Any, Iterable

import numpy as np


@dataclass(frozen=True)
class ParameterSpec:
    name: str
    description: str
    units: str
    source: str
    permitted_min: float
    permitted_max: float
    default: float

    def validate(self, value: float) -> None:
        if not np.isfinite(value):
            raise ValueError(f"{self.name} must be finite")
        if not self.permitted_min <= value <= self.permitted_max:
            raise ValueError(
                f"{self.name}={value} is outside "
                f"[{self.permitted_min}, {self.permitted_max}]"
            )


def default_parameter_specs() -> tuple[ParameterSpec, ...]:
    """Return the parameter catalogue displayed by the explorer."""

    source = "research/equation_provenance.md; model configuration"
    return (
        ParameterSpec("a0", "Initial scale factor", "normalized", source, 1e-12, 1e12, 1.0),
        ParameterSpec("initial_velocity", "Initial scale-factor velocity", "normalized/time", source, -1e6, 1e6, 0.0),
        ParameterSpec("rho_m0", "Initial matter density", "normalized density", source, 0.0, 1e12, 0.3),
        ParameterSpec("rho_r0", "Initial radiation density", "normalized density", source, 0.0, 1e12, 0.0),
        ParameterSpec("rho_vacuum0", "Initial vacuum density", "normalized density", source, 0.0, 1e12, 0.0),
        ParameterSpec("curvature_k", "Spatial curvature parameter", "dimensionless", source, -1e6, 1e6, 0.0),
        ParameterSpec("cosmological_constant", "Cosmological constant", "1/length²", source, -1e6, 1e6, 0.0),
        ParameterSpec("spin_number_density0", "Initial fermion number density", "normalized 1/length³", source, 0.0, 1e12, 0.0),
        ParameterSpec("spin_alpha", "Source-derived spin coefficient", "normalized", source, 0.0, 1e12, 0.7853981633974483),
        ParameterSpec("equation_of_state_w", "Optional constant equation-of-state parameter", "dimensionless", source, -1.0, 1e3, 0.0),
        ParameterSpec("initial_anisotropy", "Initial directional velocity difference", "normalized/time", source, -1e6, 1e6, 0.0),
    )


def validate_parameter_mapping(values: dict[str, float]) -> None:
    specs = {spec.name: spec for spec in default_parameter_specs()}
    for name, value in values.items():
        if name in specs:
            specs[name].validate(float(value))


def cartesian_sweep(
    parameter_values: dict[str, Iterable[float]],
) -> list[dict[str, float]]:
    """Return a deterministic Cartesian product of sweep values."""

    if not parameter_values:
        return [{}]
    keys = sorted(parameter_values)
    values = [tuple(float(value) for value in parameter_values[key]) for key in keys]
    if any(not values_for_key for values_for_key in values):
        return []
    combinations = []
    for row in product(*values):
        mapping = dict(zip(keys, row))
        validate_parameter_mapping(mapping)
        combinations.append(mapping)
    return combinations
