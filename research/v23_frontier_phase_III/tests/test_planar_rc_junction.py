"""Regression tests for Phase III planar RC junction example."""
from __future__ import annotations
import importlib.util
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts/planar_rc_junction.py"
spec = importlib.util.spec_from_file_location("rcj", MOD_PATH)
mod = importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_torsion_free_wall():
    r = mod.run()
    assert r["summary"]["status"] == "PASS"
    G = np.array(r["torsion_free_wall"]["G_delta_mixed"])
    assert r["torsion_free_wall"]["normal_components_vanish"] is True
    assert np.allclose(np.diag(G), [1.0, 0.5, 0.5, 0.0], atol=1e-12)
    assert abs(G[3, 3]) < 1e-12

def test_torsion_step_changes_surface_stress():
    r = mod.run()
    diff = np.array(r["torsion_step_wall"]["torsion_contribution_to_G_delta_mixed"])
    assert r["torsion_step_wall"]["torsion_changes_surface_stress"] is True
    assert abs(diff[1, 2] + 0.35) < 1e-12
    assert abs(diff[2, 1] - 0.35) < 1e-12
    assert r["torsion_step_wall"]["normal_components_vanish"] is True
    assert np.allclose(diff[3, :], 0.0) and np.allclose(diff[:, 3], 0.0)

def test_contortion_jump_structure():
    r = mod.run()
    assert len(r["torsion_step_wall"]["contortion_jump_nonzero"]) >= 2
    assert "delta^2" in r["torsion_step_wall"]["delta_square_obstruction"]
    assert len(r["formal_junction_conditions"]) == 4
    assert "not a full nonlinear" in r["summary"]["provenance"]
