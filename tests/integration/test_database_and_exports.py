from __future__ import annotations

import hashlib
import json

from core.experiments.defaults import default_experiment_config
from core.experiments.export import export_experiment
from core.experiments.runner import run_experiment
from database.repository import ExperimentRepository


def test_database_export_manifest_and_checksums(tmp_path) -> None:
    config = default_experiment_config("observational")
    run = run_experiment(config, run_convergence=False)
    export_directory = export_experiment(run, root=tmp_path / "experiments")
    repository = ExperimentRepository(tmp_path / "lab.sqlite3")
    source_records = json.loads(
        ( __import__("pathlib").Path(__file__).parents[2] / "research/sources/library.json").read_text(
            encoding="utf-8"
        )
    )
    repository.seed_sources(source_records)
    repository.save_experiment(run, export_directory=export_directory)
    assert repository.integrity_check() == "ok"
    assert repository.get_experiment(run.experiment_id) is not None
    manifest = json.loads((export_directory / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["experiment_id"] == run.experiment_id
    assert (export_directory / "results.csv").exists()
    assert (export_directory / "results.npz").exists()
    assert (export_directory / "report.md").exists()
    assert "NOT IMPLEMENTED" in (export_directory / "report.md").read_text(encoding="utf-8")
    checksum_lines = (export_directory / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    for line in checksum_lines:
        digest, relative = line.split("  ", 1)
        actual = hashlib.sha256((export_directory / relative).read_bytes()).hexdigest()
        assert digest == actual
