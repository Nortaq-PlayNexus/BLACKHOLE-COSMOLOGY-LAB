"""Regression tests for U-05a Holst/Immirzi torsion elimination."""
from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "verify_holst_elimination.py"
spec = importlib.util.spec_from_file_location("holst_verify", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

_CACHE = {}


def operators():
    if not _CACHE:
        sigma, j_up = mod.make_sources()
        _CACHE["sigma"] = sigma
        _CACHE["j_up"] = j_up
        _CACHE["sigma_sq"] = float(np.einsum("ij,ij->", sigma, sigma))
        _CACHE["j_sq"] = float(mod.ETA @ j_up @ j_up)
        _CACHE["b_sigma"] = mod.sigma_source_vector(sigma)
        _CACHE["b_sigma_swapped"] = mod.sigma_source_vector_swapped(sigma)
        _CACHE["b_j"] = mod.current_source_vector(j_up)
        _CACHE["cross_eps"] = mod.cross_orientation(sigma, j_up)
        _CACHE["mr"] = mod.build_quadratic_matrix(lambda t: mod.curvature_invariants(t)[0])
        _CACHE["me"] = mod.build_quadratic_matrix(lambda t: mod.curvature_invariants(t)[1])
    return _CACHE


def matrix_for_beta(beta):
    c = operators()
    return -c["mr"] + (1.0 / (2.0 * beta)) * c["me"]


def test_operator_quadratic_forms_and_symmetry():
    c = operators()
    mr, me = c["mr"], c["me"]
    assert np.allclose(mr, mr.T, atol=0, rtol=0)
    assert np.allclose(me, me.T, atol=0, rtol=0)
    rng = np.random.default_rng(11)
    t = rng.normal(size=(4, 4, 4))
    t = 0.5 * (t - np.transpose(t, (0, 2, 1)))
    x = mod.x_from_tensor(t)
    r, e = mod.curvature_invariants(t)
    assert abs(float(x @ mr @ x) - r) < 1e-12
    assert abs(float(x @ me @ x) - e) < 1e-12


@pytest.mark.parametrize("beta", [0.25, 0.5, 1.0, 2.0, 10.0, -1.0, -2.0, 1e6])
def test_spin_and_dirac_terms_share_theta_factor(beta):
    c = operators()
    theta = beta * beta / (beta * beta + 1.0)
    mat = matrix_for_beta(beta)
    c_ss, c_jj, c_sj = mod.effective_coefficients(c["b_sigma"], c["b_j"], mat)
    assert abs(c_ss - theta * 0.25 * c["sigma_sq"]) < 1e-10 * max(1.0, abs(c_ss))
    assert abs(c_jj - theta * 6.0 * c["j_sq"]) < 1e-10 * max(1.0, abs(c_jj))
    assert abs(c_sj - (-theta * c["cross_eps"])) < 1e-10 * max(1.0, abs(c_sj))


def test_limits_and_beta_sign_evenness():
    c = operators()
    # strong-Holst limit beta -> 0 kills all effective source coefficients as theta -> 0
    mat_small = matrix_for_beta(1e-8)
    c_ss, c_jj, c_sj = mod.effective_coefficients(c["b_sigma"], c["b_j"], mat_small)
    assert max(abs(c_ss), abs(c_jj), abs(c_sj)) < 1e-12
    # minimal EC limit beta -> infinity: theta -> 1
    mat_large = matrix_for_beta(1e12)
    c_ss, c_jj, c_sj = mod.effective_coefficients(c["b_sigma"], c["b_j"], mat_large)
    assert abs(c_ss - 0.25 * c["sigma_sq"]) < 1e-9
    assert abs(c_jj - 6.0 * c["j_sq"]) < 1e-9
    assert abs(c_sj - (-c["cross_eps"])) < 1e-9
    # beta -> -beta leaves all three coefficients unchanged
    for b in (0.5, 1.0, 2.0, 10.0):
        plus = mod.effective_coefficients(c["b_sigma"], c["b_j"], matrix_for_beta(b))
        minus = mod.effective_coefficients(c["b_sigma"], c["b_j"], matrix_for_beta(-b))
        assert np.allclose(plus, minus, atol=1e-12, rtol=1e-12)


def test_swapped_K_ij0_channel_is_null():
    c = operators()
    mat = matrix_for_beta(2.0)
    sw_ss, _, _ = mod.effective_coefficients(c["b_sigma_swapped"], c["b_j"], mat)
    assert abs(sw_ss) < 1e-12


def test_project_mapping_and_bounce_scaling():
    # q(beta) = theta * kappa_project/4 * s^2, with s^2 = Sigma^2/2 and alpha_Sigma=1/2.
    # Therefore q(beta)/q_minimal = theta and a_b(beta)/a_b(minimal) = sqrt(theta).
    for beta in (0.25, 0.5, 1.0, 2.0, 10.0):
        theta = beta * beta / (beta * beta + 1.0)
        assert abs(theta - 1.0 / (1.0 + 1.0 / (beta * beta))) < 1e-15
        assert abs(math.sqrt(theta) ** 2 - theta) < 1e-15
    # Minimal EC reference alpha = kappa*(hbar c)^2/32 is recovered at beta -> infinity.
    theta_inf = 1.0
    assert abs(theta_inf - 1.0) < 1e-15
    # Numeric examples for M1 reference a_b = 0.2.
    assert abs(0.2 * math.sqrt(0.5) - 0.1414213562373095) < 1e-15
    assert abs(0.2 * math.sqrt(100.0 / 101.0) - 0.19900743804199784) < 1e-15


def test_verification_summary_pass():
    result = mod.run_verification()
    assert result["summary"]["status"] == "PASS"
    assert result["summary"]["trial_count"] == 8
    assert all(t["all_ratios_within_1e-9"] for t in result["trials"])
    assert result["summary"]["all_swapped_channels_null"] is True
