"""Regression test for Workstream B symbolic Cartan cancellation proof."""
from __future__ import annotations
import importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("pcc", ROOT/"scripts/proof_cartan_cancellation.py")
mod=importlib.util.module_from_spec(spec); assert spec and spec.loader; spec.loader.exec_module(mod)

def test_symbolic_cancellation():
    r=mod.run()
    assert r["summary"]["status"]=="PASS"
    assert r["nonzero_component_count"]==0
    assert r["trace_K_u"]=="0"
    assert len(r["Delta_components"])==16
    assert all(v=="0" for v in r["Delta_components"].values())
    assert "fluid rest frame" in r["limitations"][0]
