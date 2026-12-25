"""Regression tests for U-08a scalar perturbations of the effective bounce."""
from __future__ import annotations

import importlib.util
import math
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "scripts" / "scalar_perturbations_u08a.py"
spec = importlib.util.spec_from_file_location("u08a", MOD_PATH)
mod = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(mod)

_CACHE = {}


def result():
    if "r" not in _CACHE:
        _CACHE["r"] = mod.run()
    return _CACHE["r"]


def test_closure_matches_phase11_and_cs2_formula():
    r = mod.symbolic_closure_and_cs2()
    assert r["matches_phase11_acoustic_speed"] is True
    assert r["cs2_at_bounce_x_eq_1"] == "7/3"
    assert r["cs2_as_x_to_infinity"] == "1/3"
    assert r["positive_real_x_zeros_of_numerator"] == ["3*sqrt(2)/2"]
    assert r["positive_real_x_poles_of_denominator"] == ["sqrt(6)/2"]


def test_cs2_regimes_and_values():
    assert abs(mod.cs2_of_x(1.0) - 7.0 / 3.0) < 1e-14
    assert mod.cs2_of_x(1.0) > 1.0
    assert mod.cs2_of_x(1.5) < 0.0
    assert abs(mod.cs2_of_x(1.5) + 1.0) < 1e-14
    assert mod.cs2_of_x(2.0) < 0.0
    assert 0.0 < mod.cs2_of_x(3.0) < 1.0 / 3.0
    # pole and zero locations
    x1 = math.sqrt(1.5)
    x2 = math.sqrt(4.5)
    assert mod.cs2_of_x(x1 * (1 + 1e-6)) < -100.0
    assert abs(mod.cs2_of_x(x2 * (1 - 1e-6))) < 1e-3
    # denominator/numerator exact signs
    u = sp.symbols("u", positive=True)
    cs2 = (9 * u - 2) / (3 * (3 * u - 2))
    assert sp.solve(sp.numer(sp.together(cs2)), u) == [sp.Rational(2, 9)]
    assert sp.solve(sp.denom(sp.together(cs2)), u) == [sp.Rational(2, 3)]


def test_potential_equation_known_limits():
    r = mod.symbolic_potential_equation_validation()
    assert r["radiation_solution_passes"] is True
    assert r["matter_equation_matches"] is True
    assert r["matter_solution_passes"] is True


def test_wkb_amplification_positive_and_grows_with_k():
    w = mod.wkb_amplification()
    assert w["dimensionless_integral"] > 1.0
    assert w["coefficient_G_over_K"] > 2.0
    assert abs(w["coefficient_G_over_K"] - 2.38240544807) < 1e-8
    rows = w["rows_by_K"]
    assert all(rows[i]["wkb_exponent_G"] < rows[i + 1]["wkb_exponent_G"] for i in range(len(rows) - 1))
    assert rows[0]["amplification_exp_G"] > 1.0


def test_sample_regimes_and_summary():
    r = result()
    assert r["summary"]["status"] == "PASS"
    assert all(r["checks"].values())
    regimes = [row["regime"] for row in r["sample_regimes"]]
    assert "superluminal >1" in regimes
    assert "gradient instability cs2<0" in regimes
    assert "subluminal 0<cs2<=1/3" in regimes
    assert "U-08 remains PARTIAL" in r["limitations"][-1]
    assert "Holst" in r["summary"]["holst_effect"]
