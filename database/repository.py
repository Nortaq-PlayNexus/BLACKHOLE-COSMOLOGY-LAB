"""SQLite repository with metadata-only storage of numerical arrays."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from core.experiments.runner import ExperimentRun
from database.models import ExperimentRecord


class ExperimentRepository:
    """Persist experiment metadata and references to exported result files."""

    def __init__(self, path: str | Path = "data/database/lab.sqlite3"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def _connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def initialize(self) -> None:
        migration = Path(__file__).parent / "migrations" / "001_initial.sql"
        with self._connect() as connection:
            connection.executescript(migration.read_text(encoding="utf-8"))

    def save_experiment(
        self,
        run: ExperimentRun,
        *,
        export_directory: str | Path,
    ) -> None:
        export_path = Path(export_directory)
        created_at = datetime.now(timezone.utc).isoformat()
        config = run.config.to_dict()
        with self._connect() as connection:
            connection.execute(
                """
                INSERT OR REPLACE INTO experiments
                (experiment_id, name, created_at, model_identifier, model_version,
                 status, manifest_path, results_path, source_ids_json,
                 parameters_json, solver_config_json, warnings_json)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    run.experiment_id,
                    run.config.experiment_name,
                    created_at,
                    str(run.config.model_id),
                    run.config.application_version,
                    str(run.validation.status),
                    str(export_path / "manifest.json"),
                    str(export_path / "results.npz"),
                    json.dumps(run.config.source_ids, sort_keys=True),
                    json.dumps(config["parameters"], sort_keys=True, default=str),
                    json.dumps(config["solver"], sort_keys=True, default=str),
                    json.dumps(run.warnings, sort_keys=True),
                ),
            )
            connection.execute(
                "DELETE FROM experiment_parameters WHERE experiment_id = ?",
                (run.experiment_id,),
            )
            for name, value in run.config.parameters.items():
                connection.execute(
                    """
                    INSERT INTO experiment_parameters
                    (experiment_id, parameter_name, value_json, units, source)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        run.experiment_id,
                        name,
                        json.dumps(value, default=str),
                        "normalized/model-defined",
                        "; ".join(run.config.source_ids),
                    ),
                )
            connection.execute(
                "DELETE FROM validation_results WHERE experiment_id = ?",
                (run.experiment_id,),
            )
            connection.execute(
                """
                INSERT INTO validation_results (experiment_id, status, checks_json)
                VALUES (?, ?, ?)
                """,
                (
                    run.experiment_id,
                    str(run.validation.status),
                    json.dumps(run.validation.to_dict(), sort_keys=True, default=str),
                ),
            )
            connection.execute(
                "INSERT OR REPLACE INTO simulation_results "
                "(experiment_id, csv_path, npz_path, checksum_path) VALUES (?, ?, ?, ?)",
                (
                    run.experiment_id,
                    str(export_path / "results.csv"),
                    str(export_path / "results.npz"),
                    str(export_path / "SHA256SUMS.txt"),
                ),
            )
            connection.execute(
                "INSERT OR REPLACE INTO solver_configurations "
                "(experiment_id, method, rtol, atol, max_step, first_step) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (
                    run.experiment_id,
                    run.config.solver.method,
                    run.config.solver.rtol,
                    run.config.solver.atol,
                    run.config.solver.max_step,
                    run.config.solver.first_step,
                ),
            )
            connection.execute(
                "DELETE FROM experiment_events WHERE experiment_id = ?",
                (run.experiment_id,),
            )
            for event_name, times in run.result.event_times.items():
                for event_time in times:
                    connection.execute(
                        "INSERT INTO experiment_events "
                        "(experiment_id, event_name, event_time) VALUES (?, ?, ?)",
                        (run.experiment_id, event_name, event_time),
                    )

    def list_experiments(self, limit: int = 100) -> list[ExperimentRecord]:
        if limit <= 0:
            raise ValueError("limit must be positive")
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT * FROM experiments ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [ExperimentRecord.from_row(row) for row in rows]

    def get_experiment(self, experiment_id: str) -> ExperimentRecord | None:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT * FROM experiments WHERE experiment_id = ?",
                (experiment_id,),
            ).fetchone()
        return ExperimentRecord.from_row(row) if row else None

    def seed_sources(self, records: Iterable[dict[str, Any]]) -> int:
        inserted = 0
        with self._connect() as connection:
            for record in records:
                connection.execute(
                    """
                    INSERT OR REPLACE INTO scientific_sources
                    (source_id, title, authors, publication_year, doi_or_url, venue,
                     peer_review_status, relevant_equations,
                     implementation_references, limitations)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        record["source_id"],
                        record["title"],
                        record["authors"],
                        record.get("publication_year"),
                        record["doi_or_url"],
                        record["venue"],
                        record["peer_review_status"],
                        record["relevant_equations"],
                        record["implementation_references"],
                        record["limitations"],
                    ),
                )
                inserted += 1
        return inserted

    def search_sources(self, query: str) -> list[dict[str, Any]]:
        pattern = f"%{query}%"
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT * FROM scientific_sources
                WHERE title LIKE ? OR authors LIKE ? OR relevant_equations LIKE ?
                ORDER BY publication_year DESC, title
                """,
                (pattern, pattern, pattern),
            ).fetchall()
        return [dict(row) for row in rows]

    def integrity_check(self) -> str:
        with self._connect() as connection:
            row = connection.execute("PRAGMA integrity_check").fetchone()
        return str(row[0])
