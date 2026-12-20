"""Tests for the Phase 13 constrained-principal-symbol audit."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


V13_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = V13_ROOT.parents[1]
if str(V13_ROOT) not in sys.path:
    sys.path.insert(0, str(V13_ROOT))

from verification.independent_phase13_audit import run_audit  # noqa: E402


def test_independent_phase13_audit_passes() -> None:
    result = run_audit()
    assert result["independent"] is True
    assert result["imports_historical_research"] is False
    assert result["solver_implemented"] is False
    assert result["status"] == "PASS"
    assert result["failed_checks"] == []


def test_constraint_and_gauge_controls_are_present() -> None:
    checks = run_audit()["checks"]
    for name in (
        "constraint_removing_spin_mode_diagonalizes",
        "constraint_removing_coupled_acoustic_mode_diagonalizes",
        "gauge_quotient_can_remove_jordan_block",
        "naive_constraint_substitution_changes_spectrum",
        "constraint_projection_can_diagonalize",
    ):
        assert checks[name]["pass"] is True, name


def test_hyperbolic_and_defective_controls_are_distinguished() -> None:
    checks = run_audit()["checks"]
    assert checks["wave_equation_strongly_hyperbolic_control"]["pass"] is True
    assert checks["defective_control_not_diagonalizable"]["pass"] is True
    assert checks["wave_control_has_symmetrizer"]["pass"] is True
    assert checks["defective_control_has_no_positive_symmetrizer"]["pass"] is True


def test_experiment_register_is_complete() -> None:
    register = json.loads(
        (V13_ROOT / "experiments" / "phase13_experiment_register.json").read_text(
            encoding="utf-8"
        )
    )
    experiments = register["experiments"]
    assert len(experiments) == 7
    assert {item["id"] for item in experiments} == {
        f"V13-{index:03d}" for index in range(1, 8)
    }


def test_results_and_manifest() -> None:
    results = json.loads(
        (V13_ROOT / "artifacts" / "phase13_results.json").read_text(encoding="utf-8")
    )
    assert results["decision"] == "C"
    assert results["solver_implemented"] is False
    assert results["claims"]["strong_hyperbolicity_established"] is False
    manifest = json.loads(
        (V13_ROOT / "artifacts" / "sha256_manifest.json").read_text(encoding="utf-8")
    )
    assert manifest["file_count"] == len(manifest["files"])
    for entry in manifest["files"]:
        path = REPO_ROOT / Path(entry["path"])
        assert path.is_file(), entry["path"]
        assert path.stat().st_size == entry["bytes"], entry["path"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry["sha256"], entry["path"]
