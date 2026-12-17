"""Controlled wrapper around :func:`scipy.integrate.solve_ivp`."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Sequence
import warnings

import numpy as np
from scipy.integrate import solve_ivp

from core.models.config import SolverConfig


EventFunction = Callable[[float, np.ndarray], float]
RHSFunction = Callable[[float, np.ndarray], np.ndarray]


@dataclass
class NamedEvent:
    """An event function with a stable manifest name."""

    name: str
    function: EventFunction


@dataclass
class IntegrationOutcome:
    """Solver output, warnings, and event records."""

    solution: Any
    event_times: dict[str, list[float]] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    exception: str | None = None

    @property
    def success(self) -> bool:
        return bool(self.solution is not None and self.solution.success)


def integrate_ivp(
    rhs: RHSFunction,
    *,
    t_span: tuple[float, float],
    y0: Sequence[float],
    t_eval: np.ndarray,
    solver: SolverConfig,
    events: Sequence[NamedEvent] = (),
) -> IntegrationOutcome:
    """Integrate without silently changing solver methods or clipping values."""

    solver.validate()
    initial = np.asarray(y0, dtype=float)
    if initial.ndim != 1 or initial.size == 0:
        raise ValueError("y0 must be a non-empty one-dimensional vector")
    if not np.all(np.isfinite(initial)):
        raise ValueError("y0 contains a non-finite value")
    if np.any(np.diff(t_eval) < 0.0):
        raise ValueError("t_eval must be sorted")

    warning_messages: list[str] = []

    def checked_rhs(time: float, state: np.ndarray) -> np.ndarray:
        if not np.all(np.isfinite(state)):
            raise FloatingPointError(f"Non-finite state encountered at t={time!r}")
        derivative = np.asarray(rhs(time, state), dtype=float)
        if derivative.shape != state.shape:
            raise ValueError(
                f"RHS returned shape {derivative.shape}; expected {state.shape}"
            )
        if not np.all(np.isfinite(derivative)):
            raise FloatingPointError(f"Non-finite derivative encountered at t={time!r}")
        return derivative

    scipy_events: list[EventFunction] = []
    for named in events:
        event = named.function
        scipy_events.append(event)

    options = {
        "method": solver.method,
        "rtol": solver.rtol,
        "atol": solver.atol,
        "max_step": solver.max_step,
        "dense_output": solver.dense_output,
        "events": scipy_events or None,
    }
    if solver.first_step is not None:
        options["first_step"] = solver.first_step

    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            solution = solve_ivp(
                checked_rhs,
                t_span,
                initial,
                t_eval=t_eval,
                **options,
            )
            warning_messages.extend(str(item.message) for item in caught)
    except (FloatingPointError, ValueError, OverflowError, RuntimeError) as exc:
        return IntegrationOutcome(
            solution=None,
            warnings=warning_messages,
            exception=f"{type(exc).__name__}: {exc}",
        )

    event_times: dict[str, list[float]] = {}
    if solution.t_events is not None:
        for named, values in zip(events, solution.t_events):
            event_times[named.name] = [float(value) for value in values]
    if not solution.success:
        warning_messages.append(
            f"solve_ivp reported failure status={solution.status}: {solution.message}"
        )
    return IntegrationOutcome(
        solution=solution,
        event_times=event_times,
        warnings=warning_messages,
    )
