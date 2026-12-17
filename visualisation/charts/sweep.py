"""Parameter-space sweep plotting without hiding failed combinations."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from core.experiments.sweeps import SweepRecord


def save_sweep_status_plot(
    records: list[SweepRecord],
    *,
    parameter_name: str,
    destination: str | Path,
) -> Path:
    """Plot every sweep row, using color for validation status."""

    if not records:
        raise ValueError("Cannot plot an empty sweep")
    values = [record.parameters[parameter_name] for record in records]
    statuses = sorted({record.validation_status for record in records})
    colors = {status: f"C{index % 10}" for index, status in enumerate(statuses)}
    figure, axis = plt.subplots(figsize=(8, 4.5), dpi=120)
    for status in statuses:
        selected = [
            index for index, record in enumerate(records)
            if record.validation_status == status
        ]
        axis.scatter(
            [values[index] for index in selected],
            [index for index in selected],
            label=status,
            color=colors[status],
        )
    axis.set_xlabel(parameter_name)
    axis.set_ylabel("combination index")
    axis.set_title("Parameter sweep — all attempted combinations")
    axis.legend(fontsize=8)
    figure.tight_layout()
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(path)
    plt.close(figure)
    return path
