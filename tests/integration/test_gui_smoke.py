from __future__ import annotations

import os

import pytest


@pytest.mark.integration
def test_pyside6_window_constructs_offscreen(monkeypatch) -> None:
    monkeypatch.setenv("QT_QPA_PLATFORM", "offscreen")
    from PySide6.QtWidgets import QApplication

    from app.main_window import MainWindow

    application = QApplication.instance() or QApplication([])
    window = MainWindow()
    window.show()
    application.processEvents()
    assert window.windowTitle().startswith("BLACKHOLE COSMOLOGY LAB")
    assert window.pages.count() == 12
    window.close()
