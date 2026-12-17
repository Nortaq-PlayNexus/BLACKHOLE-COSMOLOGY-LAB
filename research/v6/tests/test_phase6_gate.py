"""Tests for the Phase 6 NO-GO decision and independent validations."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from research.v6.validation.equation_inventory import inventory
from research.v6.validation.independent_covariant_audit import audit
from research.v6.validation.reproduce_phase5_initial_data import reproduce


ROOT = Path(__file__).resolve().parents[3]
ARTIFACTS = ROOT / "research" / "v6" / "artifacts"


def test_scientific_gate_is_no_go() -> None:
    result = inventory()
    assert result["decision"]["decision"] == "NO-GO"
    assert result["decision"]["solver_authorized"] is False
    assert len(result["closure_deficit"]) >= 5


def test_independent_covariant_identities_pass_with_explicit_scope() -> None:
    result = audit()
    assert result["geometry"]["pass"] is True
    assert result["conservation"]["pass"] is True
    assert result["matter_closure"]["pass"] is True
    assert result["homogeneous_reduction"]["pass"] is True
    assert result["local_geometry"]["pass"] is True
    assert (
        result["equation_status"]["full_spin_current_transport"]
        == "UNRESOLVED"
    )
    assert (
        result["equation_status"]["closed_inhomogeneous_matter_principal_symbol"]
        == "UNRESOLVED"
    )


def test_phase5_trapped_initial_slice_reproduces_independently() -> None:
    result = reproduce(ROOT)
    assert result["all_checks_pass"] is True
    assert result["recomputed"]["trapped_point_count"] == 22
    assert result["time_evolution"] == "NOT_TESTED"


def test_all_dynamical_experiments_are_explicitly_blocked() -> None:
    statuses = json.loads(
        (ARTIFACTS / "experiment_status.json").read_text(encoding="utf-8")
    )
    assert statuses["decision"] == "NO-GO"
    assert len(statuses["experiments"]) == 10
    assert all(
        experiment["status"]
        == "NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED"
        for experiment in statuses["experiments"]
    )
    assert statuses["trajectory_artifacts"] == []


def test_phase6_artifact_manifest_is_reproducible() -> None:
    manifest = json.loads(
        (ARTIFACTS / "sha256_manifest.json").read_text(encoding="utf-8")
    )
    failures: list[str] = []
    for name, expected in manifest["files"].items():
        path = ARTIFACTS / name
        if not path.is_file():
            failures.append(f"missing:{name}")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            failures.append(f"hash:{name}")
    assert failures == []
