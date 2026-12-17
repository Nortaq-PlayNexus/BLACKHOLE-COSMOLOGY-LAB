from __future__ import annotations

import numpy as np
import pytest

from core.models.config import CosmologyParameters, ModelID, SolverConfig
from core.models.flrw import FLRWModel
from core.physics.constants import KAPPA


def _solve(parameters: CosmologyParameters):
    return FLRWModel(parameters).solve(
        t_start=0.0,
        t_end=1.0,
        output_points=401,
        solver=SolverConfig(method="DOP853", rtol=1e-11, atol=1e-13),
    )


def test_flat_matter_solution_matches_a_power_two_thirds() -> None:
    result = _solve(
        CosmologyParameters(
            a0=1.0,
            initial_velocity=1.0,
            rho_m0=3.0 / KAPPA,
            min_scale_factor=1e-10,
        )
    )
    expected = (1.0 + 1.5 * result.time) ** (2.0 / 3.0)
    assert result.solver_success
    assert np.max(np.abs(result.data["a"] - expected)) < 1e-8


def test_flat_radiation_solution_matches_a_power_one_half() -> None:
    result = _solve(
        CosmologyParameters(
            a0=1.0,
            initial_velocity=1.0,
            rho_m0=0.0,
            rho_r0=3.0 / KAPPA,
            min_scale_factor=1e-10,
        )
    )
    expected = (1.0 + 2.0 * result.time) ** 0.5
    assert result.solver_success
    assert np.max(np.abs(result.data["a"] - expected)) < 1e-8


def test_de_sitter_solution_matches_exponential() -> None:
    result = _solve(
        CosmologyParameters(
            a0=1.0,
            initial_velocity=1.0,
            rho_m0=0.0,
            cosmological_constant=3.0,
            min_scale_factor=1e-10,
        )
    )
    expected = np.exp(result.time)
    assert result.solver_success
    assert np.max(np.abs(result.data["a"] - expected)) < 1e-8


def test_gr_result_contains_constraint_and_continuity_diagnostics() -> None:
    result = _solve(
        CosmologyParameters(
            a0=1.0,
            initial_velocity=1.0,
            rho_m0=3.0 / KAPPA,
            min_scale_factor=1e-10,
        )
    )
    assert np.max(np.abs(result.data["constraint_residual"])) < 1e-8
    assert np.max(np.abs(result.data["continuity_residual"])) < 1e-2
