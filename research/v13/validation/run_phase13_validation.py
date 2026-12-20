"""Phase 13 validation, preservation and artifact runner."""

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
V13_ROOT = REPO_ROOT / "research" / "v13"
DEFAULT_OUTPUT_DIR = V13_ROOT / "artifacts"
STARTING_HEAD = "83e723c"
ZENODO_RECEIPT = Path("C:/Users/PlayNexus/AppData/Local/Temp/opencode/phase7_zenodo_pre_hashes.json")


def _run(command: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=REPO_ROOT, capture_output=True, text=True, check=True)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _verify_manifest(path: Path, root: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"status": "UNAVAILABLE", "path": str(path)}
    manifest = _read_json(path)
    failures = []
    for entry in manifest.get("files", []):
        target = root / entry["path"]
        if not target.is_file() or target.stat().st_size != entry["bytes"] or _sha256(target) != entry["sha256"]:
            failures.append(entry["path"])
    return {"status": "PASS" if not failures else "FAIL", "path": str(path), "file_count": manifest.get("file_count", len(manifest.get("files", []))), "hash_failures": failures}


def _blob(reference: str | None, path: str) -> str | None:
    command = ["git", "hash-object", path] if reference is None else ["git", "rev-parse", f"{reference}:{path}"]
    result = subprocess.run(command, cwd=REPO_ROOT, capture_output=True, text=True, check=False)
    return result.stdout.strip() if result.returncode == 0 else None


def _preservation() -> dict[str, Any]:
    manifests = {
        str(index): _verify_manifest(REPO_ROOT / f"research/v{index}/artifacts/sha256_manifest.json", REPO_ROOT)
        for index in (8, 9, 10, 11)
    }
    manifests["zenodo"] = _verify_manifest(ZENODO_RECEIPT, REPO_ROOT / "research" / "zenodo")
    protected = []
    for path in [f"research/v{index}/artifacts/sha256_manifest.json" for index in (8, 9, 10, 11)]:
        committed, working = _blob(STARTING_HEAD, path), _blob(None, path)
        protected.append({"path": path, "committed_blob": committed, "working_blob": working, "unchanged": committed == working})
    outside = [item for item in _run(["git", "diff", "--name-only", STARTING_HEAD, "--", "."]).stdout.splitlines() if not (item.startswith("research/v13/") or item.startswith("research/zenodo/"))]
    status = _run(["git", "status", "--porcelain", "--untracked-files=all"]).stdout.splitlines()
    outside_status = [line for line in status if not (line[3:].strip().startswith("research/v13/") or line[3:].strip().startswith("research/zenodo/"))]
    passed = all(item["status"] in {"PASS", "UNAVAILABLE"} for item in manifests.values()) and all(item["unchanged"] for item in protected) and not outside and not outside_status
    return {"starting_head": STARTING_HEAD, "manifests": manifests, "protected_manifests": protected, "tracked_diff_outside_research_v13": outside, "untracked_or_modified_outside_research_v13_and_zenodo": outside_status, "status": "PASS" if passed else "FAIL"}


def _software() -> dict[str, Any]:
    versions = {}
    for package in ("numpy", "scipy", "sympy", "pytest", "PySide6", "pyqtgraph", "transformers", "huggingface-hub"):
        try:
            versions[package] = importlib.metadata.version(package)
        except importlib.metadata.PackageNotFoundError:
            versions[package] = None
    pip_check = subprocess.run([sys.executable, "-m", "pip", "check"], cwd=REPO_ROOT, capture_output=True, text=True, check=False)
    return {"phase": 12, "python": sys.version, "platform": platform.platform(), "packages": versions, "pip_check": {"returncode": pip_check.returncode, "output": pip_check.stdout.strip() or pip_check.stderr.strip()}}


def _manifest(output_dir: Path) -> dict[str, Any]:
    manifest_path = output_dir / "sha256_manifest.json"
    files = []
    for path in sorted(V13_ROOT.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".pyc" or path == manifest_path:
            continue
        files.append({"path": path.relative_to(REPO_ROOT).as_posix(), "bytes": path.stat().st_size, "sha256": _sha256(path)})
    manifest = {"manifest_id": "V13-SHA256-001", "algorithm": "sha256", "root": ".", "file_count": len(files), "files": files}
    _write_json(manifest_path, manifest)
    return {"file_count": len(files), "path": str(manifest_path)}


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    audit_path = output_dir / "independent_phase13_audit.json"
    _run([sys.executable, str(V13_ROOT / "verification/independent_phase13_audit.py"), "--output", str(audit_path)])
    audit = _read_json(audit_path)
    software = _software()
    _write_json(output_dir / "software_environment.json", software)
    _write_json(output_dir / "source_bibliography.json", _read_json(V13_ROOT / "sources/bibliography.json"))
    preservation = _preservation()
    _write_json(output_dir / "preservation_receipt.json", preservation)
    register = _read_json(V13_ROOT / "experiments/phase13_experiment_register.json")
    counts: dict[str, int] = {}
    for experiment in register["experiments"]:
        counts[experiment["status"]] = counts.get(experiment["status"], 0) + 1
    result = {
        "phase": 12,
        "branch": "research/v13-spin-covariance-acoustic-coupling",
        "starting_head": STARTING_HEAD,
        "decision": "C",
        "decision_name": "RESULT DEPENDS ON FORMULATION, CONSTRAINT TREATMENT OR CLOSURE",
        "solver_implemented": False,
        "trajectory_artifacts": [],
        "independent_audit": {"status": audit["status"], "check_count": len(audit["checks"]), "failed_checks": audit["failed_checks"], "scope": audit["scope"]},
        "experiments": {"experiment_count": len(register["experiments"]), "status_counts": counts},
        "preservation": preservation,
        "environment": {"python": software["python"], "platform": software["platform"], "pip_check_returncode": software["pip_check"]["returncode"], "pip_check_output": software["pip_check"]["output"]},
        "claims": {
            "unconstrained_zero_speed_not_diagonalizable": True,
            "constraint_can_remove_jordan_block": True,
            "gauge_quotient_can_remove_jordan_block": True,
            "naive_constraint_substitution_can_change_spectrum": True,
            "matrix_data_alone_does_not_classify_physicality": True,
            "formulation_dependence_demonstrated": True,
            "wave_equation_strongly_hyperbolic_control": True,
            "full_constrained_ec_weyssenhoff_symbol_established": False,
            "strong_hyperbolicity_established": False,
            "regular_bounce_established": False,
            "baby_universe_established": False,
        },
        "reproduction": {
            "audit": "python research/v13/verification/independent_phase13_audit.py --output research/v13/artifacts/independent_phase13_audit.json",
            "validation": "python research/v13/validation/run_phase13_validation.py --output-dir research/v13/artifacts",
            "tests": "python -m pytest research/v13/tests -q",
        },
    }
    _write_json(output_dir / "phase13_results.json", result)
    (output_dir / "reproduction_command.txt").write_text("\n".join([
        "python research/v13/verification/independent_phase13_audit.py --output research/v13/artifacts/independent_phase13_audit.json",
        "python research/v13/validation/run_phase13_validation.py --output-dir research/v13/artifacts",
        "python -m pytest research/v13/tests -q",
        "",
    ]), encoding="utf-8")
    manifest = _manifest(output_dir)
    summary = {"decision": result["decision"], "audit": audit["status"], "audit_checks": len(audit["checks"]), "experiments": counts, "preservation": preservation["status"], "manifest": manifest}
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
