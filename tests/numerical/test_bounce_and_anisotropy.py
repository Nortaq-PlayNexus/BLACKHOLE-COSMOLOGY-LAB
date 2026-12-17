from __future__ import annotations

import numpy as np

from core.experiments.defaults import default_experiment_config, model_from_config
from core.experiments.runner import run_experiment
from core.models.anisotropic import KantowskiSachsModel
from core.models.config import SolverConfig


def test_ec_bounce_event_requires_positive_acceleration() -> None:
    config = default_experiment_config("ec_bounce")
    run = run_experiment(config, run_convergence=False)
    assert run.result.solver_success
    assert run.result.event_times["hubble_zero_crossing"]
    assert "bounce" in run.validation.checks
    assert run.validation.checks["bounce"]["candidate"]
    assert any(
        candidate.get("acceleration", 0.0) > 0.0
        for candidate in run.validation.checks["bounce"]["candidates"]
    )


def test_anisotropic_diagnostics_include_directional_rates_and_shear() -> None:
    config = default_experiment_config("anisotropy")
    model = model_from_config(config)
    result = model.solve(
        t_start=config.t_start,
        t_end=config.t_end,
        output_points=config.output_points,
        solver=config.solver,
    )
    assert result.solver_success
    for key in ("H_X", "H_Y", "H_mean", "shear_scalar", "constraint_residual"):
        assert key in result.data
    assert np.all(result.data["shear_scalar"] >= 0.0)
