"""Tests for the Phase 7 independent theoretical audit."""

from __future__ import annotations

import json
from pathlib import Path

from research.v7.verification.independent_phase7_audit import audit


def test_independent_audit_passes() -> None:
    result = audit()
    assert result["status"] == "PASS"
    assert all(item["pass"] for item in result["checks"].values())


def test_negative_shortcuts_are_not_identities() -> None:
    result = audit()["checks"]["negative_shortcut_tests"]
    assert result["checks"]["radial_symmetry_does_not_force_isotropy"]
    assert result["checks"]["raw_and_effective_euler_need_spin_force"]


def test_spherical_flux_equations_are_verified() -> None:
    result = audit()["checks"]["spherical_conservation"]
    assert result["pass"]
    assert "Derivative(Q" in result["equations"]["energy"] or "Q" in result["equations"]["energy"]
    assert "p_r" in result["equations"]["radial_momentum"]


def test_selected_project_convention_is_recorded() -> None:
    path = Path(__file__).parents[1] / "artifacts" / "source_bibliography.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    convention = data["convention"]
    assert convention["project_signature"] == "+---"
    assert convention["selected_spin_square"] == "(hbar*c*n_f)^2/8"
    assert convention["selected_q"] == "kappa*(hbar*c)^2*n_f^2/32"


def test_solver_boundary_is_explicit() -> None:
    root = Path(__file__).parents[1]
    decision = (root / "11_FINAL_GO_NO_GO_DECISION.md").read_text(
        encoding="utf-8"
    )
    assert "solver_authorized" not in decision or "No solver is implemented" in decision
    assert "NO-GO for a Phase 7 collapse solver" in decision
