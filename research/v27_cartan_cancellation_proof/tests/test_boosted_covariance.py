"""Regression test for boosted covariance negative result."""
from __future__ import annotations
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("bc", ROOT/"scripts/boosted_covariance_check.py")
mod=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_naive_covariant_promotion_fails():
    r=mod.run()
    assert r["summary"]["status"]=="FAIL"
    rest=[x for x in r["rows"] if x["boost_v"]==[0.0,0.0,0.0]]
    boosted=[x for x in r["rows"] if x["boost_v"]!=[0.0,0.0,0.0]]
    assert rest and all(x["vanishes_1e-9"] for x in rest)
    assert boosted and any(not x["vanishes_1e-9"] for x in boosted)
    assert max(x["max_abs_delta"] for x in boosted) > 1.0
    assert "FAILS in boosted frames" in r["summary"]["result"]
