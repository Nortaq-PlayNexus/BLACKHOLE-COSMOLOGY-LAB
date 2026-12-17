from __future__ import annotations

from core.experiments.defaults import default_experiment_config
from core.experiments.runner import run_experiment
from core.models.config import CosmologyParameters, SolverConfig
from core.models.flrw import FLRWModel
from core.physics.constants import KAPPA
from core.validation.validator import convergence_test, validate_simulation


def test_convergence_framework_compares_refined_runs() -> None:
    parameters = CosmologyParameters(
        a0=1.0,
        initial_velocity=1.0,
        rho_m0=3.0 / KAPPA,
        min_scale_factor=1e-8,
    )
    baseline_solver = SolverConfig(method="DOP853", rtol=1e-8, atol=1e-10)
    comparison = convergence_test(
        lambda solver: FLRWModel(parameters),
        baseline_solver=baseline_solver,
        t_start=0.0,
        t_end=0.5,
        output_points=101,
    )
    assert comparison["passed"]


def test_collapse_workflow_keeps_reduced_scope_label() -> None:
    run = run_experiment(default_experiment_config("gr_collapse"), run_convergence=False)
    assert run.result.metadata["research_prototype"]
    assert "not full Tolman" in run.result.metadata["scope"]
