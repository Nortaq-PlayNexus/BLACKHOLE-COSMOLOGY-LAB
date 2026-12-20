"""Tests for the Phase 15 spin-averaging closure theorem."""

from __future__ import annotations

import sys
from pathlib import Path


V15_ROOT = Path(__file__).resolve().parents[1]
if str(V15_ROOT) not in sys.path:
    sys.path.insert(0, str(V15_ROOT))

from verification.spin_averaging_closure import run_checks  # noqa: E402


def test_symbolic_checks_pass() -> None:
    result = run_checks()
    assert result["all_checks_pass"] is True


def test_effective_continuity_selects_s_equals_two() -> None:
    result = run_checks()
    assert result["effective_continuity_residual"] is True
    assert result["closure_unique_s_equals_2"] is True


def test_s2_gap_has_no_overlap() -> None:
    result = run_checks()
    assert result["gap_s2_identity"] is True
    assert result["s2_no_overlap_0_to_1"] is True


def test_w_equals_one_is_degenerate() -> None:
    result = run_checks()
    assert result["w1_thresholds_meet"] is True
    assert result["w1_W_at_x1"] is True


def test_normalization_scaling_is_algebraic_only() -> None:
    result = run_checks()
    assert result["rescaled_gap"] is True
