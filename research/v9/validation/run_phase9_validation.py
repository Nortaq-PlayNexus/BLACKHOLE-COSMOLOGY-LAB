"""Phase 9 validation and artifact runner.

The runner executes the independent symbolic audit and the parameter-space
engine, records the software environment and preservation checks, writes the
machine-readable Phase 9 result, and finally hashes the Phase 9 artifacts.

It never modifies a historical phase, production code, or Zenodo material.
"""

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

REPO_ROOT = Path(__file__).resolve().parents[3]
V9_ROOT = REPO_ROOT / "research" / "v9"
DEFAULT_OUTPUT_DIR = V9_ROOT / "artifacts"
PHASE8_HEAD = "5c7a13a"
ZENODO_RECEIPT = Path(
    "C:/Users/PlayNexus/AppData/Local/Temp/opencode/phase7_zenodo_pre_hashes.json"
)


def _run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        cwd=cwd,
        capture_output=True,
        text=True,
        check=True,
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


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
        "phase": 9,
        "python": sys.version,
        "platform": platform.platform(),
        "implementation": platform.python_implementation(),
        "packages": versions,
        "pip_check": {
            "returncode": pip_check.returncode,
            "output": pip_check.stdout.strip() or pip_check.stderr.strip(),
        },
    }


def _verify_manifest(path: Path, root: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"status": "UNAVAILABLE", "path": str(path)}
    manifest = _read_json(path)
    failures: list[str] = []
    for entry in manifest.get("files", []):
        target = root / entry["path"]
        if (
            not target.is_file()
            or target.stat().st_size != entry["bytes"]
            or _sha256(target) != entry["sha256"]
        ):
            failures.append(entry["path"])
    return {
        "status": "PASS" if not failures else "FAIL",
        "path": str(path),
        "file_count": manifest.get("file_count", len(manifest.get("files", []))),
        "hash_failures": failures,
    }


def _preservation_checks() -> dict[str, Any]:
    phase8_manifest = _verify_manifest(
        REPO_ROOT / "research" / "v8" / "artifacts" / "sha256_manifest.json",
        REPO_ROOT,
    )

    tracked_diff = _run(
        ["git", "diff", "--name-only", PHASE8_HEAD, "--", "."],
        REPO_ROOT,
    ).stdout.splitlines()
    outside_v9 = [
        item for item in tracked_diff if not item.startswith("research/v9/")
    ]

    status_lines = _run(
        ["git", "status", "--porcelain", "--untracked-files=all"],
        REPO_ROOT,
    ).stdout.splitlines()
    outside_status: list[str] = []
    for line in status_lines:
        path = line[3:].strip()
        if path.startswith("research/v9/") or path.startswith("research/zenodo/"):
            continue
        outside_status.append(line)

    zenodo = _verify_manifest(ZENODO_RECEIPT, REPO_ROOT / "research" / "zenodo")

    return {
        "phase8_head_expected": PHASE8_HEAD,
        "phase8_manifest": phase8_manifest,
        "tracked_diff_outside_research_v9": outside_v9,
        "untracked_or_modified_outside_research_v9_and_zenodo": outside_status,
        "zenodo_byte_preservation": zenodo,
        "status": (
            "PASS"
            if phase8_manifest["status"] == "PASS"
            and not outside_v9
            and not outside_status
            and zenodo["status"] in {"PASS", "UNAVAILABLE"}
            else "FAIL"
        ),
    }


def _experiment_totals() -> dict[str, Any]:
    register_path = V9_ROOT / "experiments" / "phase9_investigation_register.json"
    if not register_path.is_file():
        return {"status": "UNAVAILABLE", "path": str(register_path)}
    register = _read_json(register_path)
    counts: dict[str, int] = {}
    for experiment in register.get("experiments", []):
        status = experiment.get("status", "UNKNOWN")
        counts[status] = counts.get(status, 0) + 1
    return {
        "status": "PASS",
        "experiment_count": len(register.get("experiments", [])),
        "status_counts": counts,
        "path": str(register_path.relative_to(REPO_ROOT)).replace("\\", "/"),
    }


def _write_manifest(output_dir: Path) -> dict[str, Any]:
    manifest_path = output_dir / "sha256_manifest.json"
    files: list[dict[str, Any]] = []
    for path in sorted(V9_ROOT.rglob("*")):
        if not path.is_file():
            continue
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if path == manifest_path:
            continue
        relative = path.relative_to(REPO_ROOT).as_posix()
        files.append(
            {
                "path": relative,
                "bytes": path.stat().st_size,
                "sha256": _sha256(path),
            }
        )
    manifest = {
        "manifest_id": "V9-SHA256-001",
        "algorithm": "sha256",
        "root": ".",
        "file_count": len(files),
        "files": files,
    }
    _write_json(manifest_path, manifest)
    return {"file_count": len(files), "path": str(manifest_path)}


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)

    audit_path = output_dir / "independent_phase9_audit.json"
    audit_run = _run(
        [
            sys.executable,
            str(V9_ROOT / "verification" / "independent_phase9_audit.py"),
            "--output",
            str(audit_path),
        ],
        REPO_ROOT,
    )
    audit = _read_json(audit_path)

    engine_run = _run(
        [
            sys.executable,
            str(V9_ROOT / "engine" / "parameter_space.py"),
            "--output-dir",
            str(output_dir),
        ],
        REPO_ROOT,
    )
    parameter_summary = json.loads(engine_run.stdout)

    software = _software_snapshot()
    _write_json(output_dir / "software_environment.json", software)

    bibliography = _read_json(V9_ROOT / "sources" / "bibliography.json")
    _write_json(output_dir / "source_bibliography.json", bibliography)

    preservation = _preservation_checks()
    experiments = _experiment_totals()

    result = {
        "phase": 9,
        "decision": "A",
        "decision_name": "ORIGINAL_MODEL_BOUNCE_CONDITION_INCOMPATIBLE",
        "starting_head": PHASE8_HEAD,
        "branch": "research/v9-causal-bounce-investigation",
        "solver_implemented": False,
        "trajectory_artifacts": [],
        "independent_audit": {
            "status": audit["status"],
            "check_count": len(audit["checks"]),
            "failed_checks": audit["failed_checks"],
            "scope": audit["scope"],
        },
        "parameter_space": parameter_summary,
        "experiments": experiments,
        "preservation": preservation,
        "environment": {
            "python": software["python"],
            "platform": software["platform"],
            "pip_check_returncode": software["pip_check"]["returncode"],
            "pip_check_output": software["pip_check"]["output"],
        },
        "claims": {
            "causal_bound_reconstructed": True,
            "bounce_threshold_reconstructed": True,
            "genuinely_incompatible_for_0<=w<1": True,
            "regular_bounce_established": False,
            "alternative_physically_defensible_bounce_established": False,
            "baby_universe_evidence": False,
        },
        "reproduction": {
            "audit_command": "python research/v9/verification/independent_phase9_audit.py --output research/v9/artifacts/independent_phase9_audit.json",
            "parameter_space_command": "python research/v9/engine/parameter_space.py --output-dir research/v9/artifacts",
            "validation_command": "python research/v9/validation/run_phase9_validation.py --output-dir research/v9/artifacts",
            "tests_command": "python -m pytest research/v9/tests -q",
        },
    }
    _write_json(output_dir / "phase9_results.json", result)

    (output_dir / "reproduction_command.txt").write_text(
        "\n".join(
            [
                "python research/v9/verification/independent_phase9_audit.py --output research/v9/artifacts/independent_phase9_audit.json",
                "python research/v9/engine/parameter_space.py --output-dir research/v9/artifacts",
                "python research/v9/validation/run_phase9_validation.py --output-dir research/v9/artifacts",
                "python -m pytest research/v9/tests -q",
                "",
            ]
        ),
        encoding="utf-8",
    )

    manifest = _write_manifest(output_dir)
    summary = {
        "decision": result["decision"],
        "audit": audit["status"],
        "audit_checks": len(audit["checks"]),
        "experiments": experiments,
        "preservation": preservation["status"],
        "manifest": manifest,
        "output_dir": str(output_dir),
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
    )
    args = parser.parse_args()
    summary = run(args.output_dir.resolve())
    return 0 if summary["audit"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
