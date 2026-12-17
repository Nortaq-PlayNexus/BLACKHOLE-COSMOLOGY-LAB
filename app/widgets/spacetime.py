"""Explicitly illustrative, non-photographic spacetime diagram."""

from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QBrush, QColor, QPainter, QPen
from PySide6.QtWidgets import QWidget


class SpacetimeIllustration(QWidget):
    """Draw a labelled schematic rather than implying literal spacetime data."""

    def paintEvent(self, _event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), QColor("#0b1015"))
        width = self.width()
        height = self.height()
        center_x = width // 2
        center_y = height // 2
        painter.setPen(QPen(QColor("#00e5ff"), 1))
        for index in range(9):
            radius = 22 + index * 17
            painter.drawEllipse(QRectF(center_x - radius, center_y - radius, 2 * radius, 2 * radius))
        painter.setBrush(QBrush(QColor("#081f2b")))
        painter.setPen(QPen(QColor("#ff5c8a"), 2))
        painter.drawEllipse(QRectF(center_x - 35, center_y - 35, 70, 70))
        painter.setPen(QPen(QColor("#d8f7ff"), 1))
        painter.drawText(12, 22, "ILLUSTRATIVE COORDINATE SCHEMATIC")
        painter.drawText(12, 42, "NOT A PHOTOGRAPH OF SPACETIME")
        painter.drawText(12, height - 16, "cyan: grid / magenta: configured central diagnostic")
        painter.end()
