"""Phase 10 validation, preservation and artifact runner.

The runner executes the independent symbolic audit and the retrospective
calculation engine, verifies the protected Phase 8/9/Zenodo references, writes
the Phase 10 result, and hashes every Phase 10 file.

It does not modify historical research, production code, or Zenodo material.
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
V10_ROOT = REPO_ROOT / "research" / "v10"
DEFAULT_OUTPUT_DIR = V10_ROOT / "artifacts"
STARTING_HEAD = "b4ee633"
ZENODO_RECEIPT = Path(
    "C:/Users/PlayNexus/AppData/Local/Temp/opencode/phase7_zenodo_pre_hashes.json"
)


def _run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=True)


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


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
            or _sha256_file(target) != entry["sha256"]
        ):
            failures.append(entry["path"])
    return {
        "status": "PASS" if not failures else "FAIL",
        "path": str(path),
        "file_count": manifest.get("file_count", len(manifest.get("files", []))),
        "hash_failures": failures,
    }


def _git_blob_id(relative_path: str) -> str | None:
    result = subprocess.run(
        ["git", "rev-parse", f"{STARTING_HEAD}:{relative_path}"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def _working_blob_id(relative_path: str) -> str | None:
    result = subprocess.run(
        ["git", "hash-object", relative_path],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def _preservation_checks() -> dict[str, Any]:
    phase8_manifest_path = REPO_ROOT / "research" / "v8" / "artifacts" / "sha256_manifest.json"
    phase9_manifest_path = REPO_ROOT / "research" / "v9" / "artifacts" / "sha256_manifest.json"
    phase8 = _verify_manifest(phase8_manifest_path, REPO_ROOT)
    phase9 = _verify_manifest(phase9_manifest_path, REPO_ROOT)
    zenodo = _verify_manifest(ZENODO_RECEIPT, REPO_ROOT / "research" / "zenodo")

    protected_manifests = []
    for relative in (
        "research/v8/artifacts/sha256_manifest.json",
        "research/v9/artifacts/sha256_manifest.json",
    ):
        committed = _git_blob_id(relative)
        working = _working_blob_id(relative)
        protected_manifests.append(
            {
                "path": relative,
                "committed_at_start_blob": committed,
                "working_tree_blob": working,
                "unchanged_since_start": committed is not None and committed == working,
                "comparison": "git blob identity (line-ending filters applied)",
            }
        )

    tracked_diff = _run(
        ["git", "diff", "--name-only", STARTING_HEAD, "--", "."],
        REPO_ROOT,
    ).stdout.splitlines()
    outside_v10 = [item for item in tracked_diff if not item.startswith("research/v10/")]

    status_lines = _run(
        ["git", "status", "--porcelain", "--untracked-files=all"],
        REPO_ROOT,
    ).stdout.splitlines()
    outside_status: list[str] = []
    for line in status_lines:
        path = line[3:].strip()
        if path.startswith("research/v10/") or path.startswith("research/zenodo/"):
            continue
        outside_status.append(line)

    status = (
        "PASS"
        if phase8["status"] == "PASS"
        and phase9["status"] == "PASS"
        and zenodo["status"] in {"PASS", "UNAVAILABLE"}
        and all(item["unchanged_since_start"] for item in protected_manifests)
        and not outside_v10
        and not outside_status
        else "FAIL"
    )
    return {
        "starting_head": STARTING_HEAD,
        "phase8_manifest": phase8,
        "phase9_manifest": phase9,
        "zenodo_byte_preservation": zenodo,
        "protected_manifests": protected_manifests,
        "tracked_diff_outside_research_v10": outside_v10,
        "untracked_or_modified_outside_research_v10_and_zenodo": outside_status,
        "status": status,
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
        "phase": 10,
        "python": sys.version,
        "platform": platform.platform(),
        "implementation": platform.python_implementation(),
        "packages": versions,
        "pip_check": {
            "returncode": pip_check.returncode,
            "output": pip_check.stdout.strip() or pip_check.stderr.strip(),
        },
    }


def _experiment_totals() -> dict[str, Any]:
    path = V10_ROOT / "experiments" / "phase10_experiment_register.json"
    register = _read_json(path)
    counts: dict[str, int] = {}
    for experiment in register.get("experiments", []):
        classification = experiment.get("evidence_classification", "UNKNOWN")
        counts[classification] = counts.get(classification, 0) + 1
    return {
        "experiment_count": len(register.get("experiments", [])),
        "evidence_classification_counts": counts,
        "path": path.relative_to(REPO_ROOT).as_posix(),
    }


def _write_manifest(output_dir: Path) -> dict[str, Any]:
    manifest_path = output_dir / "sha256_manifest.json"
    files: list[dict[str, Any]] = []
    for path in sorted(V10_ROOT.rglob("*")):
        if not path.is_file():
            continue
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        if path == manifest_path:
            continue
        files.append(
            {
                "path": path.relative_to(REPO_ROOT).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": _sha256_file(path),
            }
        )
    manifest = {
        "manifest_id": "V10-SHA256-001",
        "algorithm": "sha256",
        "root": ".",
        "file_count": len(files),
        "files": files,
    }
    _write_json(manifest_path, manifest)
    return {"file_count": len(files), "path": str(manifest_path)}


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)

    audit_path = output_dir / "independent_phase10_audit.json"
    _run(
        [
            sys.executable,
            str(V10_ROOT / "verification" / "independent_phase10_audit.py"),
            "--output",
            str(audit_path),
        ],
        REPO_ROOT,
    )
    audit = _read_json(audit_path)

    engine_run = _run(
        [
            sys.executable,
            str(V10_ROOT / "engine" / "retrospective_calculations.py"),
            "--output-dir",
            str(output_dir),
        ],
        REPO_ROOT,
    )
    engine_summary = json.loads(engine_run.stdout)

    software = _software_snapshot()
    _write_json(output_dir / "software_environment.json", software)

    bibliography = _read_json(V10_ROOT / "sources" / "bibliography.json")
    _write_json(output_dir / "source_bibliography.json", bibliography)

    preservation = _preservation_checks()
    _write_json(output_dir / "preservation_receipt.json", preservation)

    experiments = _experiment_totals()
    result = {
        "phase": 10,
        "decision": "B",
        "decision_name": "CONFIRMED WITH QUALIFICATIONS",
        "starting_head": STARTING_HEAD,
        "branch": "research/full-retrospective-audit-v10",
        "solver_implemented": False,
        "trajectory_scope": (
            "audit of the historical homogeneous ODE only; no collapse solver"
        ),
        "independent_audit": {
            "status": audit["status"],
            "check_count": len(audit["checks"]),
            "failed_checks": audit["failed_checks"],
            "scope": audit["scope"],
        },
        "engine_summary": engine_summary,
        "experiments": experiments,
        "preservation": preservation,
        "environment": {
            "python": software["python"],
            "platform": software["platform"],
            "pip_check_returncode": software["pip_check"]["returncode"],
            "pip_check_output": software["pip_check"]["output"],
        },
        "claims": {
            "phase4_flat_bounce_reproduced": True,
            "phase4_flat_bounce_causal": False,
            "phase4_closed_lower_turn_x_at_least_one_half": True,
            "phase9_causal_bound_reconstructed": True,
            "phase9_causal_bound_is_full_ec_causality": False,
            "threshold_overlap_for_0<=w<1": False,
            "energy_condition_obstruction": False,
            "phase5_trapped_initial_slice_reproduced": True,
            "phase5_trapped_slice_is_black_hole": False,
            "weyssenhoff_dirac_branches_interchangeable": False,
            "dirac_regular_bounce_for_nonnegative_w": False,
            "alternative_physically_defensible_bounce_established": False,
            "baby_universe_established": False,
        },
        "corrections_and_qualifications": [
            "The a_b=0.2 historical example is the flat Phase 3 reduced ODE, not the closed Phase 4 turning point; the closed lower turn has x>=1/2.",
            "The Phase 9 causal bound is a reduced matter-block hyperbolicity/subluminality condition, not a full Einstein-Cartan causality theorem.",
            "The Phase 7/8 alternate title for arXiv:1410.3881v2 is not confirmed by the inspected source.",
            "The Phase 6 covariant audit is hash-order sensitive in SymPy; PYTHONHASHSEED=0 completes it, while an unseeded run was terminated after a long factorization.",
            "The Phase 5 trapped slice is local initial data, not a black hole or event horizon."
        ],
        "reproduction": {
            "audit": "python research/v10/verification/independent_phase10_audit.py --output research/v10/artifacts/independent_phase10_audit.json",
            "engine": "python research/v10/engine/retrospective_calculations.py --output-dir research/v10/artifacts",
            "validation": "python research/v10/validation/run_phase10_validation.py --output-dir research/v10/artifacts",
            "tests": "python -m pytest research/v10/tests -q",
        },
    }
    _write_json(output_dir / "phase10_results.json", result)

    (output_dir / "reproduction_command.txt").write_text(
        "\n".join(
            [
                "python research/v10/verification/independent_phase10_audit.py --output research/v10/artifacts/independent_phase10_audit.json",
                "python research/v10/engine/retrospective_calculations.py --output-dir research/v10/artifacts",
                "python research/v10/validation/run_phase10_validation.py --output-dir research/v10/artifacts",
                "python -m pytest research/v10/tests -q",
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
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    summary = run(args.output_dir.resolve())
    return 0 if summary["audit"] == "PASS" and summary["preservation"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
