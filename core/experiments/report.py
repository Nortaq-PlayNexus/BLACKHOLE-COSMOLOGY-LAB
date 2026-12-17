"""Assumption-aware Markdown report generation."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import numpy as np

from core.experiments.runner import ExperimentRun


def _number(value: Any) -> str:
    if value is None:
        return "not available"
    if isinstance(value, (float, int, np.floating, np.integer)):
        return f"{float(value):.8g}"
    return str(value)


def generate_report(run: ExperimentRun) -> str:
    """Generate a report without converting model output into claims."""

    result = run.result
    validation = run.validation
    lines = [
        f"# {run.config.experiment_name}",
        "",
        f"- Experiment ID: `{run.experiment_id}`",
        f"- Generated UTC: `{datetime.now(timezone.utc).isoformat()}`",
        f"- Model: `{run.config.model_id}`",
        f"- Validation status: **{validation.status}**",
        "",
        "## 1. Experiment identification",
        "",
        "This is a reproducible numerical experiment. Values below are outputs "
        "of the selected model and configuration, not measurements of the universe.",
        "",
        "## 2. Research question",
        "",
        _research_question(run),
        "",
        "## 3. Theoretical model",
        "",
        f"The configured model is `{run.config.model_id}`. The model scope and "
        "source-derived equations are recorded in `research/equation_provenance.md`.",
        "",
        "## 4. Scientific assumptions",
        "",
        "- Normalized geometrized units (`G=c=1`) were used.",
        "- Matter, radiation, vacuum, and spin sources follow the configured "
        "component laws.",
        "- A reduced or prototype model is not promoted to a full collapse solution.",
        "",
        "## 5. Equation references",
        "",
        *[f"- `{source_id}`" for source_id in run.config.source_ids],
        "",
        "## 6. Initial conditions and parameters",
        "",
        "```json",
        _json_block(run.config.parameters),
        "```",
        "",
        "## 7. Numerical methods",
        "",
        f"- Solver: `{run.config.solver.method}`",
        f"- Relative tolerance: `{run.config.solver.rtol}`",
        f"- Absolute tolerance: `{run.config.solver.atol}`",
        f"- Maximum step: `{run.config.solver.max_step}`",
        f"- Time interval: `{run.config.t_start}` to `{run.config.t_end}`",
        f"- Stored points: `{result.point_count}`",
        f"- Solver success: `{result.solver_success}`",
        f"- Solver message: `{result.solver_message}`",
        "",
        "## 8. Results",
        "",
        _result_summary(result),
        "",
        "Detected events:",
        "",
        *[
            f"- `{name}`: {', '.join(_number(item) for item in values) or 'none'}"
            for name, values in result.event_times.items()
        ],
        "",
        "## 9. Validation",
        "",
        f"- Overall status: **{validation.status}**",
        f"- Interpretation: {validation.interpretation}",
        "",
        "```json",
        _json_block(validation.to_dict()),
        "```",
        "",
        "## 10. Numerical limitations",
        "",
        "- A solver termination event and a physical singularity are recorded "
        "separately.",
        "- Constraint and conservation residuals are diagnostics, not proofs of "
        "global regularity.",
        "- Refinement sensitivity can change the final classification.",
        "",
        "## 11. Observational comparison",
        "",
        _observational_section(result),
        "",
        "## 12. Interpretation",
        "",
        _interpretation(run),
        "",
        "## 13. Alternative explanations",
        "",
        "A finite scale factor or a bounce event may reflect the selected "
        "effective equations, initial data, normalization, or numerical domain. "
        "It does not uniquely identify a physical black-hole origin.",
        "",
        "## 14. Conclusions",
        "",
        f"The run is classified **{validation.status}** under the specified "
        "numerical tests. No broader physical conclusion is warranted from this "
        "single configuration.",
        "",
        "## 15. Reproduction instructions",
        "",
        "Rerun the exported `manifest.json` with:",
        "",
        "```powershell",
        r".\.venv\Scripts\python.exe main.py --headless --manifest path\to\manifest.json",
        "```",
    ]
    return "\n".join(lines) + "\n"


def _research_question(run: ExperimentRun) -> str:
    name = run.config.experiment_name.lower()
    if "collapse" in name:
        return "Does the selected reduced collapse model reach its scale-factor domain floor?"
    if "bounce" in name:
        return "Does the selected effective spin-fluid model satisfy the simultaneous bounce conditions?"
    if "anisotrop" in name:
        return "How do directional expansion and shear evolve in the sourced Kantowski–Sachs prototype?"
    return "Are the selected normalized background diagnostics comparable to the seeded Planck constraints?"


def _result_summary(result) -> str:
    if not result.data:
        return "No numerical result array was produced."
    lines = [
        f"- Time range: `{_number(result.time[0])}` to `{_number(result.time[-1])}`",
        f"- Finite arrays: `{result.finite}`",
    ]
    for name in ("a", "a_mean", "H", "H_mean", "curvature_proxy", "shear_scalar"):
        if name in result.data:
            values = result.data[name]
            lines.append(
                f"- `{name}` range: `{_number(np.min(values))}` to `{_number(np.max(values))}`"
            )
    return "\n".join(lines)


def _observational_section(result) -> str:
    rows = result.metadata.get("observational_comparison")
    if not rows:
        return "No observational comparison was requested for this experiment."
    return "\n".join(
        f"- `{row['observable']}`: status **{row['status']}** — {row['reason']}"
        for row in rows
    )


def _interpretation(run: ExperimentRun) -> str:
    model_identifier = str(run.config.model_id)
    if "collapse" in model_identifier:
        return (
            "The collapse workflow is a homogeneous reduced prototype. It cannot "
            "establish the behavior of the full Tolman metric or a matched black-hole interior."
        )
    if "kantowski" in model_identifier or "anisotropic" in model_identifier:
        return (
            "The Kantowski–Sachs output tests the sourced prototype equations only. "
            "It does not test a general anisotropic Einstein–Cartan spacetime."
        )
    if "einstein_cartan" in model_identifier:
        return (
            "A detected nonsingular bounce candidate would be conditional on the "
            "source-derived effective spin-fluid approximation and its parameters."
        )
    return "The GR result is a baseline for comparison, not a statement that all GR solutions are singular."


def _json_block(value: Any) -> str:
    import json

    return json.dumps(value, indent=2, sort_keys=True, default=str)
