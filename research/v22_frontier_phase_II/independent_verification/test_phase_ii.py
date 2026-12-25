"""Regression tests for Phase II independent verification."""
from __future__ import annotations
import importlib.util
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "independent_verification/verify_phase_ii.py"
spec = importlib.util.spec_from_file_location("phase2", MOD_PATH)
mod = importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)
_CACHE = {}
def result():
    if "r" not in _CACHE: _CACHE["r"] = mod.run()
    return _CACHE["r"]

def test_action_screening():
    a = mod.check_a_action_screening()
    assert a["A1_has_spin_time_derivative"] is False
    assert a["A1_weyssenhoff_not_totally_antisymmetric"] is True
    assert a["A2_generates_second_order_wave"] is True
    assert "NO complete fundamental" in a["A_verdict"]

def test_constraint_toy():
    b = mod.check_b_constraints()
    assert b["primary_constraint"] == "Eq(p_S, 0)"
    assert b["secondary_solution"] == ["J/k"]
    assert b["second_class_pair"] is True
    assert "OPEN/BLOCKED" in b["B_verdict"]

def test_nonideal_telegraph():
    c = mod.check_c_nonideal_transport()
    assert c["projector_idempotence_norm"] < 1e-12
    assert c["frenkel_projected_norm"] < 1e-12
    assert len(c["dispersion_roots"]) == 2
    assert len(c["numeric_roots_tau1_D0p6_k2"]) == 2
    assert all(v[1] < 0 for v in c["numeric_roots_tau1_D0p6_k2"])
    assert "D <= tau" in c["causal_condition_c_less_equal_1"]
    assert "OPEN/NOT_DERIVED" in c["C_verdict"]

def test_bounce_and_tensor():
    d = mod.check_d_inhomogeneous_bounce()
    assert d["scalar_cs2_bounce"] > 1.0
    assert d["negative_cs2_band"][0] < d["negative_cs2_band"][1]
    assert d["tensor_speed"] == 1.0
    assert "NOT a universal" in d["D_verdict"]

def test_junction_and_consistency():
    e = mod.check_e_junctions()
    assert e["delta_square_diverges"] is True
    assert e["K_antisym_formula_residual"] < 1e-10
    assert e["K_antisym_projected_norm"] > 1e-3
    r = result()
    assert r["summary"]["status"] == "PASS"
    assert all(r["checks"].values())
    assert len(r["consistency_register"]) == 8
    assert any(x["status"] == "CONTRADICTION_OPEN" for x in r["consistency_register"])
    assert r["summary"]["all_full_workstreams_complete"] is False
