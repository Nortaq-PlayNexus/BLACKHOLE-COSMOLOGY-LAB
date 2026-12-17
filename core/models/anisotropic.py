"""Sourced Kantowski–Sachs Einstein–Cartan research prototype."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from core.equations.einstein_cartan import effective_source
from core.models.config import AnisotropicParameters, ModelID, SolverConfig
from core.models.result import SimulationResult
from core.physics.constants import KAPPA
from core.physics.diagnostics import ricci_scalar_proxy
from core.solvers.events import scale_floor_event, zero_crossing_event
from core.solvers.integrator import integrate_ivp


@dataclass
class KantowskiSachsModel:
    """Integrate the three sourced equations in provenance equation (10)."""

    parameters: AnisotropicParameters

    def __post_init__(self) -> None:
        self.parameters.validate()

    @property
    def model_id(self) -> ModelID:
        return ModelID.KANTOWSKI_SACHS

    def mean_scale(self, X: float | np.ndarray, Y: float | np.ndarray):
        p = self.parameters
        initial_volume = p.X0 * p.Y0**2
        return (np.asarray(X) * np.asarray(Y) ** 2 / initial_volume) ** (1.0 / 3.0)

    def source_at(self, X: float, Y: float) -> tuple[float, float, dict[str, float]]:
        a = float(self.mean_scale(X, Y))
        p = self.parameters
        rho_eff, pressure_eff, components = effective_source(
            a,
            a0=1.0,
            rho_m0=p.rho_m0,
            rho_r0=p.rho_r0,
            rho_vacuum0=p.rho_vacuum0,
            spin_number_density0=p.spin_number_density0,
            spin_alpha=p.spin_alpha,
        )
        return float(rho_eff), float(pressure_eff), {
            key: float(np.asarray(value)) for key, value in components.items()
        }

    def initial_state(self) -> np.ndarray:
        p = self.parameters
        return np.array([p.X0, p.Y0, p.X_velocity0, p.Y_velocity0], dtype=float)

    def rhs(self, _time: float, state: np.ndarray) -> np.ndarray:
        X, Y, X_dot, Y_dot = state
        p = self.parameters
        # The terminal events own the configured positive floor. The RHS is
        # allowed to be sampled slightly below that floor while solve_ivp
        # brackets the event, but never at the true zero boundary.
        if X <= 0.0 or Y <= 0.0:
            raise FloatingPointError("Kantowski–Sachs scale factor reached zero")
        rho_eff, pressure_eff, _ = self.source_at(float(X), float(Y))
        geometric_Y = (Y_dot**2 + 1.0) / Y**2
        Y_ddot = 0.5 * Y * (-KAPPA * pressure_eff + p.cosmological_constant - geometric_Y)
        X_ddot = X * (
            -KAPPA * pressure_eff
            + p.cosmological_constant
            - Y_ddot / Y
            - X_dot * Y_dot / (X * Y)
        )
        return np.array([X_dot, Y_dot, X_ddot, Y_ddot], dtype=float)

    def events(self):
        p = self.parameters
        return [
            scale_floor_event(0, p.min_scale_factor, name="X_scale_factor_floor"),
            scale_floor_event(1, p.min_scale_factor, name="Y_scale_factor_floor"),
            zero_crossing_event(
                lambda _t, state: state[3] / state[1],
                name="H_Y_zero_crossing",
                direction=1.0,
            ),
            zero_crossing_event(
                lambda _t, state: (state[2] / state[0] + 2.0 * state[3] / state[1]) / 3.0,
                name="mean_H_zero_crossing",
                direction=1.0,
            ),
        ]

    def diagnostics(self, time: np.ndarray, states: np.ndarray) -> dict[str, np.ndarray]:
        X, Y, X_dot, Y_dot = states
        p = self.parameters
        mean_a = self.mean_scale(X, Y)
        H_X = X_dot / X
        H_Y = Y_dot / Y
        H_mean = (H_X + 2.0 * H_Y) / 3.0
        shear = (H_X - H_Y) ** 2 / 3.0
        rho_eff = np.empty_like(mean_a)
        pressure_eff = np.empty_like(mean_a)
        source_components: dict[str, list[float]] = {}
        accelerations_X = np.empty_like(mean_a)
        accelerations_Y = np.empty_like(mean_a)
        for index, (x_value, y_value) in enumerate(zip(X, Y)):
            rho_value, pressure_value, components = self.source_at(float(x_value), float(y_value))
            rho_eff[index] = rho_value
            pressure_eff[index] = pressure_value
            for key, value in components.items():
                source_components.setdefault(key, []).append(value)
            second_derivatives = self.rhs(0.0, np.array([x_value, y_value, X_dot[index], Y_dot[index]]))
            accelerations_X[index] = second_derivatives[2]
            accelerations_Y[index] = second_derivatives[3]
        constraint = (
            (Y_dot**2 + 1.0) / Y**2
            + 2.0 * X_dot * Y_dot / (X * Y)
            - (KAPPA * rho_eff + p.cosmological_constant)
        )
        # The source component arrays are assembled below. The exact
        # chain-rule residual is evaluated after those arrays are available.
        source_arrays = {key: np.asarray(values, dtype=float) for key, values in source_components.items()}
        rho_total = source_arrays.get("rho_total", rho_eff)
        p_total = source_arrays.get("p_total", pressure_eff)
        spin = source_arrays.get("spin_correction", np.zeros_like(mean_a))
        continuity = (
            -3.0 * H_mean * (rho_total + p_total)
            + 6.0 * H_mean * spin
            + 3.0 * H_mean * (rho_eff + pressure_eff)
        )
        return {
            "X": X,
            "Y": Y,
            "X_dot": X_dot,
            "Y_dot": Y_dot,
            "a_mean": np.asarray(mean_a, dtype=float),
            "H_X": H_X,
            "H_Y": H_Y,
            "H_mean": H_mean,
            "shear_scalar": shear,
            "rho_eff": rho_eff,
            "p_eff": pressure_eff,
            "acceleration_X": accelerations_X,
            "acceleration_Y": accelerations_Y,
            "curvature_proxy": np.asarray(
                ricci_scalar_proxy(rho_eff, pressure_eff, p.cosmological_constant),
                dtype=float,
            ),
            "constraint_residual": constraint,
            "continuity_residual": continuity,
            **source_arrays,
        }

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
                time=np.array([t_start]),
                data={},
                metadata={"exception": outcome.exception, "research_prototype": True},
                event_times=outcome.event_times,
                warnings=outcome.warnings,
                solver_success=False,
                solver_status=-1,
                solver_message=outcome.exception or "solver did not return a result",
            )
        solution = outcome.solution
        return SimulationResult(
            model_id=str(self.model_id),
            time=solution.t,
            data=self.diagnostics(solution.t, solution.y),
            metadata={
                "research_prototype": True,
                "particle_production_enabled": False,
                "state_names": ["X", "Y", "X_dot", "Y_dot"],
            },
            event_times=outcome.event_times,
            warnings=outcome.warnings,
            solver_success=bool(solution.success),
            solver_status=int(solution.status),
            solver_message=str(solution.message),
        )
