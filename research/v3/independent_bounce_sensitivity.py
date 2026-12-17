"""Independent Phase 3 bounce and convention-sensitivity experiments.

The script intentionally does not import the production ``core`` package.
It represents the random-spin-fluid and Dirac-spinor reductions separately,
integrates only their explicitly stated second-order background equations, and
records constraint/continuity diagnostics instead of silently repairing an
inconsistent initial condition.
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
A0 = 1.0
RHO0 = 1.0
BASE_Q0 = 0.04
T_END = 5.0
OUTPUT_POINTS = 1601
MIN_SCALE_FACTOR = 1.0e-4
BASE_ALPHA_SPIN = KAPPA / 32.0
DIRAC_ALPHA = 9.0 * KAPPA / 16.0


def source(
    scale_factor: np.ndarray | float,
    *,
    q0: float,
    a0: float = A0,
    rho0: float = RHO0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return raw radiation density, pressure, and spin correction."""

    a = np.asarray(scale_factor, dtype=float)
    ratio = a / a0
    rho = rho0 * ratio**-4.0
    pressure = rho / 3.0
    correction = q0 * ratio**-6.0
    return rho, pressure, correction


def effective_source(
    scale_factor: np.ndarray | float,
    *,
    q0: float,
    pressure_sign: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return raw and effective sources for one named pressure convention.

    ``pressure_sign=-1`` is the random-spin-fluid reduction.
    ``pressure_sign=+1`` is the Dirac-spinor reduction.
    """

    rho, pressure, correction = source(scale_factor, q0=q0)
    rho_eff = rho - correction
    pressure_eff = pressure + pressure_sign * correction
    return rho, pressure, rho_eff, pressure_eff


def initial_velocity(q0: float, factor: float = 1.0) -> float:
    """Return the contracting branch, optionally with an inconsistency factor."""

    constraint_speed = math.sqrt(KAPPA * (RHO0 - q0) / 3.0)
    return -factor * constraint_speed


def _floor_event(_time: float, state: np.ndarray) -> float:
    return float(state[0] - MIN_SCALE_FACTOR)


_floor_event.terminal = True  # type: ignore[attr-defined]
_floor_event.direction = -1.0  # type: ignore[attr-defined]


def _hubble_zero_event(_time: float, state: np.ndarray) -> float:
    return float(state[1] / state[0])


_hubble_zero_event.terminal = False  # type: ignore[attr-defined]
_hubble_zero_event.direction = 1.0  # type: ignore[attr-defined]


def integrate_case(
    *,
    q0: float,
    pressure_sign: int,
    method: str = "DOP853",
    rtol: float = 1.0e-10,
    atol: float = 1.0e-12,
    velocity_factor: float = 1.0,
    t_end: float = T_END,
) -> dict[str, Any]:
    """Integrate one explicit effective-source representation."""

    if not 0.0 < q0 < RHO0:
        raise ValueError("q0 must lie strictly between zero and RHO0")

    def rhs(_time: float, state: np.ndarray) -> np.ndarray:
        a, velocity = state
        if a <= 0.0:
            raise FloatingPointError("scale factor reached zero")
        _rho, _p, rho_eff, pressure_eff = effective_source(
            float(a), q0=q0, pressure_sign=pressure_sign
        )
        acceleration_over_a = -KAPPA * (rho_eff + 3.0 * pressure_eff) / 6.0
        return np.array([velocity, a * float(acceleration_over_a)], dtype=float)

    initial = np.array([A0, initial_velocity(q0, velocity_factor)], dtype=float)
    time_grid = np.linspace(0.0, t_end, OUTPUT_POINTS)
    solution = solve_ivp(
        rhs,
        (0.0, t_end),
        initial,
        method=method,
        rtol=rtol,
        atol=atol,
        t_eval=time_grid,
        dense_output=True,
        events=(_floor_event, _hubble_zero_event),
    )

    a_values = np.asarray(solution.y[0], dtype=float)
    velocity_values = np.asarray(solution.y[1], dtype=float)
    rho, _pressure, rho_eff, pressure_eff = effective_source(
        a_values, q0=q0, pressure_sign=pressure_sign
    )
    hubble = velocity_values / a_values
    constraint = hubble**2 - KAPPA * rho_eff / 3.0
    # This is an exact component-law diagnostic for the stipulated scalings.
    rho_eff_dot = -4.0 * hubble * rho + 6.0 * hubble * (
        q0 * (a_values / A0) ** -6.0
    )
    continuity = rho_eff_dot + 3.0 * hubble * (rho_eff + pressure_eff)

    events = solution.t_events[1]
    if events.size:
        bounce_time = float(events[0])
        bounce_state = np.asarray(solution.y_events[1][0], dtype=float)
        bounce_a = float(bounce_state[0])
        bounce_velocity = float(bounce_state[1])
        _rho_b, _p_b, rho_eff_b, pressure_eff_b = effective_source(
            bounce_a, q0=q0, pressure_sign=pressure_sign
        )
        bounce_acceleration = bounce_a * float(
            -KAPPA * (rho_eff_b + 3.0 * pressure_eff_b) / 6.0
        )
    else:
        bounce_time = None
        bounce_a = None
        bounce_velocity = None
        bounce_acceleration = None

    return {
        "q0": float(q0),
        "pressure_sign": int(pressure_sign),
        "pressure_convention": (
            "p_eff=p-q" if pressure_sign == -1 else "p_eff=p+q"
        ),
        "method": method,
        "rtol": rtol,
        "atol": atol,
        "velocity_factor": velocity_factor,
        "success": bool(solution.success),
        "status": int(solution.status),
        "message": str(solution.message),
        "nfev": int(solution.nfev),
        "sample_count": int(solution.t.size),
        "initial_velocity": float(initial[1]),
        "initial_constraint_residual": float(
            initial[1] ** 2 - KAPPA * (RHO0 - q0) / 3.0
        ),
        "analytic_bounce_scale_factor": float(A0 * math.sqrt(q0 / RHO0)),
        "bounce_event_count": int(events.size),
        "bounce_time": bounce_time,
        "bounce_scale_factor": bounce_a,
        "bounce_velocity": bounce_velocity,
        "bounce_acceleration": bounce_acceleration,
        "positive_bounce_acceleration": (
            None if bounce_acceleration is None else bounce_acceleration > 0.0
        ),
        "floor_event_count": int(solution.t_events[0].size),
        "max_constraint_residual": float(np.max(np.abs(constraint))),
        "max_exact_continuity_residual": float(np.max(np.abs(continuity))),
        "final_scale_factor": float(a_values[-1]),
        "final_hubble": float(hubble[-1]),
        "finite_solution": bool(np.all(np.isfinite(solution.y))),
    }


def run_sensitivity() -> dict[str, Any]:
    """Run the reproducibility and sensitivity matrix."""

    solver_crosscheck = {
        method: integrate_case(q0=BASE_Q0, pressure_sign=-1, method=method)
        for method in ("RK45", "DOP853", "Radau", "BDF")
    }
    tolerances = {
        f"rtol={rtol:g},atol={atol:g}": integrate_case(
            q0=BASE_Q0,
            pressure_sign=-1,
            rtol=rtol,
            atol=atol,
        )
        for rtol, atol in (
            (1.0e-7, 1.0e-9),
            (1.0e-9, 1.0e-11),
            (1.0e-10, 1.0e-12),
            (1.0e-11, 1.0e-13),
        )
    }
    initial_condition_sensitivity = {
        f"velocity_factor={factor:g}": integrate_case(
            q0=BASE_Q0,
            pressure_sign=-1,
            velocity_factor=factor,
        )
        for factor in (0.999, 1.0, 1.001)
    }
    spin_normalization = {
        f"q0_factor={factor:g}": integrate_case(
            q0=BASE_Q0 * factor,
            pressure_sign=-1,
        )
        for factor in (0.25, 1.0, 4.0)
    }

    # Holding n_f fixed while swapping alpha changes q0 by 18. Holding q0
    # fixed instead changes n_f and leaves the reduced background unchanged.
    fixed_number_density = integrate_case(
        q0=BASE_Q0 * (DIRAC_ALPHA / BASE_ALPHA_SPIN),
        pressure_sign=-1,
    )
    fixed_correction = integrate_case(q0=BASE_Q0, pressure_sign=-1)
    dirac_conserved_number = integrate_case(q0=BASE_Q0, pressure_sign=+1)

    return {
        "status": "independent numerical sensitivity audit",
        "model_scope": {
            "geometric_units": "G=c=hbar=1",
            "flat_curvature": 0.0,
            "cosmological_constant": 0.0,
            "raw_source": "rho=rho0*a^-4, p=rho/3",
            "number_law": "n=n0*a^-3, q=q0*a^-6",
            "selected_convention": "rho_eff=rho-q, p_eff=p-q",
            "alternative_convention": "rho_eff=rho-q, p_eff=p+q",
        },
        "coefficients": {
            "kappa": KAPPA,
            "alpha_spin_fluid": BASE_ALPHA_SPIN,
            "alpha_dirac_spinor": DIRAC_ALPHA,
            "alpha_ratio": DIRAC_ALPHA / BASE_ALPHA_SPIN,
        },
        "baseline": integrate_case(q0=BASE_Q0, pressure_sign=-1),
        "solver_crosscheck": solver_crosscheck,
        "tolerance_sensitivity": tolerances,
        "initial_condition_sensitivity": initial_condition_sensitivity,
        "spin_normalization_sensitivity": spin_normalization,
        "coefficient_sensitivity": {
            "fixed_n_f_alpha_dirac_pressure_minus": fixed_number_density,
            "fixed_q_alpha_dirac_pressure_minus": fixed_correction,
            "dirac_pressure_plus_conserved_n": dirac_conserved_number,
        },
        "interpretation": {
            "continuity_residual_for_pressure_minus": "0",
            "continuity_residual_for_pressure_plus": "6*H*q",
            "alternative_is_not_a_valid_swap": True,
            "initial_velocity_is_not_repaired": True,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run_sensitivity()
    encoded = json.dumps(result, indent=2, sort_keys=True)
    print(encoded)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded + "\n", encoding="utf-8")
    baseline = result["baseline"]
    return 0 if baseline["success"] and baseline["bounce_event_count"] == 1 else 2


if __name__ == "__main__":
    raise SystemExit(main())
