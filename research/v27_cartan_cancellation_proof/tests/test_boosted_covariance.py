"""Regression test for corrected boosted covariance check."""
from __future__ import annotations
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("bc", ROOT/"scripts/boosted_covariance_check.py")
mod=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_corrected_boosted_covariance_passes():
    r=mod.run()
    assert r["summary"]["status"]=="PASS"
    assert len(r["rows"])==21
    assert all(x["vanishes_1e-9"] for x in r["rows"])
    assert max(x["max_abs_delta"] for x in r["rows"]) < 1e-9
    assert "CORRECTED RESULT" in r["summary"]["result"]
