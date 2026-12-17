"""Headless-safe chart export for numerical result arrays."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from core.models.result import SimulationResult


PLOTS = (
    ("a", "Scale factor", "scale_factor_vs_time.png"),
    ("a_mean", "Mean scale factor", "mean_scale_factor_vs_time.png"),
    ("H", "Hubble parameter", "hubble_vs_time.png"),
    ("H_mean", "Mean Hubble parameter", "mean_hubble_vs_time.png"),
    ("H_X", "Directional Hubble rate X", "directional_H_X_vs_time.png"),
    ("H_Y", "Directional Hubble rate Y", "directional_H_Y_vs_time.png"),
    ("rho_eff", "Effective density", "effective_density_vs_time.png"),
    ("p_eff", "Effective pressure", "effective_pressure_vs_time.png"),
    ("curvature_proxy", "Curvature proxy", "curvature_vs_time.png"),
    ("shear_scalar", "Shear scalar", "shear_vs_time.png"),
    ("spin_correction", "Spin-density contribution", "spin_correction_vs_time.png"),
    ("constraint_residual", "Constraint residual", "constraint_residual_vs_time.png"),
    ("continuity_residual", "Continuity residual", "continuity_residual_vs_time.png"),
)


def save_standard_charts(result: SimulationResult, destination: str | Path) -> list[Path]:
    destination_path = Path(destination)
    destination_path.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    for data_name, title, filename in PLOTS:
        if data_name not in result.data:
            continue
        figure, axis = plt.subplots(figsize=(8, 4.5), dpi=120)
        axis.plot(result.time, result.data[data_name], color="#00e5ff", linewidth=1.2)
        axis.set_title(title)
        axis.set_xlabel("time (normalized)")
        axis.grid(True, alpha=0.25)
        figure.tight_layout()
        path = destination_path / filename
        figure.savefig(path)
        plt.close(figure)
        paths.append(path)
    return paths
