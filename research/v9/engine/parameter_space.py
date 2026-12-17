"""Phase 9 parameter-space engine.

This is a mathematical inequality engine, not a collapse solver.  It evaluates
the explicitly reduced spin-fluid inequalities derived in Phase 9 and writes a
machine-readable table plus a self-contained SVG diagram.

No module from an earlier research phase is imported.
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any, Iterable

PHASE9_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = PHASE9_ROOT / "artifacts"

FLOAT_TOLERANCE = 1.0e-12


def causal_bound(w: float) -> float:
    """Return the reduced-matter sound-speed reality bound x_C(w)."""

    return w * (1.0 + w) / 2.0


def bounce_threshold(w: float) -> float:
    """Return the positive-acceleration threshold x_A(w).

    This is a necessary condition at a turning point, not a sufficient
    condition for a regular bounce.
    """

    return (1.0 + 3.0 * w) / 4.0


def threshold_gap(w: float) -> float:
    """Return x_A(w)-x_C(w) exactly as a factored expression."""

    return (1.0 - w) * (1.0 + 2.0 * w) / 4.0


def w_over_rho(w: float, x: float) -> float:
    """Return (rho_eff+p_eff)/rho for q=x*rho."""

    return (1.0 + w) - 2.0 * x


def sound_speed_squared(w: float, x: float) -> float | None:
    """Return c_s^2 for the selected Weyssenhoff reduced block.

    ``None`` is returned at the degenerate locus W=0, where the time matrix is
    singular and the acoustic speed is not defined.
    """

    denominator = w_over_rho(w, x)
    if abs(denominator) <= FLOAT_TOLERANCE:
        return None
    return (w * (1.0 + w) - 2.0 * x) / denominator


def dirac_sound_speed_squared(w: float, x_dirac: float) -> float:
    """Return the reduced Dirac-branch speed for q_D=x_D*rho."""

    return w + 2.0 * x_dirac


def dirac_acceleration_coefficient(w: float, x_dirac: float) -> float:
    """Return the coefficient in a''/a=-(kappa/6)*rho*coefficient."""

    return (1.0 + 3.0 * w) + 2.0 * x_dirac


def classify(w: float, x: float) -> dict[str, Any]:
    """Classify one point of the (w,x) plane and list energy-condition flags."""

    W = w_over_rho(w, x)
    cs2 = sound_speed_squared(w, x)
    wec = 1.0 - x >= -FLOAT_TOLERANCE
    nec = W >= -FLOAT_TOLERANCE
    sec = (1.0 + 3.0 * w) - 4.0 * x >= -FLOAT_TOLERANCE
    dec = wec and nec if 0.0 <= w <= 1.0 else False

    if x < -FLOAT_TOLERANCE:
        region = "negative_spin_unphysical"
    elif abs(W) <= FLOAT_TOLERANCE:
        region = "principal_symbol_degenerate"
    elif W > 0.0 and cs2 is not None and cs2 < -FLOAT_TOLERANCE:
        region = "gradient_instability"
    elif W > 0.0 and cs2 is not None and cs2 <= 1.0 + FLOAT_TOLERANCE:
        region = "causal"
    elif W > 0.0 and cs2 is not None:
        region = "superluminal"
    elif W < 0.0 and cs2 is not None and cs2 > 1.0 + FLOAT_TOLERANCE:
        region = "ghost_acausal"
    elif W < 0.0 and cs2 is not None and 0.0 <= cs2 <= 1.0 + FLOAT_TOLERANCE:
        region = "causal_but_ghost"
    else:
        region = "other"

    return {
        "w": w,
        "x": x,
        "W_over_rho": W,
        "sound_speed_squared": cs2,
        "region": region,
        "positive_acceleration": x > bounce_threshold(w) + FLOAT_TOLERANCE,
        "within_causal_bound": x <= causal_bound(w) + FLOAT_TOLERANCE and W > 0.0,
        "energy_conditions": {
            "weak": wec,
            "null": nec,
            "strong": sec,
            "dominant": dec,
        },
    }


def scan(
    w_values: Iterable[float],
    x_values: Iterable[float],
) -> list[dict[str, Any]]:
    """Evaluate the classification on a Cartesian grid."""

    return [classify(w, x) for w in w_values for x in x_values]


def eos_table() -> list[dict[str, Any]]:
    """Compare the causal bound and bounce threshold across equations of state."""

    rows: list[dict[str, Any]] = []
    labels = (
        (0.0, "dust"),
        (1.0 / 3.0, "radiation"),
        (0.5, "soft matter"),
        (2.0 / 3.0, "stiff-ish matter"),
        (1.0, "stiff matter"),
    )
    for w, label in labels:
        bound = causal_bound(w)
        threshold = bounce_threshold(w)
        gap = threshold_gap(w)
        cs2_threshold = None if abs(w - 1.0) < FLOAT_TOLERANCE else -(1.0 + 2.0 * w)
        rows.append(
            {
                "w": w,
                "label": label,
                "causal_bound_x": bound,
                "bounce_threshold_x": threshold,
                "gap_threshold_minus_bound": gap,
                "strict_overlap_possible": gap > FLOAT_TOLERANCE,
                "boundary_meeting": abs(gap) <= FLOAT_TOLERANCE,
                "sound_speed_squared_at_threshold": cs2_threshold,
                "W_over_rho_at_threshold": (1.0 - w) / 2.0,
                "energy_conditions_at_threshold": {
                    "strong_equality": True,
                    "null": (1.0 - w) / 2.0 > 0.0,
                    "weak": 3.0 * (1.0 - w) / 4.0 > 0.0,
                },
                "contraction_scaling_exponent_for_x": -3.0 * (1.0 - w),
                "interpretation": (
                    "no x satisfies both the causal bound and positive acceleration"
                    if gap > FLOAT_TOLERANCE
                    else "bounds meet only at the degenerate W=0 boundary"
                ),
            }
        )
    return rows


def dirac_table() -> list[dict[str, Any]]:
    """Record the separate Dirac-spinor branch without mixing coefficients."""

    rows: list[dict[str, Any]] = []
    for w in (0.0, 1.0 / 3.0, 0.5, 1.0, -0.5):
        if w >= 0.0:
            causal_lower = 0.0
            causal_upper = (1.0 - w) / 2.0
        else:
            causal_lower = -w / 2.0
            causal_upper = (1.0 - w) / 2.0
        acceleration_upper = -(1.0 + 3.0 * w) / 2.0
        lower = causal_lower
        window_exists = acceleration_upper > lower + FLOAT_TOLERANCE
        rows.append(
            {
                "w": w,
                "causal_interval_x_D": [causal_lower, causal_upper],
                "positive_acceleration_requires_x_D_less_than": acceleration_upper,
                "causal_positive_acceleration_window": (
                    [lower, acceleration_upper] if window_exists else None
                ),
                "positive_acceleration_window_exists": window_exists,
                "regular_bounce_possible": False,
                "exotic_window_only": window_exists and w < 0.0,
                "acceleration_coefficient_at_x_D_0": 1.0 + 3.0 * w,
                "interpretation": (
                    "no positive acceleration for nonnegative w"
                    if w >= 0.0
                    else (
                        "exotic algebraic acceleration window; no thermodynamic closure or regular turn derived"
                        if window_exists
                        else "no causal positive-acceleration window"
                    )
                ),
            }
        )
    return rows


def closed_turn_table() -> list[dict[str, Any]]:
    """Check closed-FLRW turning points using y=rho_eff/rho=3/(kappa*rho*a^2)."""

    rows: list[dict[str, Any]] = []
    for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 1.0):
        y_causal_min = 1.0 - w * (1.0 + w) / 2.0
        y_bounce_max = 1.0 - bounce_threshold(w)
        overlap = (
            y_causal_min < y_bounce_max - FLOAT_TOLERANCE
            and y_causal_min <= 1.0 + FLOAT_TOLERANCE
            and y_bounce_max >= 0.0
        )
        rows.append(
            {
                "w": w,
                "y_causal_min": y_causal_min,
                "y_bounce_max": y_bounce_max,
                "y_range_from_nonnegative_q": [0.0, 1.0],
                "overlap_possible": overlap,
                "gap_y_bounce_max_minus_causal_min": y_bounce_max - y_causal_min,
                "interpretation": (
                    "closed curvature does not remove the incompatibility"
                    if not overlap
                    else "algebraic overlap; inspect energy conditions separately"
                ),
            }
        )
    return rows


def contraction_scaling() -> dict[str, Any]:
    """Record x(a) along the selected no-production closure."""

    return {
        "raw_density_scaling": "rho proportional to a^(-3*(1+w))",
        "spin_correction_scaling": "q proportional to a^(-6)",
        "ratio_scaling": "x=q/rho proportional to a^(-3*(1-w))",
        "logarithmic_derivative": "d ln x / d ln a = -3*(1-w)",
        "during_contraction": {
            "0<=w<1": "x increases as a decreases",
            "w=1": "x is constant",
            "w>1": "x decreases as a decreases",
        },
        "radiation_example": "x(a)=x0*(a0/a)^2",
        "consequence_for_0<=w<1": (
            "a trajectory beginning in the causal domain must leave it before "
            "reaching the positive-acceleration threshold"
        ),
    }


def parameter_grid() -> dict[str, Any]:
    """Return the complete machine-readable parameter-space analysis."""

    w_grid = [i / 50.0 for i in range(0, 51)]
    x_grid = [i / 100.0 for i in range(0, 121)]
    rows = scan(w_grid, x_grid)
    regions: dict[str, int] = {}
    for row in rows:
        regions[row["region"]] = regions.get(row["region"], 0) + 1
    region_codes = {
        "causal": "C",
        "gradient_instability": "G",
        "principal_symbol_degenerate": "D",
        "ghost_acausal": "A",
        "causal_but_ghost": "H",
        "negative_spin_unphysical": "N",
        "superluminal": "S",
        "other": "?",
    }
    region_map = [
        {
            "w": w,
            "codes": "".join(
                region_codes[classify(w, x)["region"]] for x in x_grid
            ),
        }
        for w in w_grid
    ]
    representative_rows = [
        classify(w, x)
        for w in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 1.0)
        for x in (0.0, 1.0 / 9.0, 2.0 / 9.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 1.0, 1.2)
    ]
    return {
        "model": "V9-SELECTED-WEYSSENHOFF-REDUCED",
        "definitions": {
            "x": "q/rho",
            "W_over_rho": "(1+w)-2*x",
            "sound_speed_squared": "(w*(1+w)-2*x)/((1+w)-2*x)",
            "causal_bound": "x <= w*(1+w)/2 with W>0",
            "bounce_threshold": "x > (1+3*w)/4",
        },
        "grid": {"w_min": 0.0, "w_max": 1.0, "w_count": len(w_grid), "x_min": 0.0, "x_max": 1.2, "x_count": len(x_grid)},
        "region_code_key": {code: region for region, code in region_codes.items()},
        "region_counts": regions,
        "region_map": region_map,
        "representative_rows": representative_rows,
        "eos_table": eos_table(),
        "dirac_table": dirac_table(),
        "closed_turn_table": closed_turn_table(),
        "contraction_scaling": contraction_scaling(),
        "summary": {
            "strict_overlap_for_0<=w<1": False,
            "radiation_causal_bound": causal_bound(1.0 / 3.0),
            "radiation_bounce_threshold": bounce_threshold(1.0 / 3.0),
            "radiation_gap": threshold_gap(1.0 / 3.0),
            "radiation_sound_speed_squared_at_threshold": -(1.0 + 2.0 / 3.0),
            "w_equals_1_status": "bounds meet only at the degenerate W=0 boundary",
            "causal_condition_is_energy_condition": False,
            "causal_condition_origin": "reduced matter principal symbol: real and subluminal characteristic speeds",
            "dirac_regular_bounce_for_nonnegative_w": False,
            "kinetic_spin_hydrodynamics": "BLOCKED: no selected closed causal constitutive model",
            "anisotropic_effective_matter": "CONDITIONAL: can evade only by introducing underived new fields",
        },
    }


def _svg_text(x: float, y: float, text: str, size: int = 13, anchor: str = "start", weight: str = "normal") -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="Segoe UI, Arial, sans-serif" '
        f'font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{html.escape(text)}</text>'
    )


def _svg_line(x1: float, y1: float, x2: float, y2: float, color: str, width: float = 1.5, dash: str | None = None) -> str:
    dash_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{width}"{dash_attr}/>'
    )


def _svg_rect(x: float, y: float, width: float, height: float, fill: str, opacity: float = 1.0) -> str:
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" '
        f'fill="{fill}" opacity="{opacity}"/>'
    )


def render_svg() -> str:
    """Render a dependency-free two-panel parameter-space diagram."""

    width, height = 960, 560
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        _svg_text(width / 2, 30, "Phase 9 parameter space: causal bound versus bounce threshold", 20, "middle", "bold"),
        _svg_text(width / 2, 52, "Selected Weyssenhoff reduced matter block; no collapse solver", 13, "middle"),
    ]

    # Panel A: w on the vertical axis, x on the horizontal axis.
    left, top, plot_w, plot_h = 90.0, 100.0, 470.0, 380.0
    x_max, w_max = 0.8, 1.0

    def px(x: float) -> float:
        return left + plot_w * x / x_max

    def py(w: float) -> float:
        return top + plot_h * (1.0 - w / w_max)

    parts.append(_svg_rect(left, top, plot_w, plot_h, "#fbfbfd"))
    for i in range(5):
        xv = x_max * i / 4
        parts.append(_svg_line(px(xv), top, px(xv), top + plot_h, "#d9d9e3", 1))
        parts.append(_svg_text(px(xv), top + plot_h + 18, f"{xv:.2f}", 11, "middle"))
    for i in range(6):
        wv = w_max * i / 5
        parts.append(_svg_line(left, py(wv), left + plot_w, py(wv), "#d9d9e3", 1))
        parts.append(_svg_text(left - 10, py(wv) + 4, f"{wv:.1f}", 11, "end"))
    parts.append(_svg_line(left, top + plot_h, left + plot_w, top + plot_h, "#333333", 1.5))
    parts.append(_svg_line(left, top, left, top + plot_h, "#333333", 1.5))
    parts.append(_svg_text(left + plot_w / 2, top + plot_h + 42, "x = q / rho", 13, "middle"))
    parts.append(
        f'<text x="22" y="{top + plot_h / 2:.1f}" font-family="Segoe UI, Arial, sans-serif" '
        f'font-size="13" text-anchor="middle" transform="rotate(-90 22 {top + plot_h / 2:.1f})">w = p / rho</text>'
    )

    # Shade the gap between the causal curve and the bounce curve.
    gap_points: list[str] = []
    steps = 120
    for i in range(steps + 1):
        wv = i / steps
        gap_points.append(f"{px(causal_bound(wv)):.1f},{py(wv):.1f}")
    for i in range(steps, -1, -1):
        wv = i / steps
        gap_points.append(f"{px(bounce_threshold(wv)):.1f},{py(wv):.1f}")
    parts.append(
        f'<polygon points="{" ".join(gap_points)}" fill="#f4a6a6" opacity="0.45"/>'
    )

    for wv in (0.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 1.0):
        parts.append(_svg_line(px(causal_bound(wv)), py(wv), px(bounce_threshold(wv)), py(wv), "#b03a3a", 2, "4 4"))
    causal_points = " ".join(f"{px(causal_bound(i / 100)):.1f},{py(i / 100):.1f}" for i in range(101))
    bounce_points = " ".join(f"{px(bounce_threshold(i / 100)):.1f},{py(i / 100):.1f}" for i in range(101))
    parts.append(f'<polyline points="{causal_points}" fill="none" stroke="#1b7f4b" stroke-width="3"/>')
    parts.append(f'<polyline points="{bounce_points}" fill="none" stroke="#c0392b" stroke-width="3"/>')
    parts.append(_svg_text(px(causal_bound(0.72)), py(0.72) - 10, "causal bound", 12, "start", "bold"))
    parts.append(_svg_text(px(bounce_threshold(0.12)), py(0.12) + 18, "positive acceleration", 12, "start", "bold"))
    parts.append(_svg_text(px(0.02), py(0.88), "shaded: no common point", 12, "start"))

    # Panel B: radiation slice.
    left2, top2, bar_w, bar_h = 90.0, 505.0, 800.0, 30.0
    x2_max = 1.2

    def px2(x: float) -> float:
        return left2 + bar_w * x / x2_max

    parts.append(_svg_text(left2, top2 - 12, "Radiation slice w = 1/3", 14, "start", "bold"))
    segments = [
        (0.0, causal_bound(1.0 / 3.0), "#9fd8b4", "causal"),
        (causal_bound(1.0 / 3.0), bounce_threshold(1.0 / 3.0), "#f2c14e", "c_s^2 < 0"),
        (bounce_threshold(1.0 / 3.0), 2.0 / 3.0, "#e08a3c", "bounce region"),
        (2.0 / 3.0, 1.0, "#d96b6b", "W < 0"),
        (1.0, 1.2, "#bdbdbd", "WEC violation"),
    ]
    for x0, x1, color, label in segments:
        parts.append(_svg_rect(px2(x0), top2, px2(x1) - px2(x0), bar_h, color))
        parts.append(_svg_text((px2(x0) + px2(x1)) / 2, top2 + bar_h + 17, label, 11, "middle"))
    for xv, label in ((2.0 / 9.0, "2/9"), (0.5, "1/2"), (2.0 / 3.0, "2/3"), (1.0, "1")):
        parts.append(_svg_line(px2(xv), top2 - 5, px2(xv), top2 + bar_h + 5, "#222222", 1.2, "3 3"))
        parts.append(_svg_text(px2(xv), top2 - 8, label, 11, "middle"))
    parts.append(_svg_text(px2(1.0 / 3.0), top2 + bar_h + 42, "x = q / rho", 12, "middle"))
    parts.append(_svg_text(left2, top2 + bar_h + 42, "Positive acceleration first appears at x > 1/2, after the causal bound x <= 2/9.", 12, "start"))

    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def write_outputs(output_dir: Path) -> dict[str, Any]:
    """Write JSON and SVG outputs and return the summary."""

    output_dir.mkdir(parents=True, exist_ok=True)
    grid = parameter_grid()
    (output_dir / "parameter_space.json").write_text(
        json.dumps(grid, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (output_dir / "parameter_space.svg").write_text(render_svg(), encoding="utf-8")
    return grid["summary"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="directory for parameter_space.json and parameter_space.svg",
    )
    args = parser.parse_args()
    summary = write_outputs(args.output_dir.resolve())
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
