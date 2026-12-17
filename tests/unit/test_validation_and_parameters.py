from __future__ import annotations

import numpy as np
import pytest

from core.experiments.parameters import cartesian_sweep, default_parameter_specs
from core.models.config import CosmologyParameters, SolverConfig
from core.solvers.integrator import integrate_ivp
from core.solvers.events import scale_floor_event


def test_parameter_catalogue_has_source_and_range() -> None:
    specs = default_parameter_specs()
    assert specs
    assert all(item.source and item.permitted_min <= item.default <= item.permitted_max for item in specs)


def test_cartesian_sweep_is_deterministic_and_sorted() -> None:
    values = cartesian_sweep({"rho_r0": [0.1, 0.2], "rho_m0": [0.3, 0.4]})
    assert values == [
        {"rho_m0": 0.3, "rho_r0": 0.1},
        {"rho_m0": 0.3, "rho_r0": 0.2},
        {"rho_m0": 0.4, "rho_r0": 0.1},
        {"rho_m0": 0.4, "rho_r0": 0.2},
    ]


def test_invalid_initial_conditions_are_rejected() -> None:
    with pytest.raises(ValueError):
        CosmologyParameters(a0=0.0).validate()
    with pytest.raises(ValueError):
        SolverConfig(method="not-a-solver").validate()


def test_solver_failure_is_not_reported_as_a_physical_singularity() -> None:
    def bad_rhs(_time, _state):
        return np.array([np.nan])

    outcome = integrate_ivp(
        bad_rhs,
        t_span=(0.0, 1.0),
        y0=[1.0],
        t_eval=np.linspace(0.0, 1.0, 5),
        solver=SolverConfig(),
        events=[scale_floor_event(0, 0.1)],
    )
    assert not outcome.success
    assert outcome.exception is not None
    assert "Non-finite derivative" in outcome.exception
