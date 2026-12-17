"""Experiment execution with validation and convergence records."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from uuid import uuid4

from core.experiments.defaults import model_from_config
from core.models.config import CosmologyParameters, ExperimentConfig, ModelID
from core.models.result import SimulationResult
from core.observables.planck import compare_background
from core.validation.validator import ValidationReport, convergence_test, validate_simulation


@dataclass
class ExperimentRun:
    """In-memory experiment record before export/database persistence."""

    experiment_id: str
    config: ExperimentConfig
    result: SimulationResult
    validation: ValidationReport
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "experiment_id": self.experiment_id,
            "config": self.config.to_dict(),
            "result": self.result.summary(),
            "validation": self.validation.to_dict(),
            "warnings": list(self.warnings),
        }


def run_experiment(
    config: ExperimentConfig,
    *,
    experiment_id: str | None = None,
    run_convergence: bool = True,
) -> ExperimentRun:
    """Run one configured experiment and attach all validation outcomes."""

    config.validate()
    identifier = experiment_id or str(uuid4())
    model = model_from_config(config)
    result = model.solve(
        t_start=config.t_start,
        t_end=config.t_end,
        output_points=config.output_points,
        solver=config.solver,
    )
    if config.model_id == ModelID.GR_FLRW and "observational" in config.experiment_name.lower():
        result.metadata["observational_comparison"] = compare_background(
            result,
            CosmologyParameters(**config.parameters),
        )
    convergence = None
    if run_convergence and result.solver_success:
        convergence = convergence_test(
            lambda solver: model_from_config(
                ExperimentConfig(
                    experiment_name=config.experiment_name,
                    model_id=config.model_id,
                    parameters=dict(config.parameters),
                    solver=solver,
                    t_start=config.t_start,
                    t_end=config.t_end,
                    output_points=config.output_points,
                    source_ids=list(config.source_ids),
                )
            ),
            baseline_solver=config.solver,
            t_start=config.t_start,
            t_end=config.t_end,
            output_points=config.output_points,
            observable_names=("a", "H")
            if "H" in result.data
            else ("a_mean", "H_mean"),
        )
    validation = validate_simulation(result, convergence=convergence)
    result.metadata["validation_status"] = str(validation.status)
    return ExperimentRun(
        experiment_id=identifier,
        config=config,
        result=result,
        validation=validation,
        warnings=list(result.warnings) + list(validation.warnings),
    )
