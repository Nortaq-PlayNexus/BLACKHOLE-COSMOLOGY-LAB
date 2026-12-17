"""Numerical integration and classification for the isolated Phase 4 model."""

from __future__ import annotations

from dataclasses import dataclass, field
import math
from typing import Any, Mapping

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from .model import HomogeneousECModel


CLASS_INCONSISTENT = "INCONSISTENT_INITIAL_DATA"
CLASS_FAILURE = "INTEGRATION_FAILURE"
CLASS_FLOOR = "MODEL_BOUNDARY_REACHED"
CLASS_NO_BOUNCE = "NO_BOUNCE"
CLASS_LOCAL_BOUNCE = "BOUNCE_LOCAL_CANDIDATE"
CLASS_CONFIRMED_BOUNCE = "BOUNCE_CONFIRMED_WITHIN_MODEL"


@dataclass(frozen=True)
class IntegrationOptions:
    """Explicit numerical controls; no hidden defaults are applied."""

    method: str = "DOP853"
    rtol: float = 1.0e-10
    atol: float = 1.0e-12
    t_end: float = 2.0
    output_points: int = 2001
    scale_floor: float = 1.0e-5
    max_step: float = math.inf

    def __post_init__(self) -> None:
        if self.method not in {"DOP853", "RK45", "Radau", "BDF"}:
            raise ValueError("method must be DOP853, RK45, Radau, or BDF")
        if not math.isfinite(self.rtol) or self.rtol <= 0.0:
            raise ValueError("rtol must be finite and positive")
        if not math.isfinite(self.atol) or self.atol <= 0.0:
            raise ValueError("atol must be finite and positive")
        if not math.isfinite(self.t_end):
            raise ValueError("t_end must be finite")
        if self.output_points < 3:
            raise ValueError("output_points must be at least three")
        if not math.isfinite(self.scale_floor) or self.scale_floor <= 0.0:
            raise ValueError("scale_floor must be finite and positive")
        if not math.isinf(self.max_step) and (
            not math.isfinite(self.max_step) or self.max_step <= 0.0
        ):
            raise ValueError("max_step must be positive or infinity")


@dataclass
class SimulationResult:
    """Sampled trajectory and diagnostics for one explicit solver run."""

    times: np.ndarray
    scale_factor: np.ndarray
    velocity: np.ndarray
    raw_density: np.ndarray
    raw_pressure: np.ndarray
    number_density: np.ndarray
    spin_density_squared: np.ndarray
    spin_correction: np.ndarray
    effective_density: np.ndarray
    effective_pressure: np.ndarray
    hubble: np.ndarray
    acceleration: np.ndarray
    constraint_residual: np.ndarray
    relative_constraint_residual: np.ndarray
    conservation_residual_fd: np.ndarray
    relative_conservation_residual_fd: np.ndarray
    conservation_residual_exact: np.ndarray
    curvature_scalar: np.ndarray
    kretschmann_scalar: np.ndarray
    method: str
    rtol: float
    atol: float
    success: bool
    solver_status: int
    message: str
    nfev: int
    classification: str
    failure_reason: str | None
    floor_reached: bool
    floor_event_times: list[float] = field(default_factory=list)
    bounce: dict[str, float | bool] | None = None
    warnings: list[str] = field(default_factory=list)
    initial_constraint: dict[str, float | bool] = field(default_factory=dict)

    @property
    def finite(self) -> bool:
        arrays = (
            self.times,
            self.scale_factor,
            self.velocity,
            self.constraint_residual,
            self.conservation_residual_fd,
            self.relative_conservation_residual_fd,
        )
        return all(np.all(np.isfinite(array)) for array in arrays)

    @property
    def trajectory(self) -> dict[str, np.ndarray]:
        return {
            "time": self.times,
            "scale_factor": self.scale_factor,
            "velocity": self.velocity,
            "raw_density": self.raw_density,
            "raw_pressure": self.raw_pressure,
            "number_density": self.number_density,
            "spin_density_squared": self.spin_density_squared,
            "spin_correction": self.spin_correction,
            "effective_density": self.effective_density,
            "effective_pressure": self.effective_pressure,
            "hubble": self.hubble,
            "acceleration": self.acceleration,
            "constraint_residual": self.constraint_residual,
            "relative_constraint_residual": self.relative_constraint_residual,
            "conservation_residual_fd": self.conservation_residual_fd,
            "relative_conservation_residual_fd": self.relative_conservation_residual_fd,
            "conservation_residual_exact": self.conservation_residual_exact,
            "curvature_scalar": self.curvature_scalar,
            "kretschmann_scalar": self.kretschmann_scalar,
        }

    def summary(self) -> dict[str, Any]:
        def finite_max(values: np.ndarray) -> float | None:
            if values.size == 0:
                return None
            return float(np.max(np.abs(values)))

        result: dict[str, Any] = {
            "method": self.method,
            "rtol": self.rtol,
            "atol": self.atol,
            "success": self.success,
            "solver_status": self.solver_status,
            "message": self.message,
            "nfev": self.nfev,
            "classification": self.classification,
            "failure_reason": self.failure_reason,
            "floor_reached": self.floor_reached,
            "floor_event_times": self.floor_event_times,
            "finite_solution": self.finite,
            "initial_constraint": self.initial_constraint,
            "sample_count": int(self.times.size),
            "start_time": float(self.times[0]) if self.times.size else None,
            "end_time": float(self.times[-1]) if self.times.size else None,
            "initial_scale_factor": (
                float(self.scale_factor[0]) if self.scale_factor.size else None
            ),
            "final_scale_factor": (
                float(self.scale_factor[-1]) if self.scale_factor.size else None
            ),
            "initial_velocity": float(self.velocity[0]) if self.velocity.size else None,
            "final_velocity": float(self.velocity[-1]) if self.velocity.size else None,
            "max_constraint_residual": finite_max(self.constraint_residual),
            "max_relative_constraint_residual": finite_max(
                self.relative_constraint_residual
            ),
            "max_conservation_residual_fd": finite_max(
                self.conservation_residual_fd
            ),
            "max_relative_conservation_residual_fd": finite_max(
                self.relative_conservation_residual_fd
            ),
            "max_conservation_residual_exact": finite_max(
                self.conservation_residual_exact
            ),
            "warnings": self.warnings,
            "bounce": self.bounce,
        }
        return result


def _empty_result(
    model: HomogeneousECModel,
    options: IntegrationOptions,
    *,
    classification: str,
    message: str,
    failure_reason: str | None,
    initial_constraint: dict[str, float | bool],
    warnings: list[str] | None = None,
) -> SimulationResult:
    empty = np.array([], dtype=float)
    return SimulationResult(
        times=empty,
        scale_factor=empty,
        velocity=empty,
        raw_density=empty,
        raw_pressure=empty,
        number_density=empty,
        spin_density_squared=empty,
        spin_correction=empty,
        effective_density=empty,
        effective_pressure=empty,
        hubble=empty,
        acceleration=empty,
        constraint_residual=empty,
        relative_constraint_residual=empty,
        conservation_residual_fd=empty,
        relative_conservation_residual_fd=empty,
        conservation_residual_exact=empty,
        curvature_scalar=empty,
        kretschmann_scalar=empty,
        method=options.method,
        rtol=options.rtol,
        atol=options.atol,
        success=False,
        solver_status=-2,
        message=message,
        nfev=0,
        classification=classification,
        failure_reason=failure_reason,
        floor_reached=False,
        warnings=warnings or [],
        initial_constraint=initial_constraint,
    )


def _make_floor_event(scale_floor: float):
    def floor_event(_time: float, state: np.ndarray) -> float:
        return float(state[0] - scale_floor)

    floor_event.terminal = True  # type: ignore[attr-defined]
    floor_event.direction = -1.0  # type: ignore[attr-defined]
    return floor_event


def _sample_solution(
    solution: Any,
    *,
    start_time: float,
    end_time: float,
    output_points: int,
) -> tuple[np.ndarray, np.ndarray]:
    if solution.sol is None:
        times = np.asarray(solution.t, dtype=float)
        states = np.asarray(solution.y, dtype=float)
        return times, states
    times = np.linspace(start_time, end_time, output_points)
    states = np.asarray(solution.sol(times), dtype=float)
    return times, states


def _find_bounce(
    dense_solution: Any,
    times: np.ndarray,
    velocities: np.ndarray,
    model: HomogeneousECModel,
) -> dict[str, float | bool] | None:
    if dense_solution is None or times.size < 3:
        return None
    for index in range(times.size - 1):
        left_velocity = float(velocities[index])
        right_velocity = float(velocities[index + 1])
        if not (left_velocity < 0.0 and right_velocity > 0.0):
            continue
        left_time = float(times[index])
        right_time = float(times[index + 1])
        try:
            event_time = brentq(
                lambda current: float(dense_solution(current)[1]),
                left_time,
                right_time,
                xtol=1.0e-14,
                rtol=4.0 * np.finfo(float).eps,
            )
        except ValueError:
            continue
        event_state = np.asarray(dense_solution(event_time), dtype=float)
        scale_factor = float(event_state[0])
        velocity = float(event_state[1])
        acceleration = float(model.acceleration(scale_factor))
        return {
            "time": event_time,
            "scale_factor": scale_factor,
            "velocity": velocity,
            "acceleration": acceleration,
            "positive_acceleration": bool(acceleration > 0.0),
            "contraction_before": bool(left_velocity < 0.0),
            "expansion_after": bool(right_velocity > 0.0),
        }
    return None


def _diagnose(
    model: HomogeneousECModel,
    times: np.ndarray,
    states: np.ndarray,
) -> dict[str, np.ndarray]:
    scale_factor = np.asarray(states[0], dtype=float)
    velocity = np.asarray(states[1], dtype=float)
    source = model.source_arrays(scale_factor)
    hubble = velocity / scale_factor
    acceleration = np.asarray(model.acceleration(scale_factor), dtype=float)
    constraint = (
        velocity**2
        + model.curvature_k
        - model.matter.kappa * source["effective_density"] * scale_factor**2 / 3.0
    )
    constraint_scale = np.maximum.reduce(
        [
            np.abs(velocity**2 + model.curvature_k),
            np.abs(
                model.matter.kappa
                * source["effective_density"]
                * scale_factor**2
                / 3.0
            ),
            np.ones_like(scale_factor),
        ]
    )
    relative_constraint = np.abs(constraint) / constraint_scale

    if times.size >= 3:
        derivative = np.gradient(
            source["effective_density"], times, edge_order=2
        )
    elif times.size == 2:
        derivative = np.gradient(source["effective_density"], times)
    else:
        derivative = np.zeros_like(source["effective_density"])
    conservation_fd = derivative + 3.0 * hubble * (
        source["effective_density"] + source["effective_pressure"]
    )
    conservation_fd_scale = np.maximum.reduce(
        [
            np.abs(derivative),
            np.abs(
                3.0
                * hubble
                * (source["effective_density"] + source["effective_pressure"])
            ),
            np.ones_like(scale_factor),
        ]
    )
    relative_conservation_fd = np.abs(conservation_fd) / conservation_fd_scale
    # Evaluate the analytically reduced identity rather than subtracting two
    # enormous terms near a GR floor. For p=w*rho, the q terms cancel exactly
    # and the remaining coefficient is -4+3*(1+w), which is zero for radiation.
    radiation_coefficient = -4.0 + 3.0 * (1.0 + model.matter.radiation_w)
    conservation_exact = (
        hubble * source["raw_density"] * radiation_coefficient
    )

    curvature_scale = (velocity**2 + model.curvature_k) / scale_factor**2
    ricci_scalar = -6.0 * (acceleration / scale_factor + curvature_scale)
    kretschmann = 12.0 * (
        (acceleration / scale_factor) ** 2 + curvature_scale**2
    )
    return {
        "scale_factor": scale_factor,
        "velocity": velocity,
        **source,
        "hubble": hubble,
        "acceleration": acceleration,
        "constraint_residual": constraint,
        "relative_constraint_residual": relative_constraint,
        "conservation_residual_fd": conservation_fd,
        "relative_conservation_residual_fd": relative_conservation_fd,
        "conservation_residual_exact": conservation_exact,
        "curvature_scalar": ricci_scalar,
        "kretschmann_scalar": kretschmann,
    }


def integrate(
    model: HomogeneousECModel,
    options: IntegrationOptions = IntegrationOptions(),
) -> SimulationResult:
    """Integrate one explicit initial state without repairing it."""

    initial_constraint = model.initial_constraint_audit()
    if not bool(initial_constraint["accepted"]):
        return _empty_result(
            model,
            options,
            classification=CLASS_INCONSISTENT,
            message="initial state failed the closed Friedmann constraint audit",
            failure_reason="initial_constraint_residual_exceeds_tolerance",
            initial_constraint=initial_constraint,
        )
    if options.t_end <= model.initial.time:
        return _empty_result(
            model,
            options,
            classification=CLASS_FAILURE,
            message="integration end must be after the initial time",
            failure_reason="invalid_time_interval",
            initial_constraint=initial_constraint,
        )
    if options.scale_floor >= model.initial.scale_factor:
        return _empty_result(
            model,
            options,
            classification=CLASS_FAILURE,
            message="scale floor must be below the initial scale factor",
            failure_reason="invalid_scale_floor",
            initial_constraint=initial_constraint,
        )

    floor_event = _make_floor_event(options.scale_floor)
    kwargs: dict[str, Any] = {
        "fun": model.rhs,
        "t_span": (model.initial.time, options.t_end),
        "y0": np.array(
            [model.initial.scale_factor, model.initial.velocity], dtype=float
        ),
        "method": options.method,
        "rtol": options.rtol,
        "atol": options.atol,
        "events": floor_event,
        "dense_output": True,
    }
    if not math.isinf(options.max_step):
        kwargs["max_step"] = options.max_step

    try:
        solution = solve_ivp(**kwargs)
    except (ValueError, RuntimeError, FloatingPointError) as error:
        return _empty_result(
            model,
            options,
            classification=CLASS_FAILURE,
            message=f"solver raised {type(error).__name__}: {error}",
            failure_reason="solver_exception",
            initial_constraint=initial_constraint,
        )

    floor_times = [
        float(value)
        for value in (
            solution.t_events[0] if solution.t_events else np.array([])
        )
    ]
    floor_reached = bool(floor_times)
    end_time = float(floor_times[0] if floor_reached else solution.t[-1])
    times, states = _sample_solution(
        solution,
        start_time=model.initial.time,
        end_time=end_time,
        output_points=options.output_points,
    )
    if floor_reached and states.shape[1] > 0:
        # ``dense_output`` interpolation can undershoot the terminal event by
        # a few ulps. Represent the recorded boundary sample exactly at the
        # declared model floor; this is not an ODE-state repair or projection.
        states[0, -1] = options.scale_floor
    try:
        diagnostics = _diagnose(model, times, states)
    except (ValueError, FloatingPointError) as error:
        return _empty_result(
            model,
            options,
            classification=CLASS_FAILURE,
            message=f"diagnostic evaluation failed: {error}",
            failure_reason="diagnostic_domain_failure",
            initial_constraint=initial_constraint,
        )

    bounce = _find_bounce(solution.sol, times, diagnostics["velocity"], model)
    warnings: list[str] = []
    if solution.status < 0:
        classification = CLASS_FAILURE
        failure_reason = "solver_status_negative"
    elif floor_reached:
        classification = CLASS_FLOOR
        failure_reason = "positive_scale_factor_floor_reached"
    elif bounce is not None and bool(bounce["positive_acceleration"]):
        classification = CLASS_LOCAL_BOUNCE
        failure_reason = None
    else:
        classification = CLASS_NO_BOUNCE
        failure_reason = None

    if (
        float(np.max(diagnostics["relative_constraint_residual"]))
        > max(1.0e-5, 1000.0 * options.rtol)
    ):
        warnings.append("constraint drift exceeds the local classification threshold")
    if (
        float(np.max(diagnostics["relative_conservation_residual_fd"]))
        > max(1.0e-5, 1000.0 * options.rtol)
    ):
        warnings.append("relative finite-difference conservation residual is elevated")

    return SimulationResult(
        times=times,
        scale_factor=diagnostics["scale_factor"],
        velocity=diagnostics["velocity"],
        raw_density=diagnostics["raw_density"],
        raw_pressure=diagnostics["raw_pressure"],
        number_density=diagnostics["number_density"],
        spin_density_squared=diagnostics["spin_density_squared"],
        spin_correction=diagnostics["spin_correction"],
        effective_density=diagnostics["effective_density"],
        effective_pressure=diagnostics["effective_pressure"],
        hubble=diagnostics["hubble"],
        acceleration=diagnostics["acceleration"],
        constraint_residual=diagnostics["constraint_residual"],
        relative_constraint_residual=diagnostics["relative_constraint_residual"],
        conservation_residual_fd=diagnostics["conservation_residual_fd"],
        relative_conservation_residual_fd=diagnostics[
            "relative_conservation_residual_fd"
        ],
        conservation_residual_exact=diagnostics["conservation_residual_exact"],
        curvature_scalar=diagnostics["curvature_scalar"],
        kretschmann_scalar=diagnostics["kretschmann_scalar"],
        method=options.method,
        rtol=options.rtol,
        atol=options.atol,
        success=bool(solution.success),
        solver_status=int(solution.status),
        message=str(solution.message),
        nfev=int(solution.nfev),
        classification=classification,
        failure_reason=failure_reason,
        floor_reached=floor_reached,
        floor_event_times=floor_times,
        bounce=bounce,
        warnings=warnings,
        initial_constraint=initial_constraint,
    )


def compare_solvers(
    model: HomogeneousECModel,
    options: IntegrationOptions = IntegrationOptions(),
    methods: tuple[str, ...] = ("DOP853", "RK45", "Radau"),
) -> dict[str, SimulationResult]:
    """Run a fixed model and interval through several named solvers."""

    results: dict[str, SimulationResult] = {}
    for method in methods:
        solver_options = IntegrationOptions(
            method=method,
            rtol=options.rtol,
            atol=options.atol,
            t_end=options.t_end,
            output_points=options.output_points,
            scale_floor=options.scale_floor,
            max_step=options.max_step,
        )
        results[method] = integrate(model, solver_options)
    return results


def confirm_bounce(
    results: Mapping[str, SimulationResult],
    *,
    time_tolerance: float = 1.0e-6,
    scale_tolerance: float = 1.0e-6,
) -> dict[str, Any]:
    """Require local bounce criteria and cross-solver agreement."""

    candidates = [
        result
        for result in results.values()
        if result.classification == CLASS_LOCAL_BOUNCE
        and result.bounce is not None
        and result.success
        and not result.floor_reached
    ]
    if not candidates or len(candidates) != len(results):
        return {
            "classification": CLASS_NO_BOUNCE,
            "confirmed": False,
            "reason": "not_all_solver_runs_have_local_bounce_candidates",
            "solver_count": len(results),
            "candidate_count": len(candidates),
        }
    bounce_times = np.array(
        [float(result.bounce["time"]) for result in candidates], dtype=float
    )
    bounce_scales = np.array(
        [float(result.bounce["scale_factor"]) for result in candidates],
        dtype=float,
    )
    time_spread = float(np.max(bounce_times) - np.min(bounce_times))
    scale_spread = float(np.max(bounce_scales) - np.min(bounce_scales))
    confirmed = time_spread <= time_tolerance and scale_spread <= scale_tolerance
    return {
        "classification": (
            CLASS_CONFIRMED_BOUNCE if confirmed else CLASS_LOCAL_BOUNCE
        ),
        "confirmed": confirmed,
        "reason": (
            "solver_and_event_agreement"
            if confirmed
            else "solver_event_spread_exceeds_tolerance"
        ),
        "solver_count": len(results),
        "candidate_count": len(candidates),
        "bounce_time_min": float(np.min(bounce_times)),
        "bounce_time_max": float(np.max(bounce_times)),
        "bounce_time_spread": time_spread,
        "bounce_scale_min": float(np.min(bounce_scales)),
        "bounce_scale_max": float(np.max(bounce_scales)),
        "bounce_scale_spread": scale_spread,
        "time_tolerance": time_tolerance,
        "scale_tolerance": scale_tolerance,
    }
