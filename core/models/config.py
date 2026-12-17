"""Validated, serializable experiment configuration objects."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
from typing import Any

import numpy as np

from core.physics.constants import KAPPA, source_spin_alpha


class ExperimentStatus(StrEnum):
    """Controlled classification used by all experiments."""

    PASS = "PASS"
    FAIL = "FAIL"
    INCONCLUSIVE = "INCONCLUSIVE"
    NUMERICALLY_UNSTABLE = "NUMERICALLY UNSTABLE"
    OUTSIDE_MODEL_DOMAIN = "OUTSIDE MODEL DOMAIN"
    NOT_IMPLEMENTED = "NOT IMPLEMENTED"


class ModelID(StrEnum):
    GR_FLRW = "standard_gr_flrw"
    EC_EFFECTIVE = "einstein_cartan_effective_spin_fluid"
    KANTOWSKI_SACHS = "kantowski_sachs_spin_fluid_prototype"
    REDUCED_COLLAPSE = "reduced_homogeneous_collapse_prototype"


@dataclass
class SolverConfig:
    """All solver controls are recorded in the experiment manifest."""

    method: str = "DOP853"
    rtol: float = 1e-9
    atol: float = 1e-11
    max_step: float = np.inf
    first_step: float | None = None
    dense_output: bool = True

    def validate(self) -> None:
        allowed = {"RK23", "RK45", "DOP853", "Radau", "BDF", "LSODA"}
        if self.method not in allowed:
            raise ValueError(f"Unsupported solve_ivp method: {self.method}")
        if not (0.0 < self.rtol < 1.0):
            raise ValueError("rtol must be between zero and one")
        if not (0.0 < self.atol < 1.0):
            raise ValueError("atol must be between zero and one")
        if not (self.max_step > 0.0 or np.isinf(self.max_step)):
            raise ValueError("max_step must be positive or infinity")
        if self.first_step is not None and self.first_step <= 0.0:
            raise ValueError("first_step must be positive when supplied")

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        return asdict(self)


@dataclass
class CosmologyParameters:
    """Homogeneous FLRW/Einstein–Cartan parameters in normalized units."""

    a0: float = 1.0
    initial_velocity: float | None = None
    rho_m0: float = 0.3
    rho_r0: float = 0.0
    rho_vacuum0: float = 0.0
    curvature_k: float = 0.0
    cosmological_constant: float = 0.0
    spin_number_density0: float = 0.0
    spin_alpha: float = field(default_factory=source_spin_alpha)
    min_scale_factor: float = 1e-8
    equation_of_state_w: float | None = None

    def validate(self, *, allow_negative_velocity: bool = True) -> None:
        positive = {
            "a0": self.a0,
            "rho_m0": self.rho_m0,
            "rho_r0": self.rho_r0,
            "rho_vacuum0": self.rho_vacuum0,
            "spin_number_density0": self.spin_number_density0,
            "spin_alpha": self.spin_alpha,
            "min_scale_factor": self.min_scale_factor,
        }
        for name, value in positive.items():
            if not np.isfinite(value):
                raise ValueError(f"{name} must be finite")
            if value < 0.0:
                raise ValueError(f"{name} must not be negative")
        if self.a0 <= self.min_scale_factor:
            raise ValueError("a0 must be greater than min_scale_factor")
        if not np.isfinite(self.curvature_k):
            raise ValueError("curvature_k must be finite")
        if not np.isfinite(self.cosmological_constant):
            raise ValueError("cosmological_constant must be finite")
        if self.initial_velocity is not None:
            if not np.isfinite(self.initial_velocity):
                raise ValueError("initial_velocity must be finite")
            if not allow_negative_velocity and self.initial_velocity < 0.0:
                raise ValueError("negative initial velocity is not allowed here")
        if self.equation_of_state_w is not None and not np.isfinite(
            self.equation_of_state_w
        ):
            raise ValueError("equation_of_state_w must be finite")

    @property
    def rho0(self) -> float:
        return self.rho_m0 + self.rho_r0 + self.rho_vacuum0

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        return asdict(self)


@dataclass
class AnisotropicParameters:
    """Kantowski–Sachs initial data and sourced fluid parameters."""

    X0: float = 1.0
    Y0: float = 1.0
    X_velocity0: float = -0.15
    Y_velocity0: float = -0.10
    rho_m0: float = 0.1
    rho_r0: float = 0.2
    rho_vacuum0: float = 0.0
    curvature_k: float = 1.0
    cosmological_constant: float = 0.0
    spin_number_density0: float = 0.05
    spin_alpha: float = field(default_factory=source_spin_alpha)
    particle_production_enabled: bool = False
    min_scale_factor: float = 1e-8

    def validate(self) -> None:
        for name in (
            "X0",
            "Y0",
            "rho_m0",
            "rho_r0",
            "rho_vacuum0",
            "spin_number_density0",
            "spin_alpha",
            "min_scale_factor",
        ):
            value = getattr(self, name)
            if not np.isfinite(value) or value < 0.0:
                raise ValueError(f"{name} must be finite and non-negative")
        if self.X0 <= self.min_scale_factor or self.Y0 <= self.min_scale_factor:
            raise ValueError("X0 and Y0 must exceed min_scale_factor")
        for name in ("X_velocity0", "Y_velocity0", "curvature_k", "cosmological_constant"):
            if not np.isfinite(getattr(self, name)):
                raise ValueError(f"{name} must be finite")
        if self.particle_production_enabled:
            raise NotImplementedError(
                "Particle production is an explicit NOT IMPLEMENTED extension point."
            )

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        return asdict(self)


@dataclass
class CollapseParameters(CosmologyParameters):
    """Reduced collapse parameters with a labelled horizon diagnostic."""

    initial_radius: float = 10.0
    schwarzschild_radius: float = 2.0
    comoving_angle: float = 0.5

    def validate(self, *, allow_negative_velocity: bool = True) -> None:
        super().validate(allow_negative_velocity=allow_negative_velocity)
        if self.initial_radius <= 0.0:
            raise ValueError("initial_radius must be positive")
        if self.schwarzschild_radius <= 0.0:
            raise ValueError("schwarzschild_radius must be positive")
        if not (0.0 < self.comoving_angle < np.pi):
            raise ValueError("comoving_angle must lie strictly between zero and pi")


@dataclass
class ExperimentConfig:
    """Top-level reproducible experiment configuration."""

    experiment_name: str
    model_id: ModelID
    parameters: dict[str, Any]
    solver: SolverConfig = field(default_factory=SolverConfig)
    t_start: float = 0.0
    t_end: float = 10.0
    output_points: int = 1001
    random_seed: int | None = None
    source_ids: list[str] = field(default_factory=list)
    application_version: str = "1.0.0"

    def validate(self) -> None:
        if not self.experiment_name.strip():
            raise ValueError("experiment_name must not be empty")
        if self.t_end <= self.t_start:
            raise ValueError("t_end must be greater than t_start")
        if self.output_points < 2:
            raise ValueError("output_points must be at least two")
        self.solver.validate()

    def to_dict(self) -> dict[str, Any]:
        self.validate()
        result = asdict(self)
        result["model_id"] = str(self.model_id)
        return result
