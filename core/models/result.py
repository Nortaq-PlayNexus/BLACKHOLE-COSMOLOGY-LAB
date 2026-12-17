"""Numerical result containers with JSON-safe metadata."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np


@dataclass
class SimulationResult:
    """A solver result plus diagnostics and event records.

    ``data`` stores one-dimensional arrays indexed by the common ``time``
    array. Arrays are kept outside SQLite and written to CSV/NPZ exports.
    """

    model_id: str
    time: np.ndarray
    data: dict[str, np.ndarray]
    metadata: dict[str, Any] = field(default_factory=dict)
    event_times: dict[str, list[float]] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)
    solver_success: bool = False
    solver_status: int = -1
    solver_message: str = ""

    def __post_init__(self) -> None:
        self.time = np.asarray(self.time, dtype=float)
        for name, values in self.data.items():
            array = np.asarray(values, dtype=float)
            if array.shape != self.time.shape:
                raise ValueError(
                    f"Result array {name!r} has shape {array.shape}; "
                    f"expected {self.time.shape}"
                )
            self.data[name] = array

    @property
    def finite(self) -> bool:
        return bool(
            np.all(np.isfinite(self.time))
            and all(np.all(np.isfinite(values)) for values in self.data.values())
        )

    @property
    def point_count(self) -> int:
        return int(self.time.size)

    def summary(self) -> dict[str, Any]:
        return {
            "model_id": self.model_id,
            "point_count": self.point_count,
            "finite": self.finite,
            "solver_success": self.solver_success,
            "solver_status": self.solver_status,
            "solver_message": self.solver_message,
            "event_times": self.event_times,
            "warnings": list(self.warnings),
        }
