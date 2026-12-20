"""Tests for the Phase 14D independent reduced causal-bounce check."""

from __future__ import annotations

import sys
from pathlib import Path

import sympy as sp


V14D_ROOT = Path(__file__).resolve().parents[1]
if str(V14D_ROOT) not in sys.path:
    sys.path.insert(0, str(V14D_ROOT))

from verification.bounce_causal_boundary_checks import run_checks  # noqa: E402


def test_boundary_checks_pass() -> None:
    result = run_checks()
    assert result["all_checks_pass"] is True


def test_gap_positive_for_physical_w() -> None:
    w = sp.symbols("w", positive=True)
    gap = (1 - w) * (1 + 2 * w) / 4
    for value in (sp.Rational(1, 10), sp.Rational(1, 3), sp.Rational(2, 3)):
        assert gap.subs(w, value) > 0


def test_w_equals_one_is_degenerate() -> None:
    w = sp.symbols("w", positive=True)
    x = sp.symbols("x", positive=True)
    gap = (1 - w) * (1 + 2 * w) / 4
    W = (1 + w) - 2 * x
    assert gap.subs(w, 1) == 0
    assert W.subs({w: 1, x: 1}) == 0


def test_positive_rescaling_preserves_sign() -> None:
    w, R = sp.symbols("w R", positive=True)
    gap = (1 - w) * (1 + 2 * w) / 4
    assert sp.simplify((gap / R).subs({w: sp.Rational(1, 3), R: 3})) > 0
