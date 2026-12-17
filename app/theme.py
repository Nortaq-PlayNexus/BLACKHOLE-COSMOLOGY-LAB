"""Dark scientific-workstation stylesheet."""

from __future__ import annotations


def stylesheet() -> str:
    return """
    QWidget {
        background: #10151b;
        color: #d8f7ff;
        font-family: "Roboto Mono", "Cascadia Mono", Consolas, monospace;
        font-size: 12px;
    }
    QMainWindow, QFrame#sidebar, QStackedWidget {
        background: #0b1015;
    }
    QLabel#brand {
        color: #00e5ff;
        font-family: "Orbitron", "Bahnschrift", sans-serif;
        font-size: 18px;
        font-weight: 700;
        letter-spacing: 2px;
    }
    QLabel#sectionTitle {
        color: #ecfeff;
        font-family: "Orbitron", "Bahnschrift", sans-serif;
        font-size: 22px;
        font-weight: 700;
    }
    QLabel#muted, QLabel#subtitle {
        color: #7e9aa6;
    }
    QPushButton#navButton {
        color: #8aa8b3;
        background: transparent;
        border: 1px solid transparent;
        border-radius: 5px;
        padding: 10px 8px;
        text-align: left;
    }
    QPushButton#navButton:hover, QPushButton#navButton:checked {
        color: #00e5ff;
        background: #12242b;
        border: 1px solid #0b6874;
    }
    QPushButton#primary {
        color: #001319;
        background: #00e5ff;
        border: 0;
        border-radius: 5px;
        padding: 9px 18px;
        font-weight: 700;
    }
    QPushButton#primary:hover { background: #7df5ff; }
    QPushButton#secondary {
        color: #c9f9ff;
        background: #17252c;
        border: 1px solid #2a6670;
        border-radius: 5px;
        padding: 8px 16px;
    }
    QComboBox, QSpinBox, QDoubleSpinBox, QLineEdit, QTextEdit, QTableWidget {
        color: #d8f7ff;
        background: #111d24;
        border: 1px solid #28505a;
        border-radius: 4px;
        padding: 5px;
    }
    QGroupBox {
        border: 1px solid #203d46;
        border-radius: 6px;
        margin-top: 10px;
        padding-top: 10px;
        color: #00e5ff;
    }
    QGroupBox::title {
        subcontrol-origin: margin;
        left: 12px;
        padding: 0 4px;
    }
    QProgressBar {
        border: 1px solid #28505a;
        border-radius: 4px;
        text-align: center;
    }
    QProgressBar::chunk { background: #00b8d4; }
    QTableWidget { gridline-color: #203d46; }
    QHeaderView::section {
        background: #17252c;
        color: #00e5ff;
        padding: 5px;
        border: 0;
    }
    """
