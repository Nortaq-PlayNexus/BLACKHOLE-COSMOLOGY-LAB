"""Independent reproduction of the v1 Einstein--Cartan bounce.

This script intentionally does not import ``core``.  It transcribes the
effective-fluid convention used by Popławski (2016, arXiv:1410.3881,
eqs. (9)--(12)) and Popławski (2021, arXiv:2008.02136, eq. (1)), then
integrates the resulting two-state ODE with SciPy directly.

It is an audit artifact, not a replacement model.  In particular, the
Cubero--Popławski 2020 convention is not silently combined with this one;
the audit report records that source discrepancy explicitly.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any

import numpy as np
from scipy.integrate import solve_ivp


KAPPA = 8.0 * math.pi
ALPHA = KAPPA / 32.0
A0 = 1.0
RHO_R0 = 1.0
SPIN_CORRECTION0 = 0.04
N0 = math.sqrt(SPIN_CORRECTION0 / ALPHA)
INITIAL_VELOCITY = -math.sqrt(KAPPA * (RHO_R0 - SPIN_CORRECTION0) / 3.0)
MIN_SCALE_FACTOR = 1.0e-4
T_END = 5.0
OUTPUT_POINTS = 1601
RTOL = 1.0e-10
ATOL = 1.0e-12


def source(a: float) -> tuple[float, float, float, float]:
    """Return ``rho``, ``p``, ``n``, and ``q=alpha*n²`` independently."""

    ratio = a / A0
    rho = RHO_R0 * ratio ** -4.0
    pressure = rho / 3.0
    number_density = N0 * ratio ** -3.0
    correction = ALPHA * number_density**2
    return rho, pressure, number_density, correction


def rhs(_time: float, state: np.ndarray) -> np.ndarray:
    a, velocity = state
    if a <= 0.0:
        raise FloatingPointError("scale factor reached zero")
    rho, pressure, _number_density, correction = source(float(a))
    rho_eff = rho - correction
    pressure_eff = pressure - correction
    acceleration_over_a = -KAPPA * (rho_eff + 3.0 * pressure_eff) / 6.0
    return np.array([velocity, a * acceleration_over_a], dtype=float)


def make_floor_event():
    def event(_time: float, state: np.ndarray) -> float:
        return float(state[0] - MIN_SCALE_FACTOR)

    event.terminal = True  # type: ignore[attr-defined]
    event.direction = -1.0  # type: ignore[attr-defined]
    return event


def make_hubble_event():
    def event(_time: float, state: np.ndarray) -> float:
        return float(state[1] / state[0])

    event.terminal = False  # type: ignore[attr-defined]
    event.direction = 1.0  # type: ignore[attr-defined]
    return event


def _json_float(value: float) -> float:
    return float(value)


def integrate(method: str):
    """Run the independent transcription with one explicitly named method."""

    time_grid = np.linspace(0.0, T_END, OUTPUT_POINTS)
    return solve_ivp(
        rhs,
        (0.0, T_END),
        np.array([A0, INITIAL_VELOCITY], dtype=float),
        method=method,
        rtol=RTOL,
        atol=ATOL,
        t_eval=time_grid,
        dense_output=True,
        events=(make_floor_event(), make_hubble_event()),
    )


def run() -> dict[str, Any]:
    time_grid = np.linspace(0.0, T_END, OUTPUT_POINTS)
    solution = integrate("DOP853")

    a = solution.y[0]
    velocity = solution.y[1]
    rho = RHO_R0 * (a / A0) ** -4.0
    pressure = rho / 3.0
    number_density = N0 * (a / A0) ** -3.0
    correction = ALPHA * number_density**2
    rho_eff = rho - correction
    pressure_eff = pressure - correction
    hubble = velocity / a
    constraint = hubble**2 - KAPPA * rho_eff / 3.0
    # This is the exact component-law continuity residual for the convention
    # being audited, not a finite-difference estimate.
    rho_eff_dot = -4.0 * hubble * rho + 6.0 * hubble * correction
    continuity = rho_eff_dot + 3.0 * hubble * (rho_eff + pressure_eff)

    bounce_times = solution.t_events[1]
    if bounce_times.size:
        bounce_time = float(bounce_times[0])
        bounce_state = np.asarray(solution.y_events[1][0], dtype=float)
        bounce_a = float(bounce_state[0])
        bounce_velocity = float(bounce_state[1])
        bounce_rho, bounce_pressure, bounce_n, bounce_correction = source(bounce_a)
        bounce_rho_eff = bounce_rho - bounce_correction
        bounce_pressure_eff = bounce_pressure - bounce_correction
        bounce_acceleration = bounce_a * (
            -KAPPA * (bounce_rho_eff + 3.0 * bounce_pressure_eff) / 6.0
        )
    else:
        bounce_time = None
        bounce_a = None
        bounce_velocity = None
        bounce_n = None
        bounce_correction = None
        bounce_rho_eff = None
        bounce_pressure_eff = None
        bounce_acceleration = None

    analytic_bounce_a = A0 * math.sqrt(ALPHA * N0**2 / RHO_R0)
    initial_constraint = INITIAL_VELOCITY**2 - KAPPA * (
        RHO_R0 - ALPHA * N0**2
    ) / 3.0
    solver_crosscheck: dict[str, dict[str, Any]] = {}
    for method in ("RK45", "DOP853", "Radau", "BDF"):
        cross_solution = integrate(method)
        cross_a = cross_solution.y[0]
        cross_velocity = cross_solution.y[1]
        cross_rho = RHO_R0 * (cross_a / A0) ** -4.0
        cross_n = N0 * (cross_a / A0) ** -3.0
        cross_correction = ALPHA * cross_n**2
        cross_constraint = (
            (cross_velocity / cross_a) ** 2
            - KAPPA * (cross_rho - cross_correction) / 3.0
        )
        cross_bounce = cross_solution.t_events[1]
        solver_crosscheck[method] = {
            "success": bool(cross_solution.success),
            "status": int(cross_solution.status),
            "nfev": int(cross_solution.nfev),
            "bounce_event_count": int(cross_bounce.size),
            "bounce_event_time": (
                None if not cross_bounce.size else float(cross_bounce[0])
            ),
            "bounce_event_scale_factor": (
                None
                if not cross_solution.y_events[1].size
                else float(cross_solution.y_events[1][0][0])
            ),
            "max_constraint_residual": _json_float(
                np.max(np.abs(cross_constraint))
            ),
        }
    return {
        "method": "independent direct transcription; scipy.solve_ivp",
        "source_convention": {
            "density": "rho_eff = rho - alpha*n_f^2",
            "pressure": "p_eff = p - alpha*n_f^2",
            "spin_density": "s^2 = n_f^2/8 in hbar=c=1",
            "alpha": "kappa/32 in hbar=c=1",
        },
        "units": {
            "G": 1.0,
            "c": 1.0,
            "hbar": 1.0,
            "kappa": KAPPA,
            "a_dimension": "dimensionless normalized scale factor",
            "density_dimension": "inverse-length-squared in geometrized units",
        },
        "initial_conditions": {
            "a0": A0,
            "rho_r0": RHO_R0,
            "n_f0": N0,
            "alpha": ALPHA,
            "spin_correction0": ALPHA * N0**2,
            "a_dot0": INITIAL_VELOCITY,
            "curvature_k": 0.0,
            "lambda": 0.0,
            "min_scale_factor": MIN_SCALE_FACTOR,
            "initial_constraint_residual": _json_float(initial_constraint),
        },
        "solver": {
            "method": "DOP853",
            "rtol": RTOL,
            "atol": ATOL,
            "t_end": T_END,
            "output_points": OUTPUT_POINTS,
            "success": bool(solution.success),
            "status": int(solution.status),
            "message": str(solution.message),
            "nfev": int(solution.nfev),
        },
        "independent_checks": {
            "finite_solution": bool(np.all(np.isfinite(solution.y))),
            "max_constraint_residual": _json_float(np.max(np.abs(constraint))),
            "max_exact_continuity_residual": _json_float(np.max(np.abs(continuity))),
            "analytic_bounce_scale_factor": analytic_bounce_a,
            "bounce_event_count": int(bounce_times.size),
            "bounce_event_time": bounce_time,
            "bounce_event_scale_factor": bounce_a,
            "bounce_event_scale_factor_error": (
                None if bounce_a is None else abs(bounce_a - analytic_bounce_a)
            ),
            "bounce_event_velocity": bounce_velocity,
            "bounce_rho_eff": bounce_rho_eff,
            "bounce_p_eff": bounce_pressure_eff,
            "bounce_acceleration": bounce_acceleration,
            "positive_bounce_acceleration": (
                None if bounce_acceleration is None else bounce_acceleration > 0.0
            ),
            "floor_event_count": int(solution.t_events[0].size),
        },
        "solver_crosscheck": solver_crosscheck,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run()
    encoded = json.dumps(result, indent=2, sort_keys=True)
    print(encoded)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    return 0 if result["solver"]["success"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
