"""Regression tests for U-07a principal-symbol analysis."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "principal_symbol_u07a.py"
spec = importlib.util.spec_from_file_location("u07a", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

_CACHE = {}


def result():
    if "r" not in _CACHE:
        _CACHE["r"] = mod.run()
    return _CACHE["r"]


def test_dirac_clifford_and_determinant():
    d = mod.dirac_principal_symbol()
    assert d["clifford_algebra_holds"] is True
    assert d["P_squared_equals_omega2_minus_k2_I"] is True
    assert d["dirac_determinant_equals_omega2_minus_k2_squared"] is True
    assert d["dirac_to_speed"] == 1.0


def test_metric_symbol_and_gauge_constraints():
    m = mod.metric_principal_symbol()
    assert m["principal_matrix"] == "(omega^2-k^2) I_10"
    assert "k_squared - omega**2" in m["determinant"]
    assert m["gauge_speed"] == 1.0


def test_massless_dirac_plane_wave_and_stress():
    p = mod.massless_dirac_plane_wave_check()
    assert abs(p["null_momentum_squared"]) < 1e-12
    assert p["nullspace_dimension"] == 2
    assert p["stress_conserved_on_massless_plane_wave"] is True
    assert p["stress_divergence_norm"] < 1e-12
    assert p["axial_current_norm"] > 0.0


def test_torsion_operator_is_algebraic_and_invertible():
    for beta in [1.0, 2.0, -1.0]:
        a = mod.torsion_operator(beta)
        assert a.shape == (24, 24)
        assert np.linalg.matrix_rank(a) == 24
        assert abs(np.linalg.det(a)) > 1e-9
    r = result()["torsion_algebraic_operator"]
    assert r["wavevector_dependence"] is False
    assert r["time_derivative_present"] is False
    assert all(x["invertible"] for x in r["beta_checks"])


def test_holst_quartic_is_lower_order_and_theta_only():
    r = result()
    h = r["holst_parameter_checks"]
    assert h["dirac_quartic_equals_3_kappa_theta_over_16"] is True
    assert h["derivative_order_of_quartic_term"] == 0
    assert h["principal_symbol_contains_theta"] is False


def test_reduced_acoustic_block_factorizes_with_holst():
    a = mod.acoustic_block_holst()
    assert a["matches_factorized_form"] is True
    assert a["q_holst"] == "alpha*n**2*theta"
    assert "alpha*n**2*theta" in a["nonzero_speed_squared"]


def test_summary_pass_and_scope_limitations():
    r = result()
    assert r["summary"]["status"] == "PASS"
    assert all(r["checks"].values())
    assert r["summary"]["torsion_propagating_modes"] == 0
    assert "Linearized" in r["limitations"][0]
    assert "NOT DERIVED" in r["constraint_propagation"]["full_nonlinear_constraint_algebra"]
