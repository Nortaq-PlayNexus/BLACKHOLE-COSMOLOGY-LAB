"""Phase 10 independent retrospective calculations.

This module reproduces the homogeneous turning point without importing a
historical solver, tracks it across the Phase 9 causal boundary, recomputes the
Phase 5 trapped-slice diagnostics from saved radial data, and tabulates the
separate matter branches.  It is an audit engine, not a collapse solver.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
from pathlib import Path
from typing import Any, Callable

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

REPO_ROOT = Path(__file__).resolve().parents[3]
V10_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = V10_ROOT / "artifacts"


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _x(a: float, q0: float, rho0: float) -> float:
    return (q0 / rho0) * a ** (-2)


def _sound_speed_squared(w: float, x: float) -> float | None:
    W = (1 + w) - 2 * x
    if abs(W) < 1.0e-14:
        return None
    return (w * (1 + w) - 2 * x) / W


def _region(w: float, x: float) -> str:
    W = (1 + w) - 2 * x
    cs2 = _sound_speed_squared(w, x)
    if abs(W) < 1.0e-14:
        return "principal_symbol_degenerate"
    if W > 0 and cs2 is not None and cs2 < 0:
        return "gradient_instability"
    if W > 0 and cs2 is not None and cs2 <= 1:
        return "causal"
    if W > 0 and cs2 is not None:
        return "superluminal"
    if W < 0 and cs2 is not None and cs2 > 1:
        return "ghost_acausal"
    if W < 0 and cs2 is not None and 0 <= cs2 <= 1:
        return "causal_but_ghost"
    return "other"


def phase4_flat_reproduction(output_dir: Path) -> dict[str, Any]:
    """V10-001 and V10-004: reproduce and track the historical flat turn."""

    a0 = 1.0
    rho0 = 1.0
    q0 = 0.04
    kappa = 8.0 * math.pi
    w = 1.0 / 3.0
    H0 = -math.sqrt(kappa * (rho0 - q0) / 3.0)

    def source(a: float) -> tuple[float, float, float, float]:
        rho = rho0 * a ** (-4)
        q = q0 * a ** (-6)
        p = w * rho
        return rho, q, p, rho - q

    def rhs(_t: float, state: np.ndarray) -> list[float]:
        a, velocity = state
        rho, q, p, rho_eff = source(a)
        p_eff = p - q
        return [velocity, -a * kappa * (rho_eff + 3.0 * p_eff) / 6.0]

    def bounce_event(_t: float, state: np.ndarray) -> float:
        return float(state[1])

    bounce_event.terminal = True  # type: ignore[attr-defined]
    bounce_event.direction = 1  # type: ignore[attr-defined]

    solution = solve_ivp(
        rhs,
        (0.0, 1.0),
        [a0, H0],
        method="DOP853",
        rtol=1.0e-12,
        atol=1.0e-14,
        events=bounce_event,
        dense_output=True,
    )
    if solution.t_events[0].size == 0:
        raise RuntimeError("no turning point reproduced")
    bounce_time = float(solution.t_events[0][0])
    bounce_state = solution.y_events[0][0]
    bounce_a = float(bounce_state[0])
    bounce_velocity = float(bounce_state[1])

    def x_at_time(t: float) -> float:
        a = float(solution.sol(t)[0])
        return _x(a, q0, rho0)

    crossing_targets = {
        "causal_bound_2_over_9": 2.0 / 9.0,
        "acceleration_threshold_1_over_2": 0.5,
        "W_zero_2_over_3": 2.0 / 3.0,
    }
    crossings: dict[str, Any] = {}
    for name, target in crossing_targets.items():
        crossing_time = brentq(
            lambda t: x_at_time(t) - target,
            0.0,
            bounce_time,
            xtol=1.0e-14,
            rtol=1.0e-14,
        )
        crossing_a = float(solution.sol(crossing_time)[0])
        crossings[name] = {
            "x": target,
            "a": crossing_a,
            "time": crossing_time,
            "analytic_a": math.sqrt((q0 / rho0) / target),
            "sound_speed_squared": _sound_speed_squared(w, target),
            "region": _region(w, target),
        }

    times = np.linspace(0.0, bounce_time, 401)
    rows: list[dict[str, Any]] = []
    max_constraint_residual = 0.0
    for t in times:
        a, velocity = (float(item) for item in solution.sol(t))
        rho, q, p, rho_eff = source(a)
        p_eff = p - q
        xx = q / rho
        cs2 = _sound_speed_squared(w, xx)
        residual = velocity**2 - kappa * rho_eff * a**2 / 3.0
        max_constraint_residual = max(max_constraint_residual, abs(residual))
        rows.append(
            {
                "t": f"{t:.16e}",
                "a": f"{a:.16e}",
                "a_dot": f"{velocity:.16e}",
                "rho": f"{rho:.16e}",
                "q": f"{q:.16e}",
                "x": f"{xx:.16e}",
                "sound_speed_squared": "" if cs2 is None else f"{cs2:.16e}",
                "W_over_rho": f"{1 + w - 2 * xx:.16e}",
                "rho_eff": f"{rho_eff:.16e}",
                "p_eff": f"{p_eff:.16e}",
                "region": _region(w, xx),
                "constraint_residual": f"{residual:.16e}",
            }
        )
    _write_csv(
        output_dir / "phase4_trajectory.csv",
        rows,
        [
            "t",
            "a",
            "a_dot",
            "rho",
            "q",
            "x",
            "sound_speed_squared",
            "W_over_rho",
            "rho_eff",
            "p_eff",
            "region",
            "constraint_residual",
        ],
    )

    summary = {
        "experiment_id": "V10-001/V10-004",
        "model": "flat homogeneous random-spin radiation ODE",
        "parameters": {"a0": a0, "rho0": rho0, "q0": q0, "kappa": kappa, "w": w, "H0": H0},
        "analytic_bounce_scale_factor": math.sqrt(q0 / rho0),
        "numerical_bounce_scale_factor": bounce_a,
        "numerical_bounce_time": bounce_time,
        "numerical_bounce_velocity": bounce_velocity,
        "historical_bounce_scale_factor": 0.2,
        "historical_bounce_time": 0.1850973096640289,
        "scale_factor_error": bounce_a - 0.2,
        "time_error": bounce_time - 0.1850973096640289,
        "maximum_constraint_residual": max_constraint_residual,
        "crossings_before_bounce": crossings,
        "interpretation": (
            "The historical flat turning point is reproduced, but it occurs at x=1, "
            "after the trajectory has crossed the causal bound x=2/9, the acceleration "
            "threshold x=1/2, and the singular locus W=0. Numerical integrability does "
            "not make the trajectory physically admissible."
        ),
    }
    _write_json(output_dir / "phase4_trajectory_summary.json", summary)
    return summary


def phase4_closed_turns(output_dir: Path) -> dict[str, Any]:
    """Reconstruct the closed-FLRW turning-point algebra of Phase 4."""

    kappa = 8.0 * math.pi
    rho0 = 1.0
    q0 = 0.04
    a_ref = 1.0
    w = 1.0 / 3.0
    A = (kappa / 3.0) * rho0 * a_ref**4
    B = (kappa / 3.0) * q0 * a_ref**6
    discriminant = math.sqrt(A * A - 4.0 * B)
    y_lower = (A - discriminant) / 2.0
    y_upper = (A + discriminant) / 2.0
    a_lower = math.sqrt(y_lower)
    a_upper = math.sqrt(y_upper)
    x_lower = y_upper / A
    x_upper = y_lower / A
    result = {
        "experiment_id": "V10-001-closed",
        "A": A,
        "B": B,
        "discriminant": discriminant,
        "y_lower": y_lower,
        "y_upper": y_upper,
        "a_lower_turn": a_lower,
        "a_upper_turn": a_upper,
        "x_at_lower_turn": x_lower,
        "x_at_upper_turn": x_upper,
        "sound_speed_squared_at_lower_turn": _sound_speed_squared(w, x_lower),
        "lower_turn_acceleration_positive": 2 * x_lower - 1 >= 0,
        "identity_x_lower_equals_y_upper_over_A": x_lower - y_upper / A,
        "identity_x_lower_minus_one_half": x_lower - 0.5,
        "interpretation": (
            "The lower closed turning point always has x>=1/2. For radiation the "
            "Phase 9 causal bound is x<=2/9, so the closed turn is never causal in "
            "the reduced matter block."
        ),
    }
    _write_json(output_dir / "closed_turn_analysis.json", result)
    return result


def parameter_thresholds(output_dir: Path) -> dict[str, Any]:
    """V10-003: compare the two thresholds over the w family."""

    rows = []
    for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 1.0):
        bound = w * (1 + w) / 2
        threshold = (1 + 3 * w) / 4
        rows.append(
            {
                "w": w,
                "causal_bound": bound,
                "acceleration_threshold": threshold,
                "gap": threshold - bound,
                "strict_overlap": threshold - bound < 0,
                "sound_speed_squared_at_threshold": None
                if w == 1
                else -(1 + 2 * w),
                "x_scaling_exponent": -3 * (1 - w),
            }
        )
    result = {
        "experiment_id": "V10-003",
        "rows": rows,
        "radiation": {"causal_bound": 2 / 9, "acceleration_threshold": 0.5, "gap": 5 / 18},
        "interpretation": (
            "The intervals are disjoint for 0<=w<1; at w=1 they meet only where "
            "W=0 and the acoustic speed is undefined."
        ),
    }
    _write_json(output_dir / "threshold_comparison.json", result)
    return result


def energy_conditions(output_dir: Path) -> dict[str, Any]:
    """V10-005: separate energy, hyperbolicity and stability diagnostics."""

    w = 1.0 / 3.0
    rows = []
    for x in (0.0, 2 / 9, 1 / 3, 0.5, 2 / 3, 1.0, 1.2):
        rho_eff = 1 - x
        p_eff = w - x
        W = rho_eff + p_eff
        cs2 = _sound_speed_squared(w, x)
        rows.append(
            {
                "x": x,
                "rho_eff_over_rho": rho_eff,
                "p_eff_over_rho": p_eff,
                "W_over_rho": W,
                "weak": rho_eff >= 0,
                "null": W >= 0,
                "strong": rho_eff + 3 * p_eff >= 0,
                "strong_value": rho_eff + 3 * p_eff,
                "dominant": rho_eff >= abs(p_eff),
                "sound_speed_squared": cs2,
                "region": _region(w, x),
            }
        )
    result = {
        "experiment_id": "V10-005",
        "w": w,
        "rows": rows,
        "interpretation": (
            "At x=2/9 every standard energy condition holds, but c_s^2=0 and beyond "
            "it becomes negative. Energy-condition satisfaction is not hyperbolicity."
        ),
    }
    _write_json(output_dir / "energy_condition_table.json", result)
    return result


def spin_reconciliation(output_dir: Path) -> dict[str, Any]:
    """V10-006: reconcile the two source branches without mixing them."""

    result = {
        "experiment_id": "V10-006",
        "weyssenhoff": {
            "alpha": "kappa*(hbar*c)^2/32",
            "rho_eff": "rho-q",
            "p_eff": "p-q",
            "q": "alpha*n_f^2",
            "source": "Popławski arXiv:1410.3881v2 Sec. 3 Eq. (9)",
        },
        "dirac": {
            "alpha": "9*kappa*(hbar*c)^2/16",
            "rho_eff": "rho-q_D",
            "p_eff": "p+q_D",
            "q_D": "alpha_D*n_f^2",
            "source": "Popławski arXiv:1111.4595v2 Eq. (10); Cubero-Popławski arXiv:1906.11824v1 Eqs. (4)-(7)",
        },
        "coefficient_ratio_for_same_number_density": 18,
        "pressure_signs_differ": True,
        "same_conservation_law": False,
        "copying_dirac_pressure_into_weyssenhoff_closure_residual": "6*H*q_D",
        "verdict": (
            "The coefficients are related by 18 only when the number-density "
            "normalizations are identified. The pressure signs and conservation "
            "laws differ, so the branches are not interchangeable."
        ),
    }
    _write_json(output_dir / "spin_branch_reconciliation.json", result)
    return result


def phase5_trapped_reproduction(output_dir: Path) -> dict[str, Any]:
    """V10-007: recompute Phase 5 trapped diagnostics from saved radial data."""

    cases = []
    for name in ("v5_exp_012.csv", "v5_exp_013.csv"):
        path = REPO_ROOT / "research" / "v5" / "artifacts" / name
        with path.open(newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        trapped = 0
        chi_negative = 0
        min_chi = math.inf
        max_chi_error = 0.0
        max_theta_error = 0.0
        for row in rows:
            radius = float(row["radius"])
            U = float(row["U"])
            V = float(row["velocity"])
            chi = U * U - V * V
            min_chi = min(min_chi, chi)
            max_chi_error = max(max_chi_error, abs(chi - float(row["chi"])))
            if chi < 0:
                chi_negative += 1
            if radius == 0:
                continue
            theta_out = 2 * (V + U) / radius
            theta_in = 2 * (V - U) / radius
            max_theta_error = max(
                max_theta_error,
                abs(theta_out - float(row["outgoing_expansion"])),
                abs(theta_in - float(row["ingoing_expansion"])),
            )
            if theta_out < 0 and theta_in < 0:
                trapped += 1
        cases.append(
            {
                "file": name,
                "row_count": len(rows),
                "trapped_point_count": trapped,
                "chi_negative_count": chi_negative,
                "minimum_chi": min_chi,
                "maximum_chi_recalculation_error": max_chi_error,
                "maximum_null_expansion_recalculation_error": max_theta_error,
            }
        )
    result = {
        "experiment_id": "V10-007",
        "cases": cases,
        "historical_counts": {"trapped_point_count": 22, "minimum_chi": -0.046199950192132994},
        "status": "CONFIRMED" if all(case["trapped_point_count"] == 22 for case in cases) else "DISCREPANCY",
        "interpretation": (
            "This confirms a local trapped region on a finite initial slice under the "
            "declared closure. It does not establish a black hole, a horizon, a collapse, "
            "or a bounce."
        ),
    }
    _write_json(output_dir / "phase5_trapped_reproduction.json", result)
    return result


def dirac_branch(output_dir: Path) -> dict[str, Any]:
    """V10-009: compare the separate Dirac branch."""

    rows = []
    for w in (0.0, 1.0 / 3.0, 0.5, 1.0, -0.5, -0.6):
        causal_lower = max(0.0, -w / 2)
        causal_upper = (1 - w) / 2
        acceleration_upper = -(1 + 3 * w) / 2
        window_exists = acceleration_upper > causal_lower
        rows.append(
            {
                "w": w,
                "causal_interval_x_D": [causal_lower, causal_upper],
                "acceleration_negative_requires_x_D_below": acceleration_upper,
                "positive_acceleration_window": [causal_lower, acceleration_upper]
                if window_exists
                else None,
                "regular_bounce_established": False,
                "exotic_window": window_exists and w < 0,
            }
        )
    result = {
        "experiment_id": "V10-009",
        "rows": rows,
        "interpretation": (
            "For w>=0 the Dirac spin correction makes the acceleration coefficient "
            "positive, so there is no positive-acceleration turn. Negative-w windows "
            "are exotic and lack a derived thermodynamic closure."
        ),
    }
    _write_json(output_dir / "dirac_branch_audit.json", result)
    return result


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    flat = phase4_flat_reproduction(output_dir)
    closed = phase4_closed_turns(output_dir)
    thresholds = parameter_thresholds(output_dir)
    energy = energy_conditions(output_dir)
    spin = spin_reconciliation(output_dir)
    trapped = phase5_trapped_reproduction(output_dir)
    dirac = dirac_branch(output_dir)
    summary = {
        "phase": 10,
        "flat_bounce_reproduced": abs(flat["numerical_bounce_scale_factor"] - 0.2) < 1.0e-6,
        "flat_bounce_scale_factor": flat["numerical_bounce_scale_factor"],
        "flat_bounce_time": flat["numerical_bounce_time"],
        "causal_crossing_scale_factor": flat["crossings_before_bounce"]["causal_bound_2_over_9"]["a"],
        "acceleration_crossing_scale_factor": flat["crossings_before_bounce"]["acceleration_threshold_1_over_2"]["a"],
        "W_zero_crossing_scale_factor": flat["crossings_before_bounce"]["W_zero_2_over_3"]["a"],
        "closed_lower_turn_x": closed["x_at_lower_turn"],
        "closed_lower_turn_x_minus_half": closed["identity_x_lower_minus_one_half"],
        "threshold_rows": len(thresholds["rows"]),
        "energy_rows": len(energy["rows"]),
        "spin_branches_interchangeable": False,
        "phase5_status": trapped["status"],
        "phase5_trapped_counts": [case["trapped_point_count"] for case in trapped["cases"]],
        "phase5_min_chi": [case["minimum_chi"] for case in trapped["cases"]],
        "dirac_rows": len(dirac["rows"]),
        "solver_implemented": False,
        "trajectory_scope": "audit of the historical homogeneous ODE only; no collapse solver",
    }
    _write_json(output_dir / "retrospective_summary.json", summary)
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    summary = run(args.output_dir.resolve())
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
