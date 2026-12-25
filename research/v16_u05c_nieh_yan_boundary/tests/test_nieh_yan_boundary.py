"""Regression tests for U-05c Nieh-Yan boundary decomposition."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "verify_nieh_yan_boundary.py"
spec = importlib.util.spec_from_file_location("nieh_yan", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


def test_identity_on_polynomial_torsion_points():
    xs, comps, derivs = mod.make_polynomial_torsion()
    for point in [(0.23, -0.41, 0.17, 0.09), (-0.31, 0.27, -0.13, 0.37), (0.07, 0.19, -0.29, -0.11)]:
        r = mod.verify_point(xs, comps, derivs, point)
        assert abs(r["identity_residual"]) < 1e-11
        assert abs(r["constant_torsion_residual"]) < 1e-11
        assert r["identity_holds_1e-10"] is True
        assert r["constant_reduction_holds_1e-10"] is True


def test_beta_decomposition_holds():
    xs, comps, derivs = mod.make_polynomial_torsion()
    point = (0.23, -0.41, 0.17, 0.09)
    vals, dvals = mod.evaluate_field(xs, comps, derivs, point)
    t_up, t_low, dt_up, dt_low = mod.tensors_from_components(vals, dvals)
    _, eps_r, _, _ = mod.curvature_invariants_varying(t_up, t_low, dt_up, dt_low)
    qt, _, div_s = mod.quadratic_piece_and_divergence(t_up, t_low, dt_low)
    assert abs(eps_r - (qt - div_s)) < 1e-11
    for beta in [0.25, 1.0, 2.0, -1.0, 10.0]:
        lhs = eps_r / (2.0 * beta)
        rhs = qt / (2.0 * beta) - div_s / (2.0 * beta)
        assert abs(lhs - rhs) < 1e-11


def test_divergence_is_nonzero_for_coordinate_dependent_field():
    xs, comps, derivs = mod.make_polynomial_torsion()
    vals, dvals = mod.evaluate_field(xs, comps, derivs, (0.23, -0.41, 0.17, 0.09))
    t_up, t_low, dt_up, dt_low = mod.tensors_from_components(vals, dvals)
    qt, s_up, div_s = mod.quadratic_piece_and_divergence(t_up, t_low, dt_low)
    assert abs(div_s) > 1.0
    assert np.linalg.norm(s_up) > 1.0
    assert abs(qt) > 1.0


def test_constant_field_has_zero_divergence():
    xs, comps, derivs = mod.make_polynomial_torsion(seed=99)
    # evaluate a constant torsion directly by zeroing derivative array
    vals, _ = mod.evaluate_field(xs, comps, derivs, (0.1, 0.2, 0.3, 0.4))
    t_up, t_low, _, _ = mod.tensors_from_components(vals, None)
    zeros = np.zeros((4, 4, 4, 4))
    _, eps_const, _, _ = mod.curvature_invariants_varying(t_up, t_low, zeros, zeros)
    qt, _, div_s = mod.quadratic_piece_and_divergence(t_up, t_low, zeros)
    assert abs(div_s) == 0.0
    assert abs(eps_const - qt) < 1e-12


def test_summary_pass():
    r = mod.run()
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["all_identity_checks"] is True
    assert r["summary"]["all_beta_checks"] is True
    assert "budget" not in r["summary"]
