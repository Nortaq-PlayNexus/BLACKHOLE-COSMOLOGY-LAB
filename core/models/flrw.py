"""Homogeneous FLRW and effective Einstein–Cartan scale-factor models."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

from core.equations.einstein_cartan import effective_source
from core.equations.gr import (
    acceleration_over_scale,
    continuity_residual,
    friedmann_constraint_residual,
    friedmann_hubble_squared,
    total_density_pressure,
)
from core.models.config import CosmologyParameters, ModelID, SolverConfig
from core.models.result import SimulationResult
from core.physics.constants import KAPPA
from core.physics.diagnostics import ricci_scalar_proxy
from core.solvers.events import scale_floor_event, zero_crossing_event
from core.solvers.integrator import integrate_ivp


@dataclass
class FLRWModel:
    """Second-order scale-factor model with optional effective spin source."""

    parameters: CosmologyParameters
    model_id: ModelID = ModelID.GR_FLRW
    use_spin: bool = False
    record_bounce_events: bool = False

    def __post_init__(self) -> None:
        self.parameters.validate()

    @property
    def state_names(self) -> tuple[str, str]:
        return ("a", "a_dot")

    def source_at(self, a: float) -> tuple[float, float, dict[str, float]]:
        p = self.parameters
        if self.use_spin:
            rho_eff, pressure_eff, components = effective_source(
                a,
                a0=p.a0,
                rho_m0=p.rho_m0,
                rho_r0=p.rho_r0,
                rho_vacuum0=p.rho_vacuum0,
                spin_number_density0=p.spin_number_density0,
                spin_alpha=p.spin_alpha,
            )
            return float(rho_eff), float(pressure_eff), {
                key: float(np.asarray(value)) for key, value in components.items()
            }
        rho, pressure, components = total_density_pressure(
            a,
            a0=p.a0,
            rho_m0=p.rho_m0,
            rho_r0=p.rho_r0,
            rho_vacuum0=p.rho_vacuum0,
        )
        return float(rho), float(pressure), {
            key: float(np.asarray(value)) for key, value in components.items()
        }

    def initial_state(self) -> np.ndarray:
        p = self.parameters
        rho_eff, _pressure, _components = self.source_at(p.a0)
        h_squared = float(
            friedmann_hubble_squared(
                p.a0,
                rho_eff,
                curvature_k=p.curvature_k,
                cosmological_constant=p.cosmological_constant,
            )
        )
        if p.initial_velocity is None:
            if h_squared < 0.0:
                raise ValueError(
                    "Initial Friedmann constraint is negative; no real initial velocity exists"
                )
            velocity = p.a0 * np.sqrt(h_squared)
        else:
            velocity = p.initial_velocity
        return np.array([p.a0, velocity], dtype=float)

    def rhs(self, _time: float, state: np.ndarray) -> np.ndarray:
        a, velocity = state
        # The terminal floor event stops the integration at the configured
        # model-domain boundary. solve_ivp may evaluate the RHS slightly
        # below that event while bracketing its root, so only the true
        # singular boundary is rejected here; no value is clipped.
        if a <= 0.0:
            raise FloatingPointError("Scale factor reached zero")
        rho_eff, pressure_eff, _components = self.source_at(float(a))
        acceleration = float(
            acceleration_over_scale(
                rho_eff,
                pressure_eff,
                cosmological_constant=self.parameters.cosmological_constant,
            )
        )
        return np.array([velocity, a * acceleration], dtype=float)

    def events(self):
        p = self.parameters
        events = [scale_floor_event(0, p.min_scale_factor)]
        if self.record_bounce_events:
            events.append(
                zero_crossing_event(
                    lambda _t, state: state[1] / state[0],
                    name="hubble_zero_crossing",
                    direction=1.0,
                )
            )
        return events

    def diagnostics(
        self,
        time: np.ndarray,
        states: np.ndarray,
    ) -> dict[str, np.ndarray]:
        a = np.asarray(states[0], dtype=float)
        velocity = np.asarray(states[1], dtype=float)
        p = self.parameters
        if self.use_spin:
            rho_eff, pressure_eff, components = effective_source(
                a,
                a0=p.a0,
                rho_m0=p.rho_m0,
                rho_r0=p.rho_r0,
                rho_vacuum0=p.rho_vacuum0,
                spin_number_density0=p.spin_number_density0,
                spin_alpha=p.spin_alpha,
            )
        else:
            rho_eff, pressure_eff, components = total_density_pressure(
                a,
                a0=p.a0,
                rho_m0=p.rho_m0,
                rho_r0=p.rho_r0,
                rho_vacuum0=p.rho_vacuum0,
            )
        rho_eff_array = np.asarray(rho_eff, dtype=float)
        pressure_eff_array = np.asarray(pressure_eff, dtype=float)
        hubble = velocity / a
        acceleration_over_a = np.asarray(
            acceleration_over_scale(
                rho_eff_array,
                pressure_eff_array,
                cosmological_constant=p.cosmological_constant,
            ),
            dtype=float,
        )
        result = {
            "a": a,
            "a_dot": velocity,
            "H": hubble,
            "rho_eff": rho_eff_array,
            "p_eff": pressure_eff_array,
            "acceleration": a * acceleration_over_a,
            "curvature_proxy": np.asarray(
                ricci_scalar_proxy(
                    rho_eff_array,
                    pressure_eff_array,
                    p.cosmological_constant,
                ),
                dtype=float,
            ),
            "constraint_residual": np.asarray(
                friedmann_constraint_residual(
                    a,
                    velocity,
                    rho_eff_array,
                    curvature_k=p.curvature_k,
                    cosmological_constant=p.cosmological_constant,
                ),
                dtype=float,
            ),
        }
        result.update({key: np.asarray(value, dtype=float) for key, value in components.items()})
        if "rho_total" not in result:
            result["rho_total"] = result["rho_eff"]
        if "p_total" not in result:
            result["p_total"] = result["p_eff"]
        # The component laws provide an independent chain-rule residual. A
        # finite-difference residual is retained separately because it is
        # expected to be less accurate near a steep bounce or a domain event.
        spin = result.get("spin_correction", np.zeros_like(a))
        expected_rho_dot = -3.0 * hubble * (
            result["rho_total"] + result["p_total"]
        ) + 6.0 * hubble * spin
        result["continuity_residual"] = expected_rho_dot + 3.0 * hubble * (
            result["rho_eff"] + result["p_eff"]
        )
        result["continuity_fd_residual"] = continuity_residual(
            time,
            result["rho_eff"],
            result["p_eff"],
            result["H"],
        )
        return result

    def solve(
        self,
        *,
        t_start: float,
        t_end: float,
        output_points: int,
        solver: SolverConfig,
    ) -> SimulationResult:
        t_eval = np.linspace(t_start, t_end, output_points)
        outcome = integrate_ivp(
            self.rhs,
            t_span=(t_start, t_end),
            y0=self.initial_state(),
            t_eval=t_eval,
            solver=solver,
            events=self.events(),
        )
        if outcome.solution is None:
            return SimulationResult(
                model_id=str(self.model_id),
                time=np.array([t_start], dtype=float),
                data={},
                metadata={"exception": outcome.exception},
                event_times=outcome.event_times,
                warnings=outcome.warnings,
                solver_success=False,
                solver_status=-1,
                solver_message=outcome.exception or "solver did not return a result",
            )
        solution = outcome.solution
        diagnostics = self.diagnostics(solution.t, solution.y)
        event_details: dict[str, list[dict[str, float]]] = {}
        if solution.y_events is not None:
            for event, times, states in zip(self.events(), solution.t_events, solution.y_events):
                details: list[dict[str, float]] = []
                for event_time, event_state in zip(times, states):
                    scalar_state = np.asarray(event_state, dtype=float).reshape(2, 1)
                    event_data = self.diagnostics(
                        np.asarray([event_time], dtype=float),
                        scalar_state,
                    )
                    details.append(
                        {
                            "time": float(event_time),
                            "a": float(event_data["a"][0]),
                            "H": float(event_data["H"][0]),
                            "acceleration": float(event_data["acceleration"][0]),
                        }
                    )
                event_details[event.name] = details
        return SimulationResult(
            model_id=str(self.model_id),
            time=solution.t,
            data=diagnostics,
            metadata={
                "state_names": list(self.state_names),
                "use_spin": self.use_spin,
                "curvature_k": self.parameters.curvature_k,
                "cosmological_constant": self.parameters.cosmological_constant,
                "event_details": event_details,
            },
            event_times=outcome.event_times,
            warnings=outcome.warnings,
            solver_success=bool(solution.success),
            solver_status=int(solution.status),
            solver_message=str(solution.message),
        )
