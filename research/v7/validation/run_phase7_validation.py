"""Run the Phase 7 symbolic audit and write reproducible artifacts.

This runner performs no time evolution.  It records the conditional gate,
software environment, independent symbolic checks, and the before/after
SHA-256 comparison for the pre-existing research/zenodo inventory.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import platform
import sys
from pathlib import Path
from typing import Any

REPOSITORY_ROOT = Path(__file__).resolve().parents[3]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from research.v7.verification.independent_phase7_audit import audit  # noqa: E402


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _baseline_path() -> Path | None:
    candidates = [
        Path.home()
        / "AppData"
        / "Local"
        / "Temp"
        / "opencode"
        / "phase7_zenodo_pre_hashes.json",
        Path.home()
        / "AppData"
        / "Local"
        / "Temp"
        / "opencode"
        / "phase7_zenodo_pre_hashes.json",
        REPOSITORY_ROOT.parent
        / "AppData"
        / "Local"
        / "Temp"
        / "opencode"
        / "phase7_zenodo_pre_hashes.json",
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate

    # The first session stored the baseline under this name.  The fallback
    # accepts the exact historical location if Path.home() is redirected.
    historical = Path(
        r"C:\Users\PlayNexus\AppData\Local\Temp\opencode"
        r"\phase7_zenodo_pre_hashes.json"
    )
    return historical if historical.exists() else None


def _zenodo_artifacts(output_dir: Path) -> dict[str, Any]:
    baseline_path = _baseline_path()
    if baseline_path is None:
        result = {
            "status": "MISSING_BASELINE",
            "root": "research/zenodo",
            "files": [],
            "unchanged": False,
            "note": "The pre-Phase-7 snapshot was not found.",
        }
        _write_json(output_dir / "zenodo_hash_comparison.json", result)
        return result

    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    _write_json(output_dir / "zenodo_pre_hashes.json", baseline)
    rows: list[dict[str, Any]] = []
    all_unchanged = True
    baseline_root = Path(baseline.get("root", "research/zenodo"))
    for entry in baseline.get("files", []):
        relative = Path(entry["path"])
        path = REPOSITORY_ROOT / baseline_root / relative
        exists = path.is_file()
        current_hash = _sha256(path) if exists else None
        current_bytes = path.stat().st_size if exists else None
        unchanged = (
            exists
            and current_hash == entry.get("sha256")
            and current_bytes == entry.get("bytes")
        )
        all_unchanged = all_unchanged and unchanged
        rows.append(
            {
                "path": entry["path"],
                "pre_bytes": entry.get("bytes"),
                "post_bytes": current_bytes,
                "pre_sha256": entry.get("sha256"),
                "post_sha256": current_hash,
                "exists": exists,
                "unchanged": unchanged,
            }
        )
    result = {
        "status": "PASS" if all_unchanged else "FAIL",
        "baseline_path": str(baseline_path),
        "root": baseline.get("root", "research/zenodo"),
        "file_count": len(rows),
        "unchanged": all_unchanged,
        "files": rows,
        "write_policy": "comparison only; research/zenodo was not modified",
    }
    _write_json(output_dir / "zenodo_hash_comparison.json", result)
    return result


def _software_environment() -> dict[str, Any]:
    packages: dict[str, str] = {}
    for name in ("numpy", "scipy", "sympy", "pytest"):
        try:
            packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            packages[name] = "not-installed"
    return {
        "python": sys.version,
        "platform": platform.platform(),
        "machine": platform.machine(),
        "packages": packages,
    }


def _artifact_manifest(output_dir: Path) -> dict[str, Any]:
    files: dict[str, str] = {}
    for path in sorted(output_dir.iterdir()):
        if path.is_file() and path.name != "sha256_manifest.json":
            files[path.name] = _sha256(path)
    manifest = {
        "phase": "7",
        "decision": "CONDITIONAL-GO_WITH_NO-GO_FOR_FULL_MODEL",
        "files": files,
    }
    _write_json(output_dir / "sha256_manifest.json", manifest)
    return manifest


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    symbolic = audit()
    _write_json(output_dir / "independent_phase7_audit.json", symbolic)

    zenodo = _zenodo_artifacts(output_dir)
    software = _software_environment()
    _write_json(output_dir / "software_environment.json", software)
    (output_dir / "reproduction_command.txt").write_text(
        "python research/v7/validation/run_phase7_validation.py "
        "--output-dir research/v7/artifacts\n"
        "python -m pytest research/v7/tests -q\n",
        encoding="utf-8",
    )

    results = {
        "phase": 7,
        "results_id": "V7-RESULTS-001",
        "decision": "CONDITIONAL-GO",
        "full_generic_weyssenhoff": "NO-GO",
        "solver_authorized": False,
        "solver_implemented": False,
        "statistical_model": {
            "status": "CONDITIONAL-GO",
            "assumptions": [
                "common macroscopic flow",
                "ideal density-level spin transport",
                "zero mean spin",
                "isotropic second correlation",
                "commuting regular ensemble average",
                "fixed transported s^2/n_f^2",
                "no spin/boundary injection",
                "effective rather than simultaneous raw radial conservation",
            ],
            "q": "kappa*(hbar*c)^2*n_f^2/32",
            "rho_eff": "rho-q",
            "p_eff": "p-q",
            "matter_symbol": "lambda*(-lambda^2*W+w*(1+w)*rho-2*q)",
            "sound_speed_squared": (
                "[w*(1+w)*rho-2*q]/[(1+w)*rho-2*q]"
            ),
        },
        "checks": {
            "symbolic_audit": symbolic["status"],
            "zenodo_unchanged": zenodo["status"],
        },
        "limitations": [
            "No full Model A principal symbol",
            "No selected Riemann-Cartan exterior junction",
            "No time evolution or collapse trajectory",
            "No horizon, bounce, or baby-universe claim",
        ],
    }
    _write_json(output_dir / "phase7_results.json", results)
    summary = {
        "phase": 7,
        "status": (
            "PASS"
            if symbolic["status"] == "PASS"
            and zenodo["status"] == "PASS"
            else "FAIL"
        ),
        "decision": results["decision"],
        "solver_authorized": False,
        "symbolic_audit": symbolic["status"],
        "zenodo_hash_comparison": zenodo["status"],
        "artifact_directory": str(output_dir),
    }
    _write_json(output_dir / "validation_summary.json", summary)
    manifest = _artifact_manifest(output_dir)
    summary["manifest_files"] = len(manifest["files"])
    _write_json(output_dir / "validation_summary.json", summary)
    # validation_summary changed after the first manifest calculation; update
    # the manifest once more so its recorded digest is final.
    _artifact_manifest(output_dir)
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPOSITORY_ROOT / "research" / "v7" / "artifacts",
    )
    args = parser.parse_args()
    summary = run(args.output_dir)
    print(json.dumps(summary, sort_keys=True))
    if summary["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
