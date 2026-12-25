"""Regression tests for Frontier Programme Phase I checks."""
from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "frontier_programme_checks.py"
spec = importlib.util.spec_from_file_location("frontier", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

_CACHE = {}


def result():
    if "r" not in _CACHE:
        _CACHE["r"] = mod.run()
    return _CACHE["r"]


def test_f1_action_obstruction():
    f1 = mod.f1_action_obstruction()
    assert f1["weyssenhoff_current_is_totally_antisymmetric"] is False
    assert f1["weyssenhoff_total_antisym_projection_norm"] > 0.0
    assert f1["variation_contains_time_derivative"] is False
    assert "K120" in f1["no_derivative_spin_variation"] and "alpha" in f1["no_derivative_spin_variation"]


def test_f3_projector_and_relaxation():
    f3 = mod.f3_nonideal_transport()
    assert f3["frenkel_projector_idempotence_norm"] < 1e-12
    assert f3["projected_spin_frenkel_norm"] < 1e-12
    assert f3["ode_residual"] == "0"
    assert "exp(-t/tau)/a(t)" in f3["test_solution"]
    assert f3["entropy_production_positive_for_positive_coefficients"] is True


def test_f4_inhomogeneous_no_go():
    f4 = mod.f4_inhomogeneous_nogo()
    assert abs(f4["bounce_cs2"] - 7.0 / 3.0) < 1e-12
    assert f4["bounce_cs2"] > 1.0
    assert f4["instability_band"][0] < f4["instability_band"][1]
    assert f4["wkb_coefficient_G_over_K"] > 2.0
    assert "no stable smooth inhomogeneous bounce" in f4["nogo_lemma"]


def test_f5_delta_square_obstruction():
    f5 = mod.f5_junction_obstruction()
    assert len(f5["regularization_rows"]) == 4
    vals = [r["integral_delta_sq"] for r in f5["regularization_rows"]]
    assert vals[-1] > vals[0] * 50.0
    assert "delta(z)^2" in f5["distributional_obstruction"]
    assert len(f5["rudimentary_junction_conditions_for_finite_jumps"]) >= 4


def test_summary_pass_and_all_programmes_open():
    r = result()
    assert r["summary"]["status"] == "PASS"
    assert all(r["checks"].values())
    assert len(r["status_matrix"]) == 5
    assert all(v.startswith("OPEN") for v in r["status_matrix"].values())
    assert "none of the five full establishments is claimed complete" in r["summary"]["note"]
