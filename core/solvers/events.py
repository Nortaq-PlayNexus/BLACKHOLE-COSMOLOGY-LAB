"""Reusable event functions for scale-factor and bounce detection."""

from __future__ import annotations

import numpy as np

from .integrator import NamedEvent


def scale_floor_event(index: int, floor: float, *, name: str = "scale_factor_floor") -> NamedEvent:
    """Create a terminal event for a scale factor reaching its domain floor."""

    def event(_time: float, state: np.ndarray) -> float:
        return float(state[index] - floor)

    event.terminal = True  # type: ignore[attr-defined]
    event.direction = -1.0  # type: ignore[attr-defined]
    return NamedEvent(name, event)


def zero_crossing_event(
    function,
    *,
    name: str,
    direction: float = 0.0,
    terminal: bool = False,
) -> NamedEvent:
    """Wrap a scalar event function with explicit SciPy attributes."""

    def event(time: float, state: np.ndarray) -> float:
        return float(function(time, state))

    event.direction = direction  # type: ignore[attr-defined]
    event.terminal = terminal  # type: ignore[attr-defined]
    return NamedEvent(name, event)
