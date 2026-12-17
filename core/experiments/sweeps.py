"""Deterministic, memory-bounded parameter sweeps."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable
from uuid import uuid4

from core.experiments.parameters import cartesian_sweep
from core.experiments.runner import run_experiment
from core.models.config import ExperimentConfig, ModelID


@dataclass(frozen=True)
class SweepRecord:
    """Metadata-only record for one attempted parameter combination."""

    combination_index: int
    parameters: dict[str, float]
    experiment_id: str
    solver_success: bool
    validation_status: str
    event_times: dict[str, list[float]]
    warnings: list[str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "combination_index": self.combination_index,
            "parameters": self.parameters,
            "experiment_id": self.experiment_id,
            "solver_success": self.solver_success,
            "validation_status": self.validation_status,
            "event_times": self.event_times,
            "warnings": self.warnings,
        }


def _apply_values(config: ExperimentConfig, values: dict[str, float]) -> ExperimentConfig:
    parameters = dict(config.parameters)
    for name, value in values.items():
        if name == "initial_anisotropy" and config.model_id == ModelID.KANTOWSKI_SACHS:
            parameters["X_velocity0"] = parameters.get("Y_velocity0", 0.0) + value
        elif name in parameters:
            parameters[name] = value
        else:
            raise ValueError(
                f"Parameter {name!r} is not part of model {config.model_id} configuration"
            )
    return ExperimentConfig(
        experiment_name=config.experiment_name,
        model_id=config.model_id,
        parameters=parameters,
        solver=config.solver,
        t_start=config.t_start,
        t_end=config.t_end,
        output_points=config.output_points,
        random_seed=config.random_seed,
        source_ids=list(config.source_ids),
        application_version=config.application_version,
    )


def run_parameter_sweep(
    base_config: ExperimentConfig,
    parameter_values: dict[str, Iterable[float]],
    *,
    batch_size: int = 16,
    random_seed: int | None = None,
    run_convergence: bool = False,
) -> list[SweepRecord]:
    """Attempt every Cartesian combination without retaining numerical arrays."""

    if batch_size <= 0:
        raise ValueError("batch_size must be positive")
    combinations = cartesian_sweep(parameter_values)
    records: list[SweepRecord] = []
    # Chunking is explicit even though one ODE is currently executed at a time;
    # it provides a safe extension point for process-based batches.
    for batch_start in range(0, len(combinations), batch_size):
        batch = combinations[batch_start : batch_start + batch_size]
        for offset, values in enumerate(batch):
            index = batch_start + offset
            experiment_id = str(uuid4())
            try:
                config = _apply_values(base_config, values)
                if random_seed is not None:
                    config.random_seed = random_seed + index
                run = run_experiment(
                    config,
                    experiment_id=experiment_id,
                    run_convergence=run_convergence,
                )
                records.append(
                    SweepRecord(
                        combination_index=index,
                        parameters=values,
                        experiment_id=run.experiment_id,
                        solver_success=run.result.solver_success,
                        validation_status=str(run.validation.status),
                        event_times=run.result.event_times,
                        warnings=run.warnings,
                    )
                )
            except (ValueError, NotImplementedError, RuntimeError, FloatingPointError) as exc:
                records.append(
                    SweepRecord(
                        combination_index=index,
                        parameters=values,
                        experiment_id=experiment_id,
                        solver_success=False,
                        validation_status="INVALID CONFIGURATION",
                        event_times={},
                        warnings=[f"{type(exc).__name__}: {exc}"],
                    )
                )
    return records


def sensitivity_summary(records: list[SweepRecord]) -> dict[str, Any]:
    """Summarize success and status counts without selecting favorable rows."""

    counts: dict[str, int] = {}
    for record in records:
        counts[record.validation_status] = counts.get(record.validation_status, 0) + 1
    return {
        "attempted": len(records),
        "solver_successes": sum(record.solver_success for record in records),
        "validation_status_counts": counts,
        "records": [record.to_dict() for record in records],
    }
