"""Tests for the Phase 10 retrospective audit."""

from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path


V10_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = V10_ROOT.parents[1]
if str(V10_ROOT) not in sys.path:
    sys.path.insert(0, str(V10_ROOT))

from engine.retrospective_calculations import (  # noqa: E402
    dirac_branch,
    energy_conditions,
    parameter_thresholds,
    phase4_closed_turns,
    phase4_flat_reproduction,
    phase5_trapped_reproduction,
)
from verification.independent_phase10_audit import run_audit  # noqa: E402


def test_independent_phase10_audit_passes() -> None:
    result = run_audit()
    assert result["independent"] is True
    assert result["imports_historical_research"] is False
    assert result["solver_implemented"] is False
    assert result["status"] == "PASS"
    assert result["failed_checks"] == []


def test_flat_historical_bounce_is_reproduced_but_crosses_causal_bound(tmp_path: Path) -> None:
    summary = phase4_flat_reproduction(tmp_path)
    assert abs(summary["numerical_bounce_scale_factor"] - 0.2) < 1.0e-6
    assert abs(summary["numerical_bounce_time"] - 0.1850973096640289) < 1.0e-6
    crossings = summary["crossings_before_bounce"]
    a_causal = crossings["causal_bound_2_over_9"]["a"]
    a_accel = crossings["acceleration_threshold_1_over_2"]["a"]
    a_w0 = crossings["W_zero_2_over_3"]["a"]
    a_bounce = summary["numerical_bounce_scale_factor"]
    assert a_causal > a_accel > a_w0 > a_bounce
    assert math.isclose(a_causal, math.sqrt(0.18), rel_tol=0.0, abs_tol=1.0e-12)
    assert math.isclose(a_accel, math.sqrt(0.08), rel_tol=0.0, abs_tol=1.0e-12)
    assert math.isclose(a_w0, math.sqrt(0.06), rel_tol=0.0, abs_tol=1.0e-12)
    assert crossings["causal_bound_2_over_9"]["region"] == "causal"
    assert crossings["acceleration_threshold_1_over_2"]["region"] == "gradient_instability"
    assert crossings["W_zero_2_over_3"]["region"] == "principal_symbol_degenerate"


def test_closed_turn_is_never_causal(tmp_path: Path) -> None:
    result = phase4_closed_turns(tmp_path)
    assert result["x_at_lower_turn"] >= 0.5
    assert result["x_at_lower_turn"] > 2 / 9
    assert result["lower_turn_acceleration_positive"] is True
    assert result["identity_x_lower_minus_one_half"] >= 0.0


def test_threshold_family_has_no_strict_overlap(tmp_path: Path) -> None:
    result = parameter_thresholds(tmp_path)
    for row in result["rows"]:
        if row["w"] < 1:
            assert row["gap"] > 0
            assert row["strict_overlap"] is False
        else:
            assert math.isclose(row["gap"], 0.0, abs_tol=1.0e-15)


def test_energy_conditions_hold_at_causal_bound(tmp_path: Path) -> None:
    result = energy_conditions(tmp_path)
    row = next(item for item in result["rows"] if math.isclose(item["x"], 2 / 9))
    assert row["weak"] and row["null"] and row["strong"] and row["dominant"]
    assert math.isclose(row["sound_speed_squared"], 0.0, abs_tol=1.0e-15)
    threshold = next(item for item in result["rows"] if math.isclose(item["x"], 0.5))
    assert threshold["weak"] and threshold["null"] and threshold["dominant"]
    assert threshold["strong"] is True
    assert math.isclose(threshold["strong_value"], 0.0, abs_tol=1.0e-15)
    assert math.isclose(threshold["sound_speed_squared"], -5 / 3, abs_tol=1.0e-12)


def test_phase5_trapped_slice_reproduces_from_saved_data(tmp_path: Path) -> None:
    result = phase5_trapped_reproduction(tmp_path)
    assert result["status"] == "CONFIRMED"
    assert all(case["trapped_point_count"] == 22 for case in result["cases"])
    assert all(
        math.isclose(case["minimum_chi"], -0.046199950192132994, abs_tol=1.0e-15)
        for case in result["cases"]
    )
    assert all(case["maximum_null_expansion_recalculation_error"] == 0.0 for case in result["cases"])


def test_dirac_branch_has_no_regular_bounce_for_nonnegative_w(tmp_path: Path) -> None:
    result = dirac_branch(tmp_path)
    for row in result["rows"]:
        assert row["regular_bounce_established"] is False
        if row["w"] >= 0:
            assert row["positive_acceleration_window"] is None


def test_experiment_register_is_complete() -> None:
    register = json.loads(
        (V10_ROOT / "experiments" / "phase10_experiment_register.json").read_text(
            encoding="utf-8"
        )
    )
    experiments = register["experiments"]
    assert len(experiments) == 10
    assert {item["id"] for item in experiments} == {
        f"V10-{index:03d}" for index in range(1, 11)
    }
    required = {
        "research_question",
        "equations",
        "assumptions",
        "method",
        "expected_diagnostic",
        "actual_result",
        "limitations",
        "reproducibility",
        "evidence_classification",
    }
    assert all(required <= set(item) for item in experiments)


def test_results_record_no_collapse_solver() -> None:
    results = json.loads(
        (V10_ROOT / "artifacts" / "phase10_results.json").read_text(encoding="utf-8")
    )
    assert results["decision"] == "B"
    assert results["solver_implemented"] is False
    assert results["trajectory_scope"].startswith("audit of the historical homogeneous ODE")
    assert results["claims"]["baby_universe_established"] is False


def test_sha256_manifest_matches_files() -> None:
    manifest_path = V10_ROOT / "artifacts" / "sha256_manifest.json"
    assert manifest_path.is_file()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["file_count"] == len(manifest["files"])
    for entry in manifest["files"]:
        path = REPO_ROOT / Path(entry["path"])
        assert path.is_file(), entry["path"]
        assert path.stat().st_size == entry["bytes"], entry["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], entry["path"]
