"""Application entry point and headless experiment runner."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from core.experiments.defaults import default_experiment_config
from core.experiments.export import export_experiment
from core.experiments.runner import run_experiment
from core.models.config import ExperimentConfig, ModelID, SolverConfig
from core.physics.constants import APPLICATION_NAME, APPLICATION_VERSION
from database.repository import ExperimentRepository


PROJECT_ROOT = Path(__file__).resolve().parent


def _config_from_manifest(path: Path) -> tuple[ExperimentConfig, str | None]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    solver = SolverConfig(**manifest["solver"])
    model = ModelID(manifest["model"])
    config = ExperimentConfig(
        experiment_name=manifest["experiment_name"],
        model_id=model,
        parameters=dict(manifest.get("parameters", manifest.get("initial_conditions", {}))),
        solver=solver,
        t_start=float(manifest["time_span"][0]),
        t_end=float(manifest["time_span"][1]),
        output_points=int(manifest["output_points"]),
        random_seed=manifest.get("random_seed"),
        source_ids=list(manifest.get("equation_source", [])),
        application_version=str(manifest.get("version", APPLICATION_VERSION)),
    )
    return config, manifest.get("experiment_id")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=APPLICATION_NAME)
    parser.add_argument("--headless", action="store_true", help="run without opening Qt")
    parser.add_argument(
        "--experiment",
        choices=("gr_collapse", "ec_bounce", "anisotropy", "observational"),
        default="ec_bounce",
    )
    parser.add_argument("--manifest", type=Path, help="rerun a previously exported manifest")
    parser.add_argument(
        "--no-convergence",
        action="store_true",
        help="skip refinement testing (not recommended for research results)",
    )
    return parser


def run_headless(args: argparse.Namespace) -> int:
    if args.manifest:
        config, experiment_id = _config_from_manifest(args.manifest)
    else:
        config = default_experiment_config(args.experiment)
        experiment_id = None
    run = run_experiment(
        config,
        experiment_id=experiment_id,
        run_convergence=not args.no_convergence,
    )
    export_directory = export_experiment(run, root=PROJECT_ROOT / "data/experiments")
    repository = ExperimentRepository(PROJECT_ROOT / "data/database/lab.sqlite3")
    repository.seed_sources(
        json.loads(
            (PROJECT_ROOT / "research/sources/library.json").read_text(encoding="utf-8")
        )
    )
    repository.save_experiment(run, export_directory=export_directory)
    print(
        json.dumps(
            {
                "application": APPLICATION_NAME,
                "version": APPLICATION_VERSION,
                "experiment_id": run.experiment_id,
                "experiment": config.experiment_name,
                "validation_status": str(run.validation.status),
                "solver_success": run.result.solver_success,
                "event_times": run.result.event_times,
                "export_directory": str(export_directory),
                "warnings": run.warnings,
            },
            indent=2,
            default=str,
        )
    )
    return 0 if run.result.solver_success else 2


def launch_gui() -> int:
    from PySide6.QtWidgets import QApplication

    from app.main_window import MainWindow

    application = QApplication([])
    window = MainWindow()
    window.show()
    return application.exec()


def main() -> int:
    args = _build_parser().parse_args()
    if args.headless or args.manifest:
        return run_headless(args)
    return launch_gui()


if __name__ == "__main__":
    raise SystemExit(main())
