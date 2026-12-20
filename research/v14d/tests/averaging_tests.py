"""Tests for the Phase 14D explicit averaging commutator."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


V14D_ROOT = Path(__file__).resolve().parents[1]
if str(V14D_ROOT) not in sys.path:
    sys.path.insert(0, str(V14D_ROOT))

from verification.averaging_numerical_checks import run_checks  # noqa: E402


def test_averaging_checks_pass() -> None:
    result = run_checks()
    assert result["all_checks_pass"] is True


def test_fixed_domain_uniform_weight_commutes() -> None:
    result = run_checks()
    assert result["fixed_domain_uniform"]["commutator"] == 0


def test_moving_domain_does_not_commute() -> None:
    result = run_checks()
    assert result["moving_domain_uniform"]["commutator"] != 0


def test_nonuniform_weight_does_not_commute() -> None:
    result = run_checks()
    assert result["fixed_domain_nonuniform_weight"]["commutator"] != 0


def test_nonlinear_first_order_requires_zero_covariance() -> None:
    result = run_checks()
    correlated = result["nonlinear_comparison"]["correlated"]
    assert correlated["mean_perturbation"] == 0
    assert correlated["first_order_difference"] != 0
    anticorrelated = result["nonlinear_comparison"]["anticorrelated"]
    assert anticorrelated["mean_perturbation"] == 0
    assert anticorrelated["first_order_difference"] != 0
    constant = result["nonlinear_comparison"]["constant_shift"]
    assert constant["first_order_difference"] == 0
    assert constant["difference"] != 0
