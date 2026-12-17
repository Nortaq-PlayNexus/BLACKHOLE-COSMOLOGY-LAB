"""Tests for the Phase 9 causal-domain and model-feasibility audit."""

from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path


V9_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = V9_ROOT.parents[1]
if str(V9_ROOT) not in sys.path:
    sys.path.insert(0, str(V9_ROOT))

from engine.parameter_space import (  # noqa: E402
    bounce_threshold,
    causal_bound,
    dirac_acceleration_coefficient,
    sound_speed_squared,
    threshold_gap,
    w_over_rho,
)
from verification.independent_phase9_audit import run_audit  # noqa: E402


def test_independent_phase9_audit_passes() -> None:
    result = run_audit()
    assert result["independent"] is True
    assert result["imports_historical_validation"] is False
    assert result["solver_implemented"] is False
    assert result["status"] == "PASS"
    assert result["failed_checks"] == []
    assert len(result["checks"]) >= 20


def test_experiment_register_is_complete_and_honest() -> None:
    register = json.loads(
        (V9_ROOT / "experiments" / "phase9_investigation_register.json").read_text(
            encoding="utf-8"
        )
    )
    experiments = register["experiments"]
    assert len(experiments) == 17
    assert {item["id"] for item in experiments} == {
        f"V9-INV-{index:03d}" for index in range(1, 18)
    }
    required = {
        "research_question",
        "derivation",
        "assumptions",
        "source_references",
        "result",
        "independent_verification",
        "limitations",
        "status",
        "reproducibility",
    }
    assert all(required <= set(item) for item in experiments)
    assert {item["status"] for item in experiments} <= {
        "PASS",
        "CONDITIONAL",
        "BLOCKED",
        "FAIL",
        "NOT TESTED",
    }
    assert sum(item["status"] == "PASS" for item in experiments) == 9
    assert sum(item["status"] == "CONDITIONAL" for item in experiments) == 6
    assert sum(item["status"] == "BLOCKED" for item in experiments) == 2


def test_parameter_space_has_no_causal_bounce_overlap() -> None:
    for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0):
        assert threshold_gap(w) > 0.0
        for index in range(0, 121):
            x = index / 100.0
            speed = sound_speed_squared(w, x)
            causal = (
                w_over_rho(w, x) > 0.0
                and speed is not None
                and 0.0 <= speed <= 1.0
            )
            accelerating = x > bounce_threshold(w)
            assert not (causal and accelerating), (w, x)
    assert math.isclose(causal_bound(1.0 / 3.0), 2.0 / 9.0)
    assert math.isclose(bounce_threshold(1.0 / 3.0), 0.5)
    assert math.isclose(threshold_gap(1.0 / 3.0), 5.0 / 18.0)


def test_threshold_and_flat_turn_sound_speeds() -> None:
    for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0):
        threshold_speed = sound_speed_squared(w, bounce_threshold(w))
        assert threshold_speed is not None
        assert math.isclose(threshold_speed, -(1.0 + 2.0 * w), rel_tol=0.0, abs_tol=1.0e-12)
        flat_speed = sound_speed_squared(w, 1.0)
        assert flat_speed is not None
        assert math.isclose(flat_speed, w + 2.0, rel_tol=0.0, abs_tol=1.0e-12)
        assert w_over_rho(w, 1.0) < 0.0


def test_dirac_branch_has_no_regular_bounce_for_nonnegative_w() -> None:
    for w in (0.0, 1.0 / 3.0, 0.5, 1.0):
        for index in range(0, 101):
            x_dirac = index / 100.0
            assert dirac_acceleration_coefficient(w, x_dirac) > 0.0


def test_contraction_increases_x_for_0_le_w_lt_1() -> None:
    for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0):
        x0 = 0.05
        a0 = 1.0
        values = [
            x0 * (a / a0) ** (-3.0 * (1.0 - w))
            for a in (1.0, 0.8, 0.5, 0.2)
        ]
        assert all(later > earlier for earlier, later in zip(values, values[1:]))


def test_closed_turn_ranges_do_not_overlap_for_0_le_w_lt_1() -> None:
    for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0):
        y_causal_min = 1.0 - causal_bound(w)
        y_bounce_max = 1.0 - bounce_threshold(w)
        assert y_causal_min > y_bounce_max


def test_generated_results_record_no_solver_or_trajectory() -> None:
    results_path = V9_ROOT / "artifacts" / "phase9_results.json"
    assert results_path.is_file()
    results = json.loads(results_path.read_text(encoding="utf-8"))
    assert results["decision"] == "A"
    assert results["solver_implemented"] is False
    assert results["trajectory_artifacts"] == []
    assert results["independent_audit"]["status"] == "PASS"
    assert results["claims"]["regular_bounce_established"] is False
    assert results["claims"]["baby_universe_evidence"] is False


def test_sha256_manifest_matches_files() -> None:
    manifest_path = V9_ROOT / "artifacts" / "sha256_manifest.json"
    assert manifest_path.is_file()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["file_count"] == len(manifest["files"])
    for entry in manifest["files"]:
        path = REPO_ROOT / Path(entry["path"])
        assert path.is_file(), entry["path"]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert path.stat().st_size == entry["bytes"], entry["path"]
        assert digest == entry["sha256"], entry["path"]
