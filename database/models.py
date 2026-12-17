"""Database-facing records; numerical arrays remain in result files."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ExperimentRecord:
    experiment_id: str
    name: str
    created_at: str
    model_identifier: str
    status: str
    manifest_path: str
    results_path: str
    warnings: list[str]

    @classmethod
    def from_row(cls, row: Any) -> "ExperimentRecord":
        import json

        return cls(
            experiment_id=row["experiment_id"],
            name=row["name"],
            created_at=row["created_at"],
            model_identifier=row["model_identifier"],
            status=row["status"],
            manifest_path=row["manifest_path"],
            results_path=row["results_path"],
            warnings=json.loads(row["warnings_json"]),
        )
