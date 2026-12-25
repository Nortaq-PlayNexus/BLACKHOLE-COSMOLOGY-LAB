"""Regression tests for Phase IV self-consistent planar wall check."""
from __future__ import annotations
import importlib.util
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("scw", ROOT/"scripts/self_consistent_wall.py")
mod=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_self_consistent_cartan_wall():
    r=mod.run()
    assert r["summary"]["status"]=="PASS"
    assert len(r["beta_rows"])==5
    for row in r["beta_rows"]:
        assert row["torsion_jump_nonzero_components"] > 0
        assert row["max_abs_G_delta_difference_from_LC"] < 1e-10
        assert row["self_consistent_torsion_contribution_zero"] is True
        assert row["normal_components_zero"] is True

def test_phase3_arbitrary_torsion_qualified():
    r=mod.run()
    assert "not self-consistent" in r["summary"]["result"]
    assert "Phase III arbitrary torsion-step" in r["summary"]["result"]
    assert "Not a full nonlinear" in r["limitations"][2]
