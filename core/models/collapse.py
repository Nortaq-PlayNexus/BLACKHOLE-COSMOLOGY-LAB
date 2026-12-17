"""Verified reduced homogeneous collapse prototype.

This module intentionally reuses the sourced scale-factor equations while
adding a radius/horizon diagnostic. It does not claim to solve the full
Tolman metric system.
"""

from __future__ import annotations

import numpy as np

from core.models.config import CollapseParameters, ModelID, SolverConfig
from core.models.flrw import FLRWModel
from core.models.result import SimulationResult
from core.solvers.events import zero_crossing_event


class ReducedCollapseModel(FLRWModel):
    """Closed homogeneous reduction of a Tolman interior."""

    def __init__(self, parameters: CollapseParameters, *, include_spin: bool = False):
        parameters.validate()
        super().__init__(
            parameters=parameters,
            model_id=ModelID.REDUCED_COLLAPSE,
            use_spin=include_spin,
            record_bounce_events=include_spin,
        )

    @property
    def collapse_parameters(self) -> CollapseParameters:
        return self.parameters  # type: ignore[return-value]

    def events(self):
        events = super().events()
        p = self.collapse_parameters
        events.append(
            zero_crossing_event(
                lambda _t, state: p.initial_radius * state[0] / p.a0
                - p.schwarzschild_radius,
                name="reduced_horizon_crossing",
                direction=-1.0,
            )
        )
        return events

    def diagnostics(self, time: np.ndarray, states: np.ndarray) -> dict[str, np.ndarray]:
        result = super().diagnostics(time, states)
        p = self.collapse_parameters
        result["reduced_areal_radius"] = p.initial_radius * result["a"] / p.a0
        result["horizon_gap"] = result["reduced_areal_radius"] - p.schwarzschild_radius
        result["collapse_curvature_indicator"] = np.abs(result["curvature_proxy"])
        return result

    def solve(
        self,
        *,
        t_start: float,
        t_end: float,
        output_points: int,
        solver: SolverConfig,
    ) -> SimulationResult:
        result = super().solve(
            t_start=t_start,
            t_end=t_end,
            output_points=output_points,
            solver=solver,
        )
        result.metadata.update(
            {
                "research_prototype": True,
                "scope": "homogeneous reduced collapse; not full Tolman solution",
                "include_spin": self.use_spin,
            }
        )
        return result
