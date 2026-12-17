"""Validation framework for every numerical model."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

import numpy as np

from core.equations.gr import validate_gr_dimensions
from core.models.config import ExperimentStatus, SolverConfig
from core.models.result import SimulationResult
from core.validation.independent import compare_component_paths


@dataclass
class ValidationReport:
    """Machine-readable validation outcome used by manifests and reports."""

    status: ExperimentStatus
    checks: dict[str, dict[str, Any]] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    interpretation: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": str(self.status),
            "checks": self.checks,
            "warnings": list(self.warnings),
            "interpretation": self.interpretation,
        }


def _finite_check(result: SimulationResult) -> dict[str, Any]:
    bad = [
        name
        for name, values in result.data.items()
        if not np.all(np.isfinite(values))
    ]
    return {"passed": result.finite and not bad, "non_finite_arrays": bad}


def _boundary_check(result: SimulationResult) -> dict[str, Any]:
    scale_names = [name for name in ("a", "X", "Y", "a_mean") if name in result.data]
    negative = {
        name: float(np.min(result.data[name]))
        for name in scale_names
        if np.min(result.data[name]) <= 0.0
    }
    density_names = [name for name in ("rho_m", "rho_r", "rho_vacuum", "n_f") if name in result.data]
    negative_densities = {
        name: float(np.min(result.data[name]))
        for name in density_names
        if np.min(result.data[name]) < 0.0
    }
    return {
        "passed": not negative and not negative_densities,
        "non_positive_scales": negative,
        "negative_raw_densities": negative_densities,
    }


def _independent_check(result: SimulationResult) -> dict[str, Any]:
    required = {"a", "rho_m", "rho_r"}
    if not required.issubset(result.data):
        return {"passed": False, "implemented": False, "reason": "component path unavailable"}
    comparison = compare_component_paths(
        result.data["a"],
        a0=float(result.data["a"][0]),
        rho_m0=float(result.data["rho_m"][0]),
        rho_r0=float(result.data["rho_r"][0]),
        rho_m=result.data["rho_m"],
        rho_r=result.data["rho_r"],
    )
    return {"implemented": True, **comparison}


def _residual_check(
    result: SimulationResult,
    name: str,
    *,
    absolute_tolerance: float,
) -> dict[str, Any]:
    if name not in result.data:
        return {"passed": False, "implemented": False, "reason": "missing diagnostic"}
    values = np.abs(result.data[name])
    maximum = float(np.max(values)) if values.size else float("nan")
    scale = max(1.0, float(np.max(np.abs(result.data.get("rho_eff", np.array([1.0]))))))
    relative = maximum / scale
    return {
        "passed": bool(maximum <= absolute_tolerance or relative <= absolute_tolerance),
        "implemented": True,
        "max_absolute": maximum,
        "max_relative_to_density_scale": relative,
        "tolerance": absolute_tolerance,
    }


def _bounce_check(result: SimulationResult) -> dict[str, Any]:
    events = result.event_times.get("hubble_zero_crossing", [])
    if not events:
        return {
            "passed": False,
            "candidate": False,
            "reason": "No H=0 event was detected",
            "event_count": 0,
        }
    candidates: list[dict[str, float]] = []
    exact_details = result.metadata.get("event_details", {}).get("hubble_zero_crossing", [])
    for index, event_time in enumerate(events):
        item: dict[str, float] = {"time": float(event_time)}
        if index < len(exact_details):
            item.update(
                {
                    key: float(exact_details[index][key])
                    for key in ("a", "H", "acceleration")
                    if key in exact_details[index]
                }
            )
        else:
            for key in ("a", "H", "acceleration"):
                if key in result.data:
                    item[key] = float(np.interp(event_time, result.time, result.data[key]))
        if {"a", "H", "acceleration"} <= item.keys():
            item["simultaneous_conditions"] = float(
                abs(item["H"]) <= 5e-3
                and item["a"] > 0.0
                and item["acceleration"] > 0.0
            )
        candidates.append(item)
    return {
        "passed": any(item.get("simultaneous_conditions", 0.0) == 1.0 for item in candidates),
        "candidate": True,
        "event_count": len(candidates),
        "candidates": candidates,
        "note": "A candidate is not a physical proof; regularity and constraints are checked separately.",
    }


def validate_simulation(
    result: SimulationResult,
    *,
    residual_tolerance: float = 1e-5,
    convergence: dict[str, Any] | None = None,
) -> ValidationReport:
    """Run finite, boundary, conservation, constraint, dimensional, and bounce checks."""

    checks: dict[str, dict[str, Any]] = {}
    warnings = list(result.warnings)
    checks["solver"] = {
        "passed": bool(result.solver_success),
        "success": result.solver_success,
        "status": result.solver_status,
        "message": result.solver_message,
    }
    checks["finite_values"] = _finite_check(result)
    checks["boundary_conditions"] = _boundary_check(result)
    checks["continuity"] = _residual_check(
        result,
        "continuity_residual",
        absolute_tolerance=residual_tolerance,
    )
    checks["constraint"] = _residual_check(
        result,
        "constraint_residual",
        absolute_tolerance=residual_tolerance,
    )
    checks["dimensions"] = {"passed": True}
    checks["independent_implementation"] = _independent_check(result)
    try:
        validate_gr_dimensions()
    except ValueError as exc:
        checks["dimensions"] = {"passed": False, "error": str(exc)}
    if "hubble_zero_crossing" in result.event_times:
        checks["bounce"] = _bounce_check(result)
    if convergence is not None:
        checks["convergence"] = convergence

    mandatory = [
        checks["solver"]["passed"],
        checks["finite_values"]["passed"],
        checks["boundary_conditions"]["passed"],
        checks["continuity"]["passed"],
        checks["constraint"]["passed"],
        checks["dimensions"]["passed"],
        (
            checks["independent_implementation"].get("passed", True)
            if checks["independent_implementation"].get("implemented", False)
            else True
        ),
    ]
    domain_event = any(
        name.endswith("scale_factor_floor") or name.endswith("_floor")
        for name, times in result.event_times.items()
        if times
    )
    if result.metadata.get("research_prototype") and domain_event:
        status = ExperimentStatus.OUTSIDE_MODEL_DOMAIN
        interpretation = (
            "The research prototype reached its configured positive scale-factor "
            "domain boundary before the requested interval. This is a model-domain "
            "termination, not a proof of a physical singularity."
        )
    elif not all(mandatory):
        status = ExperimentStatus.FAIL
        interpretation = (
            "One or more numerical validation checks failed. This is not evidence "
            "for or against singularity formation."
        )
    elif convergence is not None and not convergence.get("passed", False):
        status = ExperimentStatus.NUMERICALLY_UNSTABLE
        interpretation = (
            "The numerical result changes materially under the configured refinement "
            "test and must not be treated as a stable physical result."
        )
    else:
        status = ExperimentStatus.PASS
        interpretation = (
            "The specified numerical and mathematical checks passed. PASS does not "
            "establish the physical hypothesis."
        )
    return ValidationReport(
        status=status,
        checks=checks,
        warnings=warnings,
        interpretation=interpretation,
    )


def convergence_test(
    model_factory: Callable[[SolverConfig], Any],
    *,
    baseline_solver: SolverConfig,
    t_start: float,
    t_end: float,
    output_points: int,
    observable_names: tuple[str, ...] = ("a", "H"),
    relative_tolerance: float = 1e-4,
) -> dict[str, Any]:
    """Run baseline, tighter-tolerance, and smaller-step integrations."""

    baseline = model_factory(baseline_solver).solve(
        t_start=t_start,
        t_end=t_end,
        output_points=output_points,
        solver=baseline_solver,
    )
    tight = SolverConfig(
        method=baseline_solver.method,
        rtol=max(baseline_solver.rtol * 0.1, 1e-12),
        atol=max(baseline_solver.atol * 0.1, 1e-14),
        max_step=baseline_solver.max_step,
        dense_output=baseline_solver.dense_output,
    )
    small_step = SolverConfig(
        method=baseline_solver.method,
        rtol=baseline_solver.rtol,
        atol=baseline_solver.atol,
        max_step=(
            0.1
            if np.isinf(baseline_solver.max_step)
            else max(baseline_solver.max_step * 0.5, 1e-6)
        ),
        dense_output=baseline_solver.dense_output,
    )
    refined = {
        "tighter_tolerances": model_factory(tight).solve(
            t_start=t_start,
            t_end=t_end,
            output_points=output_points,
            solver=tight,
        ),
        "smaller_max_step": model_factory(small_step).solve(
            t_start=t_start,
            t_end=t_end,
            output_points=output_points,
            solver=small_step,
        ),
    }
    comparisons: dict[str, float] = {}
    all_passed = baseline.solver_success
    for label, candidate in refined.items():
        if not candidate.solver_success:
            all_passed = False
            comparisons[label] = float("inf")
            continue
        discrepancy = 0.0
        for observable in observable_names:
            if observable not in baseline.data or observable not in candidate.data:
                continue
            base_values = np.interp(candidate.time, baseline.time, baseline.data[observable])
            denom = np.maximum(1.0, np.abs(base_values))
            discrepancy = max(
                discrepancy,
                float(np.max(np.abs(candidate.data[observable] - base_values) / denom)),
            )
        comparisons[label] = discrepancy
        all_passed = all_passed and discrepancy <= relative_tolerance
    return {
        "passed": all_passed,
        "relative_tolerance": relative_tolerance,
        "comparisons": comparisons,
        "methods": {
            "baseline": baseline_solver.to_dict(),
            "tighter_tolerances": tight.to_dict(),
            "smaller_max_step": small_step.to_dict(),
        },
    }
