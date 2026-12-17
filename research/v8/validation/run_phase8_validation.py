"""Run the Phase 8 independent gate audit and write reproducibility artifacts."""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import platform
import subprocess
import sys
from pathlib import Path
from typing import Any


PHASE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PHASE_ROOT.parents[1]
START_HEAD = "64a8d58c76abcf056ab74fd7a1cdf24408b550cc"


def _json_write(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def _git(*args: str) -> str:
    completed = subprocess.run(
        ["git", *args],
        cwd=REPO_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.strip()


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_register() -> dict[str, Any]:
    path = PHASE_ROOT / "experiments" / "phase8_investigation_register.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _run_independent_audit() -> dict[str, Any]:
    sys.path.insert(0, str(PHASE_ROOT))
    from verification.independent_phase8_audit import run_audit

    return run_audit()


def _preservation_snapshot() -> dict[str, Any]:
    porcelain = _git("status", "--porcelain", "--untracked-files=all")
    paths: list[str] = []
    for line in porcelain.splitlines():
        if len(line) >= 4:
            paths.append(line[3:])
    allowed_untracked = {"research/zenodo"}
    outside_v8 = [
        path
        for path in paths
        if not path.startswith("research/v8/")
        and not path.startswith("research/zenodo")
    ]
    tracked_worktree_changes = [
        path
        for line in porcelain.splitlines()
        if line[:2] != "??"
        for path in [line[3:]]
    ]
    return {
        "starting_head": START_HEAD,
        "current_head": _git("rev-parse", "HEAD"),
        "current_branch": _git("branch", "--show-current"),
        "tracked_worktree_changes": tracked_worktree_changes,
        "preexisting_allowed_untracked": sorted(
            path for path in paths if path in allowed_untracked or path.startswith("research/zenodo")
        ),
        "outside_phase8_new_paths": outside_v8,
        "historical_and_production_preserved": not tracked_worktree_changes
        and not outside_v8,
        "zenodo_material_modified_by_phase8": any(
            path.startswith("research/zenodo") for path in tracked_worktree_changes
        ),
    }


def _software_snapshot() -> dict[str, Any]:
    versions: dict[str, str | None] = {}
    for package in (
        "numpy",
        "scipy",
        "sympy",
        "pytest",
        "PySide6",
        "pyqtgraph",
        "transformers",
        "huggingface-hub",
    ):
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None
    pip_check = subprocess.run(
        [sys.executable, "-m", "pip", "check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    return {
        "python": sys.version,
        "platform": platform.platform(),
        "implementation": platform.python_implementation(),
        "packages": versions,
        "pip_check": {
            "returncode": pip_check.returncode,
            "output": pip_check.stdout.strip() or pip_check.stderr.strip(),
        },
        "phase": 8,
    }


def _write_manifest(output_dir: Path) -> dict[str, Any]:
    excluded = {
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        "sha256_manifest.json",
    }
    entries: list[dict[str, Any]] = []
    for path in sorted(PHASE_ROOT.rglob("*")):
        if not path.is_file():
            continue
        relative_parts = set(path.relative_to(PHASE_ROOT).parts)
        if relative_parts & excluded:
            continue
        if path.suffix.lower() in {".pyc", ".pyo"}:
            continue
        entries.append(
            {
                "path": path.relative_to(REPO_ROOT).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": _sha256(path),
            }
        )
    manifest = {
        "manifest_id": "V8-SHA256-001",
        "phase": 8,
        "root": "research/v8",
        "excluded": sorted(excluded | {".pyc", ".pyo"}),
        "files": entries,
        "file_count": len(entries),
        "note": "The manifest excludes itself and generated Python caches.",
    }
    _json_write(output_dir / "sha256_manifest.json", manifest)
    return manifest


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    audit = _run_independent_audit()
    _json_write(output_dir / "independent_phase8_audit.json", audit)

    register = _load_register()
    experiments = register["experiments"]
    status_counts: dict[str, int] = {}
    for experiment in experiments:
        status = experiment["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
    completed_count = sum(
        count
        for status, count in status_counts.items()
        if status.startswith("COMPLETED_")
    )
    blocked_count = status_counts.get("BLOCKED", 0)
    results = {
        "results_id": "V8-RESULTS-001",
        "phase": 8,
        "decision": "NO-GO",
        "solver_authorized": False,
        "solver_implemented": False,
        "starting_head": START_HEAD,
        "current_branch": _git("branch", "--show-current"),
        "current_head": _git("rev-parse", "HEAD"),
        "independent_audit": audit["status"],
        "experiment_count": len(experiments),
        "completed_analytical_or_literature_audits": completed_count,
        "blocked_dynamical_or_numerical_experiments": blocked_count,
        "status_counts": status_counts,
        "trajectory_artifacts": [],
        "bounce": "NOT_ESTABLISHED",
        "inhomogeneous_collapse": "NOT_ESTABLISHED",
        "trapped_surface_evolution": "NOT_TESTED",
        "curvature_history": "NOT_AVAILABLE",
        "exterior_matching": "UNRESOLVED",
        "causal_domain_analysis": {
            "radiation_sound_speed_bound": "q <= 2*rho/9",
            "radiation_positive_acceleration_threshold": "q > rho/2",
            "interpretation": "standard causal matter-domain bound is reached first",
        },
        "source_bibliography": "research/v8/sources/bibliography.json",
        "preservation": _preservation_snapshot(),
    }
    _json_write(output_dir / "phase8_results.json", results)

    _json_write(output_dir / "source_bibliography.json", json.loads(
        (PHASE_ROOT / "sources" / "bibliography.json").read_text(encoding="utf-8")
    ))
    _json_write(output_dir / "software_environment.json", _software_snapshot())
    (output_dir / "reproduction_command.txt").write_text(
        "python research/v8/validation/run_phase8_validation.py --output-dir research/v8/artifacts\n"
        "python -m pytest research/v8/tests -q\n",
        encoding="utf-8",
    )
    manifest = _write_manifest(output_dir)
    results["artifact_manifest"] = {
        "path": "research/v8/artifacts/sha256_manifest.json",
        "file_count": manifest["file_count"],
    }
    _json_write(output_dir / "phase8_results.json", results)
    # Recompute once because phase8_results was updated after the first
    # manifest. The manifest intentionally excludes itself and is the final
    # generated receipt.
    _write_manifest(output_dir)
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PHASE_ROOT / "artifacts",
        help="directory for generated Phase 8 artifacts",
    )
    args = parser.parse_args()
    result = run(args.output_dir)
    print(
        json.dumps(
            {
                "decision": result["decision"],
                "audit": result["independent_audit"],
                "completed_analytical_or_literature_audits": result[
                    "completed_analytical_or_literature_audits"
                ],
                "blocked_dynamical_or_numerical_experiments": result[
                    "blocked_dynamical_or_numerical_experiments"
                ],
                "output_dir": str(args.output_dir),
            },
            indent=2,
        )
    )
    return 0 if result["independent_audit"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
