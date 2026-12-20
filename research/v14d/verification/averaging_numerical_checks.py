"""Explicit weighted-average commutator checks for Phase 14D.

This replaces the Phase 14C tautology with integral definitions.  It uses
SymPy only and imports no historical research code.
"""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

ARTIFACT = Path(__file__).resolve().parents[1] / "artifacts" / "averaging_commutator_results.json"


def average(expr, variable, lower, upper, weight):
    return sp.integrate(weight * expr, (variable, lower, upper)) / sp.integrate(
        weight, (variable, lower, upper)
    )


def spatial_formula(expr, variable, lower, upper, weight, x):
    mean = average(expr, variable, lower, upper, weight)
    mu = sp.integrate(weight, (variable, lower, upper))
    weight_x = sp.diff(weight, x)
    weight_at_upper = weight.subs(variable, upper)
    weight_at_lower = weight.subs(variable, lower)
    lower_x = sp.diff(lower, x)
    upper_x = sp.diff(upper, x)
    return sp.simplify(
        (
            mean
            * (
                sp.integrate(weight_x, (variable, lower, upper))
                + upper_x * weight_at_upper
                - lower_x * weight_at_lower
            )
            - sp.integrate(weight_x * expr, (variable, lower, upper))
            - upper_x * weight_at_upper * expr.subs(variable, upper)
            + lower_x * weight_at_lower * expr.subs(variable, lower)
        )
        / mu
    )


def temporal_formula(expr, variable, lower, upper, weight, t):
    mean = average(expr, variable, lower, upper, weight)
    mu = sp.integrate(weight, (variable, lower, upper))
    weight_t = sp.diff(weight, t)
    weight_at_upper = weight.subs(variable, upper)
    weight_at_lower = weight.subs(variable, lower)
    lower_t = sp.diff(lower, t)
    upper_t = sp.diff(upper, t)
    return sp.simplify(
        (
            mean
            * (
                sp.integrate(weight_t, (variable, lower, upper))
                + upper_t * weight_at_upper
                - lower_t * weight_at_lower
            )
            - sp.integrate(weight_t * expr, (variable, lower, upper))
            - upper_t * weight_at_upper * expr.subs(variable, upper)
            + lower_t * weight_at_lower * expr.subs(variable, lower)
        )
        / mu
    )


def run_checks() -> dict:
    x, y, t = sp.symbols("x y t", real=True)
    results = {}

    # 1. Fixed domain, x-independent weight: commutator must vanish.
    s1 = x * y + y**2
    direct_1 = sp.simplify(
        average(sp.diff(s1, x), y, 0, 1, 1) - sp.diff(average(s1, y, 0, 1, 1), x)
    )
    formula_1 = spatial_formula(s1, y, sp.Integer(0), sp.Integer(1), sp.Integer(1), x)
    results["fixed_domain_uniform"] = {
        "direct": direct_1,
        "formula": formula_1,
        "matches": sp.simplify(direct_1 - formula_1) == 0,
        "commutator": direct_1,
    }

    # 2. Moving domain [0,x], uniform weight: nonzero commutator.
    s2 = x * y + y**2
    direct_2 = sp.simplify(
        average(sp.diff(s2, x), y, 0, x, 1) - sp.diff(average(s2, y, 0, x, 1), x)
    )
    formula_2 = spatial_formula(s2, y, sp.Integer(0), x, sp.Integer(1), x)
    results["moving_domain_uniform"] = {
        "direct": direct_2,
        "formula": formula_2,
        "matches": sp.simplify(direct_2 - formula_2) == 0,
        "commutator": direct_2,
    }

    # 3. Fixed domain, x-dependent weight: nonzero commutator.
    s3 = y
    w3 = 1 + x * y
    direct_3 = sp.simplify(
        average(sp.diff(s3, x), y, 0, 1, w3) - sp.diff(average(s3, y, 0, 1, w3), x)
    )
    formula_3 = spatial_formula(s3, y, sp.Integer(0), sp.Integer(1), w3, x)
    results["fixed_domain_nonuniform_weight"] = {
        "direct": direct_3,
        "formula": formula_3,
        "matches": sp.simplify(direct_3 - formula_3) == 0,
        "commutator": direct_3,
    }

    # 4. Time-dependent domain [0,t], uniform weight.
    s4 = t * y + y**2
    direct_4 = sp.simplify(
        average(sp.diff(s4, t), y, 0, t, 1) - sp.diff(average(s4, y, 0, t, 1), t)
    )
    formula_4 = temporal_formula(s4, y, sp.Integer(0), t, sp.Integer(1), t)
    results["time_dependent_domain_uniform"] = {
        "direct": direct_4,
        "formula": formula_4,
        "matches": sp.simplify(direct_4 - formula_4) == 0,
        "commutator": direct_4,
    }

    # 5. Discrete ensemble: first-order nonlinear comparison.
    background = [sp.Integer(-1), sp.Integer(1)]
    perturbations = {
        "correlated": [sp.Integer(-1), sp.Integer(1)],
        "anticorrelated": [sp.Integer(1), sp.Integer(-1)],
        "constant_shift": [sp.Integer(1), sp.Integer(1)],
    }
    mean_background = sp.Rational(sum(background), len(background))
    nonlinear = {}
    for name, perturbation in perturbations.items():
        mean_perturbation = sp.Rational(sum(perturbation), len(perturbation))
        mean_square_shifted = sp.Rational(
            sum((s + d) ** 2 for s, d in zip(background, perturbation)), len(background)
        )
        square_of_means = (mean_background + mean_perturbation) ** 2
        first_order_difference = sp.simplify(
            2
            * (
                sp.Rational(
                    sum(s * d for s, d in zip(background, perturbation)),
                    len(background),
                )
                - mean_background * mean_perturbation
            )
        )
        nonlinear[name] = {
            "mean_perturbation": mean_perturbation,
            "mean_square_shifted": mean_square_shifted,
            "square_of_means": square_of_means,
            "difference": sp.simplify(mean_square_shifted - square_of_means),
            "first_order_difference": first_order_difference,
        }
    results["nonlinear_comparison"] = nonlinear

    results["all_checks_pass"] = (
        results["fixed_domain_uniform"]["matches"]
        and results["fixed_domain_uniform"]["commutator"] == 0
        and results["moving_domain_uniform"]["matches"]
        and results["moving_domain_uniform"]["commutator"] != 0
        and results["fixed_domain_nonuniform_weight"]["matches"]
        and results["fixed_domain_nonuniform_weight"]["commutator"] != 0
        and results["time_dependent_domain_uniform"]["matches"]
        and results["time_dependent_domain_uniform"]["commutator"] != 0
        and nonlinear["correlated"]["first_order_difference"] != 0
    )
    return results


def json_safe(value):
    if isinstance(value, sp.Basic):
        return str(value)
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, list):
        return [json_safe(item) for item in value]
    return value


def main() -> int:
    result = run_checks()
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_text(
        json.dumps(json_safe(result), indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps(json_safe(result), indent=2, sort_keys=True))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
