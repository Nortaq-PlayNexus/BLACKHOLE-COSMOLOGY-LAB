"""Tests for Phase 14C normalization and averaging audit."""

from __future__ import annotations

import json
import sys
from pathlib import Path


V14C_ROOT = Path(__file__).resolve().parents[1]
if str(V14C_ROOT) not in sys.path:
    sys.path.insert(0, str(V14C_ROOT))

from verification.spin_normalization_checks import run_checks  # noqa: E402


def test_symbolic_checks_pass() -> None:
    result = run_checks()
    assert result["all_checks_pass"] is True
    assert result["spatial_bivector_invariant"] is True
    assert result["coefficient_agreement_lambda"] is True
    assert result["scaled_gap_positive_for_0_le_w_lt_1"] is True
    assert result["bounce_scale_scaling"] is True


def test_source_register_records_access_status() -> None:
    register = json.loads(
        (V14C_ROOT / "sources" / "source_register.json").read_text(encoding="utf-8")
    )
    status = {item["id"]: item["access_status"] for item in register["sources"]}
    assert status["OK1987"] == "FULL_TEXT_UNAVAILABLE"
    assert status["RS1983"] == "FULL_TEXT_UNAVAILABLE"
    assert status["BHL2007"] == "FULL_TEXT_INSPECTED"
    assert status["PN2022"] == "FULL_TEXT_INSPECTED"


def test_assumption_register_keeps_rejected_claims() -> None:
    register = json.loads(
        (V14C_ROOT / "assumption_register.json").read_text(encoding="utf-8")
    )
    entries = {item["id"]: item for item in register["entries"]}
    assert entries["A7"]["classification"] == "REJECTED"
    assert entries["A9"]["classification"] == "REJECTED"
    assert entries["A1"]["classification"] == "UNVERIFIED"


def test_results_record_gates_and_decision() -> None:
    text = (V14C_ROOT / "phase14c_results.md").read_text(encoding="utf-8")
    assert "**UNRESOLVED**" in text
    for gate in ("A:", "B:", "C:", "D:", "E:", "F:", "G:"):
        assert gate in text


def test_required_reports_exist() -> None:
    required = [
        "spin_notation_and_normalization.md",
        "bhl_equation_reconstruction.md",
        "random_spin_coefficient_derivation.md",
        "obukhov_ray_smalley_access_audit.md",
        "transport_equation_full_audit.md",
        "averaging_linearization_comparison.md",
        "matter_principal_symbol_v2.md",
        "bounce_sensitivity_to_spin_normalization.md",
        "phase14c_results.md",
    ]
    assert all((V14C_ROOT / name).is_file() for name in required)
