"""Safe, explicit experiment configurations used by the UI and CLI."""

from __future__ import annotations

import math
from dataclasses import asdict
from typing import Any

from core.models.anisotropic import KantowskiSachsModel
from core.models.collapse import ReducedCollapseModel
from core.models.config import (
    AnisotropicParameters,
    CollapseParameters,
    CosmologyParameters,
    ExperimentConfig,
    ModelID,
    SolverConfig,
)
from core.models.flrw import FLRWModel
from core.physics.constants import KAPPA, source_spin_alpha

SOURCE_GR = "gr-flrw-standard"
SOURCE_EC = "poplawski-1410.3881-eq-9-19"
SOURCE_COLLAPSE = "poplawski-2008.02136-eq-22-30"
SOURCE_KS = "poplawski-2007.11556-eq-1-30"
SOURCE_PLANCK = "planck-2018-vi"


def default_experiment_config(experiment: str) -> ExperimentConfig:
    """Return one reproducible, source-labelled configuration."""

    if experiment == "gr_collapse":
        parameters = CollapseParameters(
            a0=1.0,
            initial_velocity=0.0,
            rho_m0=3.0 / KAPPA,
            rho_r0=0.0,
            curvature_k=1.0,
            initial_radius=10.0,
            schwarzschild_radius=2.0,
            comoving_angle=0.5,
            min_scale_factor=1e-4,
        )
        return ExperimentConfig(
            experiment_name="EXP-01 GR gravitational collapse",
            model_id=ModelID.REDUCED_COLLAPSE,
            parameters={**asdict(parameters), "include_spin": False},
            solver=SolverConfig(method="DOP853", rtol=1e-9, atol=1e-11),
            t_end=4.0,
            output_points=1201,
            source_ids=[SOURCE_GR, SOURCE_COLLAPSE],
        )
    if experiment == "ec_bounce":
        alpha = source_spin_alpha()
        spin_correction0 = 0.04
        parameters = CosmologyParameters(
            a0=1.0,
            initial_velocity=-math.sqrt(KAPPA * (1.0 - spin_correction0) / 3.0),
            rho_m0=0.0,
            rho_r0=1.0,
            curvature_k=0.0,
            spin_number_density0=math.sqrt(spin_correction0 / alpha),
            spin_alpha=alpha,
            min_scale_factor=1e-4,
        )
        return ExperimentConfig(
            experiment_name="EXP-02 Einstein–Cartan effective spin-fluid bounce",
            model_id=ModelID.EC_EFFECTIVE,
            parameters=asdict(parameters),
            solver=SolverConfig(method="DOP853", rtol=1e-10, atol=1e-12),
            t_end=5.0,
            output_points=1601,
            source_ids=[SOURCE_EC],
        )
    if experiment == "anisotropy":
        alpha = source_spin_alpha()
        y_velocity = -0.4
        x_velocity = 0.2
        target_rho_eff = (
            (y_velocity**2 + 1.0) / 1.0**2
            + 2.0 * x_velocity * y_velocity
        ) / KAPPA
        spin_correction = alpha * 0.02**2
        parameters = AnisotropicParameters(
            X0=1.0,
            Y0=1.0,
            X_velocity0=x_velocity,
            Y_velocity0=y_velocity,
            rho_m0=target_rho_eff + spin_correction - 0.02,
            rho_r0=0.02,
            spin_number_density0=0.02,
            spin_alpha=alpha,
            curvature_k=1.0,
            min_scale_factor=1e-4,
        )
        return ExperimentConfig(
            experiment_name="EXP-03 anisotropy and isotropisation",
            model_id=ModelID.KANTOWSKI_SACHS,
            parameters=asdict(parameters),
            solver=SolverConfig(method="Radau", rtol=1e-8, atol=1e-10, max_step=0.02),
            t_end=2.0,
            output_points=801,
            source_ids=[SOURCE_KS],
        )
    if experiment == "observational":
        parameters = CosmologyParameters(
            a0=1.0,
            rho_m0=0.315,
            rho_r0=0.0001,
            rho_vacuum0=0.6849,
            curvature_k=0.0,
            min_scale_factor=1e-5,
        )
        return ExperimentConfig(
            experiment_name="EXP-04 observational compatibility background comparison",
            model_id=ModelID.GR_FLRW,
            parameters=asdict(parameters),
            solver=SolverConfig(method="DOP853", rtol=1e-9, atol=1e-11),
            t_end=2.0,
            output_points=801,
            source_ids=[SOURCE_GR, SOURCE_PLANCK],
        )
    raise ValueError(f"Unknown experiment name: {experiment}")


def model_from_config(config: ExperimentConfig):
    """Construct exactly the configured model without silent substitutions."""

    parameters: dict[str, Any] = dict(config.parameters)
    if config.model_id == ModelID.GR_FLRW:
        return FLRWModel(CosmologyParameters(**parameters), use_spin=False)
    if config.model_id == ModelID.EC_EFFECTIVE:
        return FLRWModel(
            CosmologyParameters(**parameters),
            model_id=ModelID.EC_EFFECTIVE,
            use_spin=True,
            record_bounce_events=True,
        )
    if config.model_id == ModelID.REDUCED_COLLAPSE:
        include_spin = bool(parameters.pop("include_spin", False))
        return ReducedCollapseModel(CollapseParameters(**parameters), include_spin=include_spin)
    if config.model_id == ModelID.KANTOWSKI_SACHS:
        return KantowskiSachsModel(AnisotropicParameters(**parameters))
    raise ValueError(f"Model {config.model_id} is not registered")
