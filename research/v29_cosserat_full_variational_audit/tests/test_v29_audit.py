"""Regression tests for the v29 Cosserat variational audit.

Tests exercise the reproducible audit scripts and require that recorded negative
results/counterexamples remain genuinely failing rather than being hidden.
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_script(name):
    p = ROOT / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"v29_{name}", p)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


def run_and_load(script, evidence):
    """Run a validation script CLI-equivalent function and load its JSON output."""
    mod = load_script(script)
    try:
        mod.run()
    except SystemExit as e:
        assert e.code in (0, None), f"{script} failed with exit code {e.code}"
    p = ROOT / "validation" / evidence
    assert p.exists(), f"missing evidence {evidence}"
    return json.loads(p.read_text(encoding="utf-8"))


def test_c15_material_connection_variation():
    r = run_and_load("verify_material_connection", "MATERIAL_CONNECTION_CHECK.json")
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["max_general_direct_vs_expanded"] < 1e-12
    assert r["summary"]["max_pure_rotation_direct_vs_corrected"] < 1e-12
    assert r["summary"]["provisional_v28_failed_trials"] == r["summary"]["trials"]
    # Preserve explicit failure of the provisional sign pattern:
    assert "D_u eta" in r["formula"]["provisional_v28"]
    assert "[Omega,eta]" in r["formula"]["provisional_v28"]


def test_c16_torsion_double_counting():
    r = run_and_load("torsion_double_counting", "TORSION_DOUBLE_COUNTING.json")
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["covariant_identity_max_residual"] < 1e-12
    assert abs(r["summary"]["quartic_spin_ratio_with_alpha_half"] - 4.0) < 1e-9
    assert abs(r["beta_zero_limit_fit"]["torsion_norm_power_law_exponent"] - 1.0) < 1e-3
    assert abs(r["beta_zero_limit_fit"]["effective_spin_coefficient_power_law_exponent"] - 2.0) < 1e-3


def test_c17_cartan_holst_variation():
    r = run_and_load("cartan_holst_variation", "CARTAN_HOLST_VARIATION.json")
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["connection_variation_max_residual"] < 1e-12
    assert r["summary"]["torsion_ratio_min_max"] == [2.0, 2.0]
    assert r["summary"]["effective_spin_ratio_min_max"] == [4.0, 4.0]
    assert r["summary"]["workstreamB_delta_max"] < 1e-9
    assert r["operator_scan"]["singular_betas_in_scan"] == []


def test_c19_constitutive_models():
    r = run_and_load("spin_models", "SPIN_MODELS.json")
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["quadratic_commutator_norm"] < 1e-12
    assert r["summary"]["nonlinear_commutator_norm"] < 1e-12
    assert r["summary"]["anisotropic_commutator_norm"] > 1e-3


def test_c20_weyssenhoff_dirac_limits():
    r = run_and_load("weyssenhoff_dirac_limits", "WEYSSENHOFF_DIRAC_LIMITS.json")
    assert r["summary"]["status"] == "PASS"
    assert abs(r["weyssenhoff_limit"]["effective_spin_coefficient_ratio_to_q_min"] - 1.0) < 1e-9
    assert abs(r["dirac_limit"]["weyssenhoff_current_total_antisym_norm_ratio"] - 1.0 / 3.0**0.5) < 1e-9
    assert r["dirac_limit"]["dirac_spin_current_total_antisym_residual"] < 1e-12
    assert "FAILED" in r["dirac_limit"]["status"]


def test_c21_noether_and_belinfante():
    r = run_and_load("noether_currents", "NOETHER_CURRENTS.json")
    assert r["summary"]["status"] == "PASS"
    assert r["belinfante_total_antisym_dirac_type"]["max_double_divergence_norm"] < 1e-12
    assert r["belinfante_weyssenhoff_type"]["max_double_divergence_norm"] > 1e-3
    assert r["belinfante_weyssenhoff_type"]["max_TB_asymmetry_residual"] < 1e-12
    assert r["particle_number_FLRW_test"]["continuity_residual"] < 1e-12
    assert r["workstream_A_compatibility"]["summary_status"] == "PASS"
    assert r["workstream_A_compatibility"]["max_R_norm"] < 1e-12


def test_c22_constraint_dof():
    r = run_and_load("constraint_dof_dirac", "CONSTRAINT_DOF.json")
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["reduced_physical_dof"] == 3.0
    assert r["summary"]["unphysical_rotational_gauge_modes_in_reduced_sector"] == 0
    assert all(row["PB_matrix_rank"] == 6 for row in r["rows"])
    assert r["full_coupled_theory"]["status"] == "OPEN"


def test_c23_stability_hyperbolicity():
    r = run_and_load("stability_hyperbolicity", "STABILITY_HYPERBOLICITY.json")
    assert r["summary"]["status"] == "PASS"
    assert r["summary"]["all_finite_spin_backgrounds_stationary"] is True
    assert r["summary"]["quadratic_finite_spin_neutral"] is True
    assert r["summary"]["nonlinear_isotropic_finite_spin_neutral"] is True
    assert r["summary"]["anisotropic_positive_oscillatory"] is True
    assert r["summary"]["biaxial_opposite_signs_real_growth"] is True
    assert r["summary"]["hyperbolicity_unconditional"] is False


def test_c24_independent_validation_evidence():
    # The validation JSON files are produced by running all scripts; tests
    # assert their recorded PASS and non-vacuous negative controls.
    names = [
        "MATERIAL_CONNECTION_CHECK.json",
        "TORSION_DOUBLE_COUNTING.json",
        "CARTAN_HOLST_VARIATION.json",
        "SPIN_MODELS.json",
        "WEYSSENHOFF_DIRAC_LIMITS.json",
        "NOETHER_CURRENTS.json",
        "CONSTRAINT_DOF.json",
        "STABILITY_HYPERBOLICITY.json",
    ]
    for name in names:
        p = ROOT / "validation" / name
        assert p.exists(), f"missing validation evidence {name}"
        d = json.loads(p.read_text(encoding="utf-8"))
        assert d["summary"]["status"] == "PASS"
    p = ROOT / "validation" / "INDEPENDENT_VALIDATION.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    assert d["summary"]["status"] == "PASS"
    assert d["summary"]["max_Delta_workstreamB"] < 1e-9
    assert d["summary"]["external_torsion_negative_control_Delta"] > 1e-3
    assert d["summary"]["torsion_free_limit_residual"] < 1e-12
    assert d["independent_vs_v14_operator"]["MR_max_abs_diff"] < 1e-12
    assert d["independent_vs_v14_operator"]["ME_max_abs_diff"] < 1e-12


def test_gate_matrix_and_required_documents():
    required = [
        "REPORT.md",
        "ACTION_COMPLETE.md",
        "VARIATIONAL_DERIVATION.md",
        "TORSION_COEFFICIENT_AUDIT.md",
        "CARTAN_HOLST_VARIATION.md",
        "NOETHER_IDENTITIES.md",
        "CONSTRAINT_AND_DOF_ANALYSIS.md",
        "STABILITY_HYPERBOLICITY.md",
        "NUMERICAL_VALIDATION.md",
        "GATE_MATRIX.json",
        "CORRECTION_REGISTER.md",
    ]
    for name in required:
        assert (ROOT / name).exists(), f"missing required deliverable {name}"
    gate = json.loads((ROOT / "GATE_MATRIX.json").read_text(encoding="utf-8"))
    allowed = {"PASS", "CONDITIONAL", "FAIL", "OPEN", "NOT APPLICABLE"}
    for gate_row in gate["gates"]:
        assert gate_row["status"] in allowed
    assert gate["overall_verdict"]["complete_variational_theory"] is False
    assert gate["overall_verdict"]["workstreams_D_to_G_may_begin"] is False
