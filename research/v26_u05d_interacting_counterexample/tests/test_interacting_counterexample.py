"""Regression tests for Phase VI interacting Belinfante counterexample."""
from __future__ import annotations
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("ibc", ROOT/"scripts/interacting_belinfante_counterexample.py")
mod=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_interacting_counterexample():
    r=mod.run()
    assert r["summary"]["status"]=="PASS"
    assert r["summary"]["lambda_zero_R_zero"] is True
    assert r["summary"]["interacting_R_nonzero"] is True
    assert r["summary"]["interacting_EOM_satisfied"] is True
    assert len(r["rows"])==9
    assert all(x["R_norm"]<1e-10 for x in r["rows"] if x["lambda"]==0)
    assert all(x["R_norm"]>1.0 for x in r["rows"] if x["lambda"]>0)
    assert "requires" in r["summary"]["result"] and "ERR-04" in r["summary"]["result"]
