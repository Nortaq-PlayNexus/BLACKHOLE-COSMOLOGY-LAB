"""Threaded simulation worker so the Qt event loop remains responsive."""

from __future__ import annotations

from PySide6.QtCore import QThread, Signal

from core.experiments.runner import ExperimentRun, run_experiment
from core.models.config import ExperimentConfig


class SimulationWorker(QThread):
    """Run a configured experiment outside the GUI thread."""

    completed = Signal(object)
    failed = Signal(str)

    def __init__(self, config: ExperimentConfig, parent=None):
        super().__init__(parent)
        self.config = config

    def run(self) -> None:
        try:
            result: ExperimentRun = run_experiment(self.config, run_convergence=True)
        except Exception as exc:  # GUI boundary: convert to a visible failure
            self.failed.emit(f"{type(exc).__name__}: {exc}")
            return
        self.completed.emit(result)
