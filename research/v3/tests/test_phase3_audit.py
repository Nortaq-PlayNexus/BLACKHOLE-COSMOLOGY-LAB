from __future__ import annotations

import math

import pytest

from research.v3.independent_bounce_sensitivity import (
    BASE_Q0,
    integrate_case,
    run_sensitivity,
)
from research.v3.independent_symbolic_ec_audit import run_symbolic_audit


def test_symbolic_cartan_reduction_and_dimensions_pass() -> None:
    result = run_symbolic_audit()

    assert result["cartan_to_spin_fluid"]["q_minus_alpha_n_squared"]["zero"]
    assert result["convention_comparison"]["spin_fluid"][
        "continuity_under_conserved_n"
    ]["zero"]
    assert not result["convention_comparison"]["dirac_spinor"][
        "continuity_under_conserved_n"
    ]["zero"]
    assert result["bounce_algebra"]["positive_acceleration_identity"]["zero"]
    assert result["all_dimension_checks_pass"]


def test_independent_default_reproduces_bounce() -> None:
    result = integrate_case(q0=BASE_Q0, pressure_sign=-1)

    assert result["success"]
    assert result["bounce_event_count"] == 1
    assert result["bounce_scale_factor"] == pytest.approx(0.2, abs=2.0e-9)
    assert result["bounce_time"] == pytest.approx(
        0.18509730966402893, abs=2.0e-8
    )
    assert result["bounce_acceleration"] > 0.0
    assert result["max_exact_continuity_residual"] < 1.0e-9


def test_dirac_pressure_sign_has_no_conserved_number_bounce() -> None:
    result = integrate_case(q0=BASE_Q0, pressure_sign=+1)

    assert result["success"]
    assert result["bounce_event_count"] == 0
    assert result["floor_event_count"] == 1
    assert result["max_exact_continuity_residual"] > 1.0


def test_reported_sensitivity_matrix_is_deterministic_and_separate() -> None:
    result = run_sensitivity()
    assert result["coefficients"]["alpha_ratio"] == pytest.approx(18.0)
    assert result["interpretation"]["alternative_is_not_a_valid_swap"]
    assert result["interpretation"]["initial_velocity_is_not_repaired"]
    assert math.isfinite(result["baseline"]["bounce_time"])
    assert len(result["solver_crosscheck"]) == 4
