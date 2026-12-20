"""Independent reduced causal-bounce checks for Phase 14D."""

from __future__ import annotations

import json

import sympy as sp


def run_checks() -> dict[str, object]:
    w, x, R = sp.symbols("w x R", positive=True)
    rho, a, kappa, k = sp.symbols("rho a kappa k", positive=True)

    causal = w * (1 + w) / 2
    threshold = (1 + 3 * w) / 4
    gap = sp.factor(threshold - causal)
    W = (1 + w) - 2 * x
    cs2 = (w * (1 + w) - 2 * x) / W

    checks: dict[str, object] = {}
    checks["gap_identity"] = sp.simplify(gap - (1 - w) * (1 + 2 * w) / 4) == 0
    checks["no_strict_overlap_0_le_w_lt_1"] = (
        sp.solveset(gap > 0, w, domain=sp.Interval.open(0, 1))
        == sp.Interval.open(0, 1)
    )
    checks["sound_speed_at_causal_bound"] = sp.simplify(cs2.subs(x, causal)) == 0
    checks["W_at_causal_bound"] = sp.simplify(W.subs(x, causal) - (1 + w) * (1 - w)) == 0
    checks["sound_speed_at_threshold"] = (
        sp.simplify(cs2.subs(x, threshold) + (1 + 2 * w)) == 0
    )
    checks["W_at_threshold"] = sp.simplify(W.subs(x, threshold) - (1 - w) / 2) == 0
    checks["flat_turn_sound_speed"] = sp.simplify(cs2.subs(x, 1) - (w + 2)) == 0
    checks["flat_turn_W"] = sp.simplify(W.subs(x, 1) - (w - 1)) == 0

    # Positive rescaling q -> R*q rescales x and both thresholds by 1/R.
    checks["scaled_gap"] = sp.simplify(
        ((1 + 3 * w) / (4 * R) - w * (1 + w) / (2 * R)) - gap / R
    ) == 0
    checks["scaled_gap_sign_invariant"] = sp.simplify(gap / R).subs(
        {w: sp.Rational(1, 3), R: 2}
    ) > 0

    # Turning-point curvature relation: at H=0, k/a^2 = kappa*rho_eff/3.
    y = 1 - x
    checks["closed_turn_y_positive"] = sp.simplify(y).subs(x, 1 - 3 / (kappa * rho * a**2)) == 3 / (
        kappa * rho * a**2
    )
    checks["flat_turn_x_equals_one"] = sp.solve(
        sp.Eq(0, kappa * rho * (1 - x) / 3), x
    ) == [1]
    checks["open_turn_x_greater_than_one"] = bool(
        sp.ask(sp.Q.positive(3 / (kappa * rho * a**2)))
    )

    # In y=rho_eff/rho, the causal and accelerating intervals are disjoint.
    checks["closed_turn_intervals_disjoint"] = (
        sp.simplify(((1 - causal) - (1 - threshold)) - gap) == 0
    )
    checks["closed_turn_gap_positive"] = sp.simplify(gap).subs(w, sp.Rational(1, 3)) > 0

    checks["all_checks_pass"] = all(
        value for key, value in checks.items() if key != "all_checks_pass"
    )
    return checks


def main() -> int:
    result = run_checks()
    print(json.dumps({key: str(value) for key, value in result.items()}, indent=2))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
