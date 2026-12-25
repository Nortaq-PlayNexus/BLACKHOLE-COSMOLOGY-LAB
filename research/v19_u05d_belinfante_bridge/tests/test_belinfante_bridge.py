"""Regression tests for U-05d Belinfante-Rosenfeld bridge."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "verify_belinfante_bridge.py"
spec = importlib.util.spec_from_file_location("u05d", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

_CACHE = {}


def result():
    if "r" not in _CACHE:
        _CACHE["r"] = mod.run()
    return _CACHE["r"]


def test_symbolic_gamma_and_spin_current_structure():
    s = mod.symbolic_checks()
    assert s["clifford_algebra_holds"] is True
    assert s["sigma_antisymmetric"] is True
    assert s["spin_current_M_total_antisymmetric"] is True
    assert "1/4" in s["spin_current_definition"]


def test_plane_wave_bridge_identities_and_symmetry():
    waves, mass = mod.make_waves()
    x = np.array([0.13, -0.07, 0.21, 0.05])
    o = mod.compute_objects(x, waves, mass)
    assert np.linalg.norm(o["TB"]) > 1.0
    assert np.linalg.norm(o["divS"] + (o["Tcan"] - o["Tcan"].T)) < 1e-10
    assert np.linalg.norm(o["TB"] - o["TB"].T) < 1e-10
    assert np.linalg.norm(o["TB"] - o["TBstd"]) < 1e-10
    assert np.linalg.norm(o["divT"]) < 1e-10
    assert np.linalg.norm(o["S"] + np.transpose(o["S"], (1, 0, 2))) < 1e-12
    assert np.linalg.norm(o["S"] + np.transpose(o["S"], (0, 2, 1))) < 1e-12


def test_second_point_also_passes():
    r = result()
    assert len(r["plane_wave_check"]["point_checks"]) == 2
    for row in r["plane_wave_check"]["point_checks"]:
        assert row["identity_holds_1e-10"] is True
        assert row["symmetric_1e-10"] is True
        assert row["matches_standard_1e-10"] is True
        assert row["canonical_conserved_1e-10"] is True
        assert row["TB_norm"] > 1.0


def test_quartic_holst_term_is_symmetric_lower_order():
    q = result()["quartic_interaction_and_holst"]
    assert q["coefficient"] == "3*kappa*theta/16"
    assert q["coefficient_equals_3kappa_theta_over_16"] is True
    assert q["derivative_order"] == 0
    assert q["contribution_to_spin_current"] == 0
    assert "symmetry" not in q["contribution_to_canonical_stress"] or "symmetric" in q["contribution_to_canonical_stress"]


def test_summary_pass_and_limitations():
    r = result()
    assert r["summary"]["status"] == "PASS"
    assert all(r["checks"].values())
    assert r["summary"]["bridge_beta_independence"] is True
    assert "Curved-spacetime" in r["limitations"][1]
    assert "U-05 remains PARTIAL" in r["limitations"][3]
