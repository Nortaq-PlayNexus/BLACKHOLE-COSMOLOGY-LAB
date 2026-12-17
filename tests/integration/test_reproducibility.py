from __future__ import annotations

import numpy as np

from core.experiments.defaults import default_experiment_config
from core.experiments.runner import run_experiment


def test_same_configuration_reproduces_same_arrays() -> None:
    config = default_experiment_config("ec_bounce")
    first = run_experiment(config, run_convergence=False)
    second = run_experiment(config, run_convergence=False)
    assert first.result.solver_success and second.result.solver_success
    assert np.array_equal(first.result.time, second.result.time)
    assert first.result.data.keys() == second.result.data.keys()
    for name in first.result.data:
        assert np.array_equal(first.result.data[name], second.result.data[name])
