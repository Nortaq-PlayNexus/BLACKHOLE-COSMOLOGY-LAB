"""Tests for the Phase 8 analytical gate and preservation boundary."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


V8_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = V8_ROOT.parents[1]
if str(V8_ROOT) not in sys.path:
    sys.path.insert(0, str(V8_ROOT))

from verification.independent_phase8_audit import run_audit  # noqa: E402


def test_independent_phase8_audit_passes() -> None:
    result = run_audit()
    assert result["independent"] is True
    assert result["imports_historical_validation"] is False
    assert result["solver_implemented"] is False
    assert result["status"] == "PASS"
    assert result["failed_checks"] == []


def test_experiment_register_is_complete_and_honest() -> None:
    register = json.loads(
        (V8_ROOT / "experiments" / "phase8_investigation_register.json").read_text(
            encoding="utf-8"
        )
    )
    experiments = register["experiments"]
    assert register["decision"] == "NO-GO"
    assert register["solver_authorized"] is False
    assert len(experiments) == 15
    assert {item["experiment_id"] for item in experiments} == {
        f"V8-EXP-{index:03d}" for index in range(1, 16)
    }
    assert sum(item["status"] == "BLOCKED" for item in experiments) == 9
    assert sum(item["status"].startswith("COMPLETED_") for item in experiments) == 6
    assert all(
        item["status"] != "COMPLETED_NUMERICAL"
        for item in experiments
    )


def test_no_dynamical_engine_was_added() -> None:
    engine_python = list((V8_ROOT / "engine").glob("*.py"))
    assert engine_python == []
    assert not list(V8_ROOT.glob("**/*trajectory*.csv"))
    assert not list(V8_ROOT.glob("**/*trajectory*.npz"))


def test_generated_results_record_no_trajectory() -> None:
    results_path = V8_ROOT / "artifacts" / "phase8_results.json"
    assert results_path.is_file()
    results = json.loads(results_path.read_text(encoding="utf-8"))
    assert results["decision"] == "NO-GO"
    assert results["solver_authorized"] is False
    assert results["solver_implemented"] is False
    assert results["trajectory_artifacts"] == []
    assert results["bounce"] == "NOT_ESTABLISHED"


def test_sha256_manifest_matches_files() -> None:
    manifest_path = V8_ROOT / "artifacts" / "sha256_manifest.json"
    assert manifest_path.is_file()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for entry in manifest["files"]:
        path = REPO_ROOT / Path(entry["path"])
        assert path.is_file(), entry["path"]
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert path.stat().st_size == entry["bytes"], entry["path"]
        assert digest == entry["sha256"], entry["path"]
