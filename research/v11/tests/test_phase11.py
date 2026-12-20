"""Tests for the Phase 11 derivative-spin principal-symbol audit."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


V11_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = V11_ROOT.parents[1]
if str(V11_ROOT) not in sys.path:
    sys.path.insert(0, str(V11_ROOT))

from verification.independent_phase11_audit import run_audit  # noqa: E402


def test_independent_phase11_audit_passes() -> None:
    result = run_audit()
    assert result["independent"] is True
    assert result["imports_historical_research"] is False
    assert result["solver_implemented"] is False
    assert result["status"] == "PASS"
    assert result["failed_checks"] == []


def test_negative_controls_are_present() -> None:
    result = run_audit()
    assert result["checks"]["negative_control_spin_time_coupling"]["pass"] is True
    assert result["checks"]["negative_control_nonzero_background_spin"]["pass"] is True
    assert result["checks"]["principal_determinant_factorizes"]["pass"] is True


def test_experiment_register_is_complete() -> None:
    register = json.loads(
        (V11_ROOT / "experiments" / "phase11_experiment_register.json").read_text(
            encoding="utf-8"
        )
    )
    experiments = register["experiments"]
    assert len(experiments) == 7
    assert {item["id"] for item in experiments} == {
        f"V11-{index:03d}" for index in range(1, 8)
    }
    assert all(item["status"] in {"PASS", "CONDITIONAL", "BLOCKED", "FAIL", "NOT TESTED"} for item in experiments)


def test_results_record_no_solver_or_bounce() -> None:
    results = json.loads(
        (V11_ROOT / "artifacts" / "phase11_results.json").read_text(encoding="utf-8")
    )
    assert results["solver_implemented"] is False
    assert results["trajectory_artifacts"] == []
    assert results["claims"]["regular_bounce_established"] is False
    assert results["claims"]["baby_universe_established"] is False
    assert results["claims"]["acoustic_determinant_unchanged"] is True


def test_sha256_manifest_matches_files() -> None:
    manifest_path = V11_ROOT / "artifacts" / "sha256_manifest.json"
    assert manifest_path.is_file()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["file_count"] == len(manifest["files"])
    for entry in manifest["files"]:
        path = REPO_ROOT / Path(entry["path"])
        assert path.is_file(), entry["path"]
        assert path.stat().st_size == entry["bytes"], entry["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], entry["path"]
