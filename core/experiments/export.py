"""Manifest, numerical-array, report, chart, and checksum exports."""

from __future__ import annotations

import hashlib
import json
import platform
import sys
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
from typing import Any

import numpy as np

from core.experiments.report import generate_report
from core.experiments.runner import ExperimentRun
from core.physics.constants import APPLICATION_NAME, APPLICATION_VERSION


def _software_versions() -> dict[str, str]:
    packages = ("numpy", "scipy", "sympy", "matplotlib", "PySide6", "pyqtgraph")
    values = {"python": platform.python_version(), "platform": platform.platform()}
    for package in packages:
        try:
            values[package] = version(package)
        except PackageNotFoundError:
            values[package] = "not installed"
    return values


def export_experiment(
    run: ExperimentRun,
    *,
    root: str | Path = "data/experiments",
) -> Path:
    """Write a complete reproducibility bundle and return its directory."""

    destination = Path(root) / run.experiment_id
    destination.mkdir(parents=True, exist_ok=True)
    charts = destination / "charts"
    charts.mkdir(exist_ok=True)

    result = run.result
    columns = ["time", *sorted(result.data)]
    matrix = np.column_stack([result.time, *(result.data[name] for name in sorted(result.data))])
    np.savetxt(
        destination / "results.csv",
        matrix,
        delimiter=",",
        header=",".join(columns),
        comments="",
    )
    np.savez_compressed(destination / "results.npz", time=result.time, **result.data)

    report_path = destination / "report.md"
    report_path.write_text(generate_report(run), encoding="utf-8")

    chart_files: list[str] = []
    try:
        from visualisation.charts.plotter import save_standard_charts

        chart_files = [
            path.relative_to(destination).as_posix()
            for path in save_standard_charts(result, charts)
        ]
    except (ImportError, RuntimeError, ValueError) as exc:
        result.warnings.append(f"Chart export unavailable: {type(exc).__name__}: {exc}")

    manifest: dict[str, Any] = {
        "application": APPLICATION_NAME,
        "version": APPLICATION_VERSION,
        "experiment_id": run.experiment_id,
        "experiment_name": run.config.experiment_name,
        "model": str(run.config.model_id),
        "model_version": "1.0.0",
        "equation_source": run.config.source_ids,
        "solver": run.config.solver.to_dict(),
        "time_span": [run.config.t_start, run.config.t_end],
        "output_points": run.config.output_points,
        "initial_conditions": run.config.parameters,
        "parameters": run.config.parameters,
        "random_seed": run.config.random_seed,
        "software_versions": _software_versions(),
        "solver_result": result.summary(),
        "validation": run.validation.to_dict(),
        "warnings": run.warnings,
        "result_files": ["results.csv", "results.npz", "report.md", *chart_files],
    }
    manifest_path = destination / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True, default=str), encoding="utf-8")

    files_to_hash = [destination / item for item in manifest["result_files"] if (destination / item).is_file()]
    files_to_hash.append(manifest_path)
    checksums = "\n".join(
        f"{_sha256(path)}  {path.relative_to(destination).as_posix()}"
        for path in sorted(files_to_hash)
    )
    (destination / "SHA256SUMS.txt").write_text(checksums + "\n", encoding="utf-8")
    return destination


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()
