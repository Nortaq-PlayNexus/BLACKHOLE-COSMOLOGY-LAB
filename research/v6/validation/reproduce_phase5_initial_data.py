"""Independent numerical reproduction of the Phase 5 trapped-slice diagnostic.

The script reads the committed Phase 5 CSV artifact as data and recomputes
chi, null-expansion signs, and residual summaries.  It does not import or call
the Phase 5 engine.  The result is an initial-slice reproduction only.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np


def _read_csv(path: Path) -> dict[str, np.ndarray]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        columns: dict[str, list[float]] = {
            name: [] for name in (reader.fieldnames or [])
        }
        for row in reader:
            for name in columns:
                columns[name].append(float(row[name]))
    return {name: np.asarray(values, dtype=float) for name, values in columns.items()}


def reproduce(repository_root: Path) -> dict[str, Any]:
    csv_path = repository_root / "research" / "v5" / "artifacts" / "v5_exp_012.csv"
    manifest_path = (
        repository_root
        / "research"
        / "v5"
        / "artifacts"
        / "sha256_manifest.json"
    )
    data = _read_csv(csv_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    expected_hash = manifest["files"]["v5_exp_012.csv"]
    actual_hash = hashlib.sha256(csv_path.read_bytes()).hexdigest()

    finite = np.isfinite(data["chi"])
    chi_recomputed = data["U"] ** 2 - data["velocity"] ** 2
    chi_match = np.allclose(
        data["chi"][finite], chi_recomputed[finite], rtol=0.0, atol=2.0e-12
    )
    noncenter = (
        np.isfinite(data["outgoing_expansion"])
        & np.isfinite(data["ingoing_expansion"])
    )
    trapped = (
        noncenter
        & (data["outgoing_expansion"] < 0.0)
        & (data["ingoing_expansion"] < 0.0)
    )
    hamiltonian = data["residual_hamiltonian"]
    mixed = data["residual_mixed_radial_temporal"]
    effective_energy = data["residual_effective_energy_conservation"]
    momentum = data["residual_radial_momentum"]
    checks = {
        "source_hash_matches_phase5_manifest": actual_hash == expected_hash,
        "compactness_identity_recomputed": bool(chi_match),
        "trapped_count_matches_phase5": int(trapped.sum()) == 22,
        "minimum_chi_matches_phase5": bool(
            np.isclose(np.min(data["chi"][finite]), -0.046199950192132994)
        ),
        "hamiltonian_residual_bounded": bool(
            np.max(np.abs(hamiltonian)) < 3.0e-11
        ),
        "mixed_constraint_residual_zero": bool(
            np.max(np.abs(mixed)) == 0.0
        ),
        "effective_energy_residual_bounded": bool(
            np.max(np.abs(effective_energy)) < 1.0e-12
        ),
        "radial_momentum_residual_bounded": bool(
            np.max(np.abs(momentum)) < 1.0e-12
        ),
    }
    return {
        "validation_id": "V6-VAL-002",
        "source_experiment": "V5-EXP-012",
        "source_artifact": str(csv_path.relative_to(repository_root)),
        "source_artifact_sha256": actual_hash,
        "source_artifact_manifest_sha256": expected_hash,
        "points": int(data["radius"].size),
        "recomputed": {
            "trapped_point_count": int(trapped.sum()),
            "minimum_chi": float(np.min(data["chi"][finite])),
            "maximum_chi": float(np.max(data["chi"][finite])),
            "maximum_hamiltonian_absolute": float(
                np.max(np.abs(hamiltonian))
            ),
            "maximum_mixed_constraint_absolute": float(
                np.max(np.abs(mixed))
            ),
            "maximum_effective_energy_absolute": float(
                np.max(np.abs(effective_energy))
            ),
            "maximum_radial_momentum_absolute": float(
                np.max(np.abs(momentum))
            ),
        },
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "time_evolution": "NOT_TESTED",
        "interpretation": (
            "The reproduced trapped region belongs to one Phase 5 initial "
            "slice. No persistence, motion, event horizon, or collapse "
            "history follows from this artifact."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repository-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = reproduce(args.repository_root.resolve())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"output": str(args.output), "all_checks_pass": result["all_checks_pass"]}))
    return 0 if result["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
