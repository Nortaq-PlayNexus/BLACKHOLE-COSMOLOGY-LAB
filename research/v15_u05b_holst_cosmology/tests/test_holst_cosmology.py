"""Regression tests for U-05b Holst/Immirzi cosmology scaling."""
from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "holst_cosmology_scaling.py"
spec = importlib.util.spec_from_file_location("holst_cosmo", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)


def test_symbolic_spin_scaling():
    r = mod.spin_symbolic_checks()
    assert r["q_b_equals_rho_b"] is True
    assert r["all_scaling_expected"] is True
    assert r["a_b_over_minimal"] == "theta**(1/2)" or "sqrt(theta)" in r["a_b_over_minimal"]
    assert r["rho_b_over_minimal"] == "theta**(-2)"
    assert r["a_ddot_over_minimal"] == "theta**(-3/2)"


def test_symbolic_dirac_closure_and_scaling():
    r = mod.dirac_symbolic_checks()
    assert r["continuity_holds_identically"] is True
    assert r["v_sq_general_equals_closed_form"] is True
    assert r["v_sq_dirac_equals_eq24"] is True
    assert r["T_cr_over_T_st"] == "sqrt(6)/3" or r["T_cr_over_T_st"] == "sqrt(2/3)"
    assert r["p_eff_over_rho_eff_at_cr"] == "3"
    assert "1/sqrt(theta)" in r["T_cr_scaling_with_theta"] or r["T_cr_scaling_with_theta"] == "theta**(-1/2)"
    assert r["a_cr_scaling_with_theta"] == "sqrt(theta)" or "theta**(1/2)" in r["a_cr_scaling_with_theta"]


def test_baselines_match_v12_1_v12_2():
    for name, c, _ in mod.MODEL_SPECS:
        r = mod.spin_model_at_beta(c, 1e12)
        base = mod.BASELINE_V12_1[name]
        assert abs(r["a_b"] - base["a_b"]) / base["a_b"] < 1e-10
        assert abs(r["t_b"] - base["t_b"]) / base["t_b"] < 1e-10
        assert abs(r["a_ddot"] - base["a_ddot"]) / base["a_ddot"] < 1e-10
        assert abs(r["Ricci_scalar"] - base["R"]) / abs(base["R"]) < 1e-10
        assert abs(r["NEC_rho_eff_plus_p_eff"] - base["NEC"]) / abs(base["NEC"]) < 1e-10
    d = mod.dirac_numeric_at_theta(1.0)
    assert abs(d["T_cr"] - mod.DIRAC_V12_2["T_cr"]) < 1e-8
    assert abs(d["a_cr_over_A"] - mod.DIRAC_V12_2["a_cr_over_A"]) < 1e-8
    assert abs(d["v_over_A"] - mod.DIRAC_V12_2["v_over_A"]) < 1e-8


@pytest.mark.parametrize("name,c,desc", mod.MODEL_SPECS)
@pytest.mark.parametrize("beta", mod.BETA_GRID)
def test_spin_model_theta_scaling(name, c, desc, beta):
    base = mod.spin_model_at_beta(c, 1e12)
    r = mod.spin_model_at_beta(c, beta)
    th = r["theta"]
    assert abs(th - beta * beta / (beta * beta + 1.0)) < 1e-15
    assert abs(r["a_b"] - base["a_b"] * math.sqrt(th)) < 1e-13
    assert abs(r["rho_b"] - base["rho_b"] / th ** 2) / r["rho_b"] < 1e-11
    assert abs(r["q_b"] - r["rho_b"]) / r["rho_b"] < 1e-11
    assert abs(r["a_ddot"] - base["a_ddot"] / th ** 1.5) / abs(r["a_ddot"]) < 1e-11
    assert abs(r["Ricci_scalar"] - base["Ricci_scalar"] / th ** 2) / abs(r["Ricci_scalar"]) < 1e-11
    assert r["NEC_rho_eff_plus_p_eff"] < 0.0
    assert r["SEC_rho_eff_plus_3p_eff"] < 0.0
    assert r["WEC_holds"] is False and r["NEC_holds"] is False and r["SEC_holds"] is False and r["DEC_holds"] is False
    assert r["bounce_condition_4q_gt_rho_plus_3p"] is True


def test_t_bounce_closed_form():
    # M1 minimal-EC baseline from v12.1 quadrature
    t = mod.t_bounce_flat(0.2)
    assert abs(t - 0.18509730966224558) < 1e-14
    # theta -> 0 limit: a_b -> 0, bounce time -> flat-radiation big-bang time 0.5*sqrt(3/kappa)
    lim = 0.5 * math.sqrt(3.0 / mod.KAPPA)
    assert abs(mod.t_bounce_flat(1e-3) - lim) < 1e-5
    assert lim < mod.t_bounce_flat(0.2)


@pytest.mark.parametrize("beta", mod.BETA_GRID)
def test_dirac_branch_theta_scaling(beta):
    base = mod.dirac_numeric_at_theta(1.0)
    r = mod.dirac_numeric_at_theta(mod.theta_of_beta(beta))
    th = r["theta"]
    assert abs(r["T_cr"] - base["T_cr"] / math.sqrt(th)) / r["T_cr"] < 1e-11
    assert abs(r["a_cr_over_A"] - base["a_cr_over_A"] * math.sqrt(th)) / r["a_cr_over_A"] < 1e-11
    assert abs(r["v_over_A"] - base["v_over_A"] / math.sqrt(th)) / r["v_over_A"] < 1e-11
    assert abs(r["rho_eff_at_cr"] - base["rho_eff_at_cr"] / th ** 2) / r["rho_eff_at_cr"] < 1e-11
    assert abs(r["T_cr_a_cr_over_A"] - math.sqrt(math.e)) < 1e-12
    assert abs(r["p_over_rho_at_cr"] - 3.0) < 1e-12
    assert r["WEC_holds"] is True and r["NEC_holds"] is True and r["SEC_holds"] is True and r["DEC_holds"] is False
    assert r["cusp_remains"] is True


def test_full_verification_summary_pass():
    r = mod.run()
    assert r["summary"]["status"] == "PASS"
    assert all(r["scaling_checks"].values())
    assert r["spin_fluid_theta_zero_limit"]["a_b_limit"] == 0.0
    assert "infinity" in r["dirac_theta_zero_limit"]["T_cr_limit"]
