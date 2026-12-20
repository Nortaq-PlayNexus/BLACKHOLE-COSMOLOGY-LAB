"""Tests for the restricted nonzero-spin characteristic example."""

from __future__ import annotations

import sys
from pathlib import Path


V14D_ROOT = Path(__file__).resolve().parents[1]
if str(V14D_ROOT) not in sys.path:
    sys.path.insert(0, str(V14D_ROOT))

from verification.nonzero_spin_characteristics import run_checks  # noqa: E402


def test_zero_background_spin_is_diagonalizable() -> None:
    result = run_checks()
    assert result["cases"]["0"]["diagonalizable"] is True


def test_nonzero_background_spin_has_jordan_block() -> None:
    result = run_checks()
    assert result["cases"]["1"]["diagonalizable"] is False
    assert result["cases"]["-1"]["diagonalizable"] is False
    assert result["cases"]["1"]["eigenvalues"] == {"0": 2}
