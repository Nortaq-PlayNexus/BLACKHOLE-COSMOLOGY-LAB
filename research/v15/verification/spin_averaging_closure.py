"""Spin-averaging closure theorem checks. No historical import."""

from __future__ import annotations

import json
from pathlib import Path

import sympy as sp

ARTIFACT = Path(__file__).resolve().parents[1] / "artifacts" / "independent_audit.json"


def run_checks() -> dict[str, object]:
    w, rho, q, s, Theta, R, x, n, alpha = sp.symbols(
        "w rho q s Theta R x n alpha", positive=True
    )
    checks: dict[str, object] = {}

    # Effective continuity for q = alpha*n^s, derived from the component laws.
    q_expr = alpha * n**s
    d_rho = -(1 + w) * rho * Theta
    d_n = -n * Theta
    d_q = sp.diff(q_expr, n) * d_n
    lhs = d_rho - d_q + ((1 + w) * rho - 2 * q_expr) * Theta
    residual = (s - 2) * q_expr * Theta
    checks["effective_continuity_residual"] = sp.simplify(lhs - residual) == 0
    checks["effective_continuity_formula"] = str(sp.factor(lhs))
    checks["closure_unique_s_equals_2"] = sp.solve(
        sp.Eq((s - 2) * q * Theta, 0), s
    ) == [2]

    # General-s acoustic speed.
    W = (1 + w) * rho - 2 * q
    cs2 = (w * (1 + w) * rho - s * q) / W
    checks["sound_speed_general_s"] = str(sp.factor(cs2))
    checks["sound_speed_s2"] = sp.simplify(cs2.subs(s, 2) - (w * (1 + w) * rho - 2 * q) / W) == 0

    # Gap for general s.
    gap = (1 + 3 * w) / 4 - w * (1 + w) / s
    checks["gap_general_s"] = str(sp.factor(gap))
    checks["gap_s2_identity"] = sp.simplify(
        gap.subs(s, 2) - (1 - w) * (1 + 2 * w) / 4
    ) == 0
    checks["s2_no_overlap_0_to_1"] = (
        sp.solveset(gap.subs(s, 2) > 0, w, domain=sp.Interval.open(0, 1))
        == sp.Interval.open(0, 1)
    )
    checks["general_s_overlap_boundary"] = str(
        sp.factor(sp.solve(sp.Eq(gap, 0), s)[0])
    )

    # Curvature at a turn: y=1-x ranges are separated by the same gap.
    causal_bound = w * (1 + w) / 2
    threshold = (1 + 3 * w) / 4
    checks["turn_y_ranges_separated"] = sp.simplify(
        (1 - causal_bound) - (1 - threshold) - (threshold - causal_bound)
    ) == 0

    # Positive spin-coefficient rescaling in x=q/rho.
    checks["rescaled_gap"] = sp.simplify(
        ((1 + 3 * w) / (4 * R) - w * (1 + w) / (2 * R))
        - ((1 - w) * (1 + 2 * w) / (4 * R))
    ) == 0

    # Flat turn is acausal for w<1.
    checks["flat_turn_sound_speed"] = sp.simplify(
        cs2.subs({s: 2, q: rho}) - (w + 2)
    ) == 0
    checks["flat_turn_W"] = sp.simplify(
        W.subs(q, rho) - (w - 1) * rho
    ) == 0

    # Degenerate w=1 boundary.
    checks["w1_thresholds_meet"] = sp.simplify(
        causal_bound.subs(w, 1) - threshold.subs(w, 1)
    ) == 0
    checks["w1_W_at_x1"] = sp.simplify(W.subs({w: 1, q: rho})) == 0

    checks["all_checks_pass"] = all(
        value for key, value in checks.items() if key != "all_checks_pass" and isinstance(value, bool)
    )
    return checks


def main() -> int:
    result = run_checks()
    ARTIFACT.parent.mkdir(parents=True, exist_ok=True)
    ARTIFACT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
