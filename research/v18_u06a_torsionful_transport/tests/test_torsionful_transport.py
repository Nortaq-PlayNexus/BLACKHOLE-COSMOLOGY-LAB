"""Regression tests for U-06a torsionful Weyssenhoff transport."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "verify_torsionful_transport.py"
spec = importlib.util.spec_from_file_location("u06a", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

_CACHE = {}


def result():
    if "r" not in _CACHE:
        _CACHE["r"] = mod.run()
    return _CACHE["r"]


def test_general_rc_lc_expansion_and_negative_control():
    r = mod.general_expansion_identity()
    assert abs(r["u_squared"] - 1.0) < 1e-12
    assert r["frenkel_norm"] < 1e-12
    assert r["expansion_identity_max_residual"] < 1e-12
    assert r["external_contortion_gives_nonzero_delta"] is True
    assert r["external_contortion_delta_norm"] > 1.0


def test_weyssenhoff_contortion_delta_vanishes_rest_frame():
    rng = np.random.default_rng(7)
    u = np.array([1.0, 0.0, 0.0, 0.0])
    _, s_low = mod.random_rest_spin(rng)
    s_up = mod.ETA @ s_low @ mod.ETA
    for beta in [0.25, 0.5, 1.0, 2.0, -1.0, 10.0]:
        t = mod.weyssenhoff_torsion(s_up, beta)
        k, _ = mod.contortion(t)
        delta = mod.contortion_delta(k, u, s_low)
        assert np.max(np.abs(delta)) < 1e-12


def test_weyssenhoff_contortion_delta_vanishes_boosted():
    r = result()["weyssenhoff_cancellation"]["boost_check"]
    assert abs(r["u_boost_squared"] - 1.0) < 1e-12
    assert r["frenkel_norm_after_boost"] < 1e-12
    assert r["vanishes_1e-10"] is True
    assert r["max_abs_delta_after_boost"] < 1e-12


def test_flrw_limit_recovers_phase58_scaling():
    r = mod.flrw_transport_limit()
    assert r["transport_equation"] == "dot S_ij + H S_ij = 0"
    assert r["check_S11_equals_C_over_a_residual"] == "0"
    assert "C1/a(t)" in r["dsolve_general"]
    assert r["scaling"]["S_ij"] == "a^-1"
    assert r["scaling"]["S_squared"] == "a^-6"


def test_summary_pass_and_scope():
    r = result()
    assert r["summary"]["status"] == "PASS"
    assert all(r["checks"].values())
    assert r["weyssenhoff_cancellation"]["all_rest_frame_deltas_vanish"] is True
    assert r["weyssenhoff_cancellation"]["max_abs_delta_over_rest_frame_trials"] < 1e-12
    assert "U-06 remains PARTIAL" in r["limitations"][-1]
