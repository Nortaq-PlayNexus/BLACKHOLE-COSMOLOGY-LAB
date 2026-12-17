"""PyQtGraph result panel."""

from __future__ import annotations

from PySide6.QtWidgets import QComboBox, QVBoxLayout, QWidget

import pyqtgraph as pg

from core.models.result import SimulationResult


class PlotPanel(QWidget):
    """One independently selectable scientific time-series plot."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.selector = QComboBox()
        self.plot = pg.PlotWidget()
        self.plot.setBackground("#0b1015")
        self.plot.showGrid(x=True, y=True, alpha=0.2)
        self.plot.setLabel("bottom", "time", units="normalized")
        self._result: SimulationResult | None = None
        layout = QVBoxLayout(self)
        layout.addWidget(self.selector)
        layout.addWidget(self.plot, 1)
        self.selector.currentTextChanged.connect(self._redraw)

    def set_result(self, result: SimulationResult) -> None:
        self._result = result
        self.selector.blockSignals(True)
        self.selector.clear()
        self.selector.addItems(sorted(result.data))
        self.selector.blockSignals(False)
        self._redraw(self.selector.currentText())

    def _redraw(self, name: str) -> None:
        self.plot.clear()
        if self._result is None or not name or name not in self._result.data:
            return
        self.plot.plot(
            self._result.time,
            self._result.data[name],
            pen=pg.mkPen("#00e5ff", width=2),
        )
        self.plot.setLabel("left", name)
