"""Main PySide6 workstation window."""

from __future__ import annotations

import json
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFormLayout,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QStackedWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from app.navigation import NAVIGATION_ITEMS
from app.theme import stylesheet
from app.widgets.plot_panel import PlotPanel
from app.widgets.spacetime import SpacetimeIllustration
from core.experiments.defaults import default_experiment_config
from core.experiments.export import export_experiment
from core.experiments.runner import ExperimentRun
from core.physics.constants import APPLICATION_NAME, APPLICATION_VERSION
from database.repository import ExperimentRepository


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class MainWindow(QMainWindow):
    """Dark scientific desktop application with explicit empty-state values."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APPLICATION_NAME} {APPLICATION_VERSION}")
        self.resize(1480, 920)
        self.setStyleSheet(stylesheet())
        self.repository = ExperimentRepository(PROJECT_ROOT / "data/database/lab.sqlite3")
        self._seed_sources()
        self.worker = None
        self.latest_run: ExperimentRun | None = None
        self._build_ui()

    def _seed_sources(self) -> None:
        source_file = PROJECT_ROOT / "research/sources/library.json"
        self.repository.seed_sources(json.loads(source_file.read_text(encoding="utf-8")))

    def _build_ui(self) -> None:
        root = QWidget()
        root_layout = QHBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(250)
        sidebar_layout = QVBoxLayout(sidebar)
        brand = QLabel("BLACKHOLE\nCOSMOLOGY LAB")
        brand.setObjectName("brand")
        sidebar_layout.addWidget(brand)
        sidebar_layout.addWidget(QLabel("SCIENTIFIC WORKSTATION", objectName="muted"))
        sidebar_layout.addSpacing(12)
        self.nav_buttons: list[QPushButton] = []
        for index, item in enumerate(NAVIGATION_ITEMS):
            button = QPushButton(f"{index + 1:02d}  {item}")
            button.setObjectName("navButton")
            button.setCheckable(True)
            button.clicked.connect(lambda _checked=False, i=index: self._select_page(i))
            self.nav_buttons.append(button)
            sidebar_layout.addWidget(button)
        sidebar_layout.addStretch(1)
        sidebar_layout.addWidget(QLabel("LOCAL ONLY • NO REMOTE PUSH", objectName="muted"))
        root_layout.addWidget(sidebar)
        self.pages = QStackedWidget()
        self._create_pages()
        root_layout.addWidget(self.pages, 1)
        self.setCentralWidget(root)
        self._select_page(0)

    def _create_pages(self) -> None:
        self.pages.addWidget(self._overview_page())
        self.pages.addWidget(self._simulation_page())
        information_pages = (
            ("Gravitational Collapse", "EXP-01: reduced homogeneous collapse; full Tolman solution is not implemented."),
            ("Einstein–Cartan Bounce", "EXP-02: source-derived effective spin-fluid background equations."),
            ("Anisotropic Universe", "EXP-03: sourced Kantowski–Sachs research prototype; particle production disabled."),
            ("Observational Comparison", "EXP-04: normalized background comparison; CMB spectra are NOT IMPLEMENTED."),
            ("Parameter Explorer", "Deterministic sweeps report successful, failed, and invalid configurations."),
            ("Validation Centre", "Constraint, continuity, dimensional, boundary, and convergence diagnostics."),
            ("Experiment History", "SQLite metadata and result-file references; no uncontrolled array blobs."),
            ("Scientific Library", "Searchable catalogue of the verified source records."),
            ("Export Centre", "Manifests, CSV, NPZ, reports, charts, and SHA-256 checksums."),
            ("Application Settings", "Solver and display policy. Scientific defaults are never silently changed."),
        )
        for title, description in information_pages:
            if title == "Parameter Explorer":
                self.pages.addWidget(self._parameter_page(title, description))
            elif title == "Validation Centre":
                self.pages.addWidget(self._validation_page(title, description))
            elif title == "Experiment History":
                self.pages.addWidget(self._history_page(title, description))
            elif title == "Scientific Library":
                self.pages.addWidget(self._library_page(title, description))
            elif title == "Export Centre":
                self.pages.addWidget(self._export_page(title, description))
            else:
                self.pages.addWidget(self._information_page(title, description))

    def _base_page(self, title: str, subtitle: str) -> tuple[QWidget, QVBoxLayout]:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(28, 24, 28, 24)
        heading = QLabel(title)
        heading.setObjectName("sectionTitle")
        layout.addWidget(heading)
        sub = QLabel(subtitle)
        sub.setObjectName("subtitle")
        sub.setWordWrap(True)
        layout.addWidget(sub)
        layout.addSpacing(14)
        return page, layout

    def _overview_page(self) -> QWidget:
        page, layout = self._base_page(
            "Research Overview",
            "A reproducible environment for testing mathematical models without manufacturing findings.",
        )
        grid = QGridLayout()
        cards = (
            ("CURRENT MODEL", "No experiment selected"),
            ("SOLVER STATUS", "IDLE"),
            ("NUMERICAL STABILITY", "No result loaded"),
            ("LATEST VALIDATION", "No result loaded"),
        )
        for index, (label, value) in enumerate(cards):
            box = QFrame()
            box.setFrameShape(QFrame.Shape.StyledPanel)
            box_layout = QVBoxLayout(box)
            box_layout.addWidget(QLabel(label, objectName="muted"))
            box_layout.addWidget(QLabel(value, objectName="sectionTitle"))
            grid.addWidget(box, 0, index)
        layout.addLayout(grid)
        notice = QTextEdit()
        notice.setReadOnly(True)
        notice.setPlainText(
            "No fabricated live scientific values are displayed.\n\n"
            "Use Simulation Control to run one of the four research experiments. "
            "Every output is tagged with its model, source IDs, solver settings, "
            "validation status, limitations, and reproducibility manifest."
        )
        layout.addWidget(notice, 1)
        illustration = SpacetimeIllustration()
        illustration.setMinimumHeight(180)
        layout.addWidget(illustration)
        return page

    def _simulation_page(self) -> QWidget:
        page, layout = self._base_page(
            "Simulation Control",
            "Long-running integrations run in a QThread. Solver methods are never silently switched.",
        )
        controls = QFrame()
        controls_layout = QFormLayout(controls)
        self.experiment_combo = QComboBox()
        self.experiment_combo.addItem("EXP-01  GR gravitational collapse", "gr_collapse")
        self.experiment_combo.addItem("EXP-02  Einstein–Cartan bounce", "ec_bounce")
        self.experiment_combo.addItem("EXP-03  Anisotropy and isotropisation", "anisotropy")
        self.experiment_combo.addItem("EXP-04  Observational compatibility", "observational")
        controls_layout.addRow("Experiment", self.experiment_combo)
        self.solver_combo = QComboBox()
        self.solver_combo.addItems(["DOP853", "RK45", "Radau", "BDF"])
        controls_layout.addRow("Solver method", self.solver_combo)
        self.particle_checkbox = QCheckBox("Enable particle production (NOT IMPLEMENTED)")
        self.particle_checkbox.setEnabled(False)
        controls_layout.addRow("Anisotropy switch", self.particle_checkbox)
        actions = QHBoxLayout()
        run_button = QPushButton("RUN EXPERIMENT")
        run_button.setObjectName("primary")
        run_button.clicked.connect(self._start_simulation)
        actions.addWidget(run_button)
        reset_button = QPushButton("RESET")
        reset_button.setObjectName("secondary")
        reset_button.clicked.connect(self._reset_simulation)
        actions.addWidget(reset_button)
        controls_layout.addRow("", actions)
        layout.addWidget(controls)
        self.simulation_status = QLabel("IDLE — no result loaded")
        self.simulation_status.setObjectName("subtitle")
        layout.addWidget(self.simulation_status)
        self.plot_panel = PlotPanel()
        layout.addWidget(self.plot_panel, 1)
        return page

    def _information_page(self, title: str, description: str) -> QWidget:
        page, layout = self._base_page(title, description)
        text = QTextEdit()
        text.setReadOnly(True)
        text.setPlainText(
            f"{title.upper()}\n\n{description}\n\n"
            "This release exposes the extension point and records an explicit "
            "limitation rather than substituting an unsupported equation."
        )
        layout.addWidget(text, 1)
        return page

    def _parameter_page(self, title: str, description: str) -> QWidget:
        page, layout = self._base_page(title, description)
        from core.experiments.parameters import default_parameter_specs

        table = QTableWidget(0, 5)
        table.setHorizontalHeaderLabels(["Name", "Units", "Default", "Permitted range", "Source"])
        for spec in default_parameter_specs():
            row = table.rowCount()
            table.insertRow(row)
            values = (
                spec.name,
                spec.units,
                str(spec.default),
                f"[{spec.permitted_min}, {spec.permitted_max}]",
                spec.source,
            )
            for column, value in enumerate(values):
                table.setItem(row, column, QTableWidgetItem(value))
        table.resizeColumnsToContents()
        layout.addWidget(table, 1)
        note = QLabel(
            "Batch execution is available through core.experiments.sweeps. "
            "Every Cartesian combination is retained in the sweep report; no "
            "favorable subset is selected."
        )
        note.setWordWrap(True)
        note.setObjectName("muted")
        layout.addWidget(note)
        return page

    def _validation_page(self, title: str, description: str) -> QWidget:
        page, layout = self._base_page(title, description)
        self.validation_text = QTextEdit()
        self.validation_text.setReadOnly(True)
        self.validation_text.setPlainText("No validation result loaded.")
        layout.addWidget(self.validation_text, 1)
        return page

    def _history_page(self, title: str, description: str) -> QWidget:
        page, layout = self._base_page(title, description)
        refresh = QPushButton("REFRESH HISTORY")
        refresh.setObjectName("secondary")
        refresh.clicked.connect(self._refresh_history)
        layout.addWidget(refresh, 0, Qt.AlignmentFlag.AlignLeft)
        self.history_table = QTableWidget(0, 5)
        self.history_table.setHorizontalHeaderLabels(
            ["Experiment ID", "Name", "Created UTC", "Model", "Status"]
        )
        layout.addWidget(self.history_table, 1)
        self._refresh_history()
        return page

    def _library_page(self, title: str, description: str) -> QWidget:
        page, layout = self._base_page(title, description)
        search_row = QHBoxLayout()
        self.source_search = QLineEdit()
        self.source_search.setPlaceholderText("Search title, author, or equation reference")
        self.source_search.textChanged.connect(self._refresh_sources)
        search_row.addWidget(self.source_search)
        layout.addLayout(search_row)
        self.source_table = QTableWidget(0, 4)
        self.source_table.setHorizontalHeaderLabels(
            ["Title", "Year", "Venue", "Peer-review status"]
        )
        layout.addWidget(self.source_table, 1)
        self._refresh_sources("")
        return page

    def _export_page(self, title: str, description: str) -> QWidget:
        page, layout = self._base_page(title, description)
        self.export_text = QTextEdit()
        self.export_text.setReadOnly(True)
        self.export_text.setPlainText(
            "No experiment has been exported in this session.\n\n"
            "Completed runs create manifest.json, results.csv, results.npz, "
            "report.md, charts, and SHA256SUMS.txt."
        )
        layout.addWidget(self.export_text, 1)
        return page

    def _refresh_history(self) -> None:
        if not hasattr(self, "history_table"):
            return
        records = self.repository.list_experiments()
        self.history_table.setRowCount(0)
        for record in records:
            row = self.history_table.rowCount()
            self.history_table.insertRow(row)
            for column, value in enumerate(
                (
                    record.experiment_id,
                    record.name,
                    record.created_at,
                    record.model_identifier,
                    record.status,
                )
            ):
                self.history_table.setItem(row, column, QTableWidgetItem(str(value)))

    def _refresh_sources(self, query: str) -> None:
        if not hasattr(self, "source_table"):
            return
        records = self.repository.search_sources(query)
        self.source_table.setRowCount(0)
        for record in records:
            row = self.source_table.rowCount()
            self.source_table.insertRow(row)
            for column, value in enumerate(
                (
                    record["title"],
                    record["publication_year"] or "n/a",
                    record["venue"],
                    record["peer_review_status"],
                )
            ):
                self.source_table.setItem(row, column, QTableWidgetItem(str(value)))

    def _select_page(self, index: int) -> None:
        self.pages.setCurrentIndex(index)
        for position, button in enumerate(self.nav_buttons):
            button.setChecked(position == index)

    def _start_simulation(self) -> None:
        if self.worker is not None and self.worker.isRunning():
            return
        experiment = self.experiment_combo.currentData()
        config = default_experiment_config(experiment)
        config.solver.method = self.solver_combo.currentText()
        self.simulation_status.setText("RUNNING — numerical integration in worker thread")
        from app.workers import SimulationWorker

        self.worker = SimulationWorker(config, self)
        self.worker.completed.connect(self._simulation_completed)
        self.worker.failed.connect(self._simulation_failed)
        self.worker.start()

    def _simulation_completed(self, run: ExperimentRun) -> None:
        self.latest_run = run
        export_directory = export_experiment(run, root=PROJECT_ROOT / "data/experiments")
        self.repository.save_experiment(run, export_directory=export_directory)
        self.plot_panel.set_result(run.result)
        self.validation_text.setPlainText(
            json.dumps(run.validation.to_dict(), indent=2, default=str)
        )
        self.export_text.setPlainText(
            f"Export directory:\n{export_directory}\n\n"
            + "\n".join(path.name for path in sorted(export_directory.iterdir()))
        )
        self._refresh_history()
        self.simulation_status.setText(
            f"COMPLETE — validation {run.validation.status} — "
            f"saved {export_directory.name}"
        )
        QMessageBox.information(
            self,
            "Experiment complete",
            f"{run.config.experiment_name}\n\nValidation: {run.validation.status}",
        )

    def _simulation_failed(self, message: str) -> None:
        self.simulation_status.setText(f"FAILED — {message}")
        QMessageBox.critical(self, "Experiment failed", message)

    def _reset_simulation(self) -> None:
        self.latest_run = None
        self.plot_panel._result = None
        self.plot_panel.plot.clear()
        self.plot_panel.selector.clear()
        self.simulation_status.setText("IDLE — no result loaded")
