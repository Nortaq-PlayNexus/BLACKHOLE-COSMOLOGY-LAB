"""Regression tests for Phase V off-shell Belinfante hardening check."""
from __future__ import annotations
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("hv", ROOT/"scripts/hardening_checks.py")
mod=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_offshell_residual_nonzero():
    r=mod.run()
    assert r["summary"]["status"]=="PASS"
    assert len(r["rows"])==3
    assert all(x["residual_norm"]>1e-3 and x["T_norm"]>0.1 and x["divS_norm"]>0.1 for x in r["rows"])
    assert "on-shell only" in r["summary"]["result"]
    assert "ERR-04" in r["summary"]["result"]
