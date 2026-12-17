from __future__ import annotations

from core.experiments.defaults import default_experiment_config
from core.experiments.sweeps import run_parameter_sweep, sensitivity_summary


def test_parameter_sweep_attempts_all_combinations_and_reports_statuses() -> None:
    config = default_experiment_config("ec_bounce")
    config.t_end = 0.4
    config.output_points = 80
    records = run_parameter_sweep(
        config,
        {"rho_r0": [0.8, 1.0], "spin_number_density0": [0.15, 0.2]},
        batch_size=2,
        run_convergence=False,
        random_seed=7,
    )
    assert len(records) == 4
    summary = sensitivity_summary(records)
    assert summary["attempted"] == 4
    assert sum(summary["validation_status_counts"].values()) == 4
