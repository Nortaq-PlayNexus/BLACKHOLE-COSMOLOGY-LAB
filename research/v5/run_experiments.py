"""Run the reproducible Phase 5 initial-data and geometry experiments.

The runner deliberately does not integrate in time.  It records that gap as
UNRESOLVED instead of presenting radial initial slices as collapse histories.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from research.v5.engine import (  # noqa: E402
    MODEL_ID,
    SOURCE_CONVENTION,
    MatterClosure,
    build_initial_data,
)


DEFAULT_OUTPUT = REPOSITORY_ROOT / "research" / "v5" / "artifacts"
DEFAULT_POINTS = 401
TIME_STATUS = {
    "status": "UNRESOLVED",
    "reason": (
        "Phase 5 has no time-evolution PDE or time integrator; temporal "
        "convergence is not claimed"
    ),
}


def _json_default(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    raise TypeError(f"not JSON serializable: {type(value)!r}")


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(
            value,
            indent=2,
            sort_keys=True,
            default=_json_default,
        )
        + "\n",
        encoding="utf-8",
    )


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _result_record(
    experiment_id: str,
    result: Any,
    *,
    parameters: dict[str, Any],
    artifact_names: list[str],
    notes: list[str] | None = None,
) -> dict[str, Any]:
    summary = result.summary()
    max_residuals = summary["max_residuals"]
    finite_curvature = result.spatial_curvature[
        np.isfinite(result.spatial_curvature)
    ]
    curvature_min = (
        float(np.min(finite_curvature)) if finite_curvature.size else None
    )
    curvature_max = (
        float(np.max(finite_curvature)) if finite_curvature.size else None
    )
    return {
        "experiment_id": experiment_id,
        "model_version": MODEL_ID,
        "source_convention": SOURCE_CONVENTION,
        "initial_data": {
            "profile": result.experiment_profile,
            "matter": result.metadata["matter"],
            "profile_parameters": result.metadata["profile_parameters"],
            "gauge": result.metadata["radial_grid"]["gauge"],
        },
        "parameters": parameters,
        "grid_and_time_resolution": {
            **result.metadata["radial_grid"],
            "time": TIME_STATUS,
        },
        "numerical_method": result.metadata["numerical_method"],
        "tolerances": result.metadata["tolerances"],
        "constraint_residuals": {
            "hamiltonian_max_absolute": max_residuals["hamiltonian"],
            "mixed_radial_temporal_max_absolute": max_residuals[
                "mixed_radial_temporal"
            ],
            "mass_consistency_max_absolute": max_residuals[
                "mass_consistency"
            ],
        },
        "conservation_residuals": {
            "raw_number_max_absolute": max_residuals[
                "raw_number_conservation"
            ],
            "effective_energy_max_absolute": max_residuals[
                "effective_energy_conservation"
            ],
            "scalar_spin_max_absolute": max_residuals[
                "scalar_spin_evolution"
            ],
            "radial_momentum_max_absolute": max_residuals["radial_momentum"],
            "full_spin_current": "UNRESOLVED",
        },
        "curvature_diagnostics": {
            "intrinsic_three_curvature_min": curvature_min,
            "intrinsic_three_curvature_max": curvature_max,
            "four_dimensional_ricci": "NOT_IMPLEMENTED",
            "four_dimensional_kretschmann": "NOT_IMPLEMENTED",
        },
        "horizon_diagnostics": {
            "minimum_chi": summary["minimum_chi"],
            "maximum_chi": summary["maximum_chi"],
            "trapped_point_count": summary["trapped_point_count"],
            "marginal_point_count": summary["marginal_point_count"],
            "event_horizon": "NOT_IMPLEMENTED",
        },
        "surface_diagnostics": summary["surface"],
        "classification": result.classification,
        "warnings": list(result.warnings) + list(notes or []),
        "failure_reason": result.failure_reason,
        "artifact_names": artifact_names,
        "artifact_sha256": {},
    }


def _write_result_artifacts(
    output_dir: Path,
    stem: str,
    result: Any,
) -> list[str]:
    trajectory = result.trajectory()
    names = list(trajectory)
    matrix = np.column_stack([trajectory[name] for name in names])
    csv_path = output_dir / f"{stem}.csv"
    np.savetxt(
        csv_path,
        matrix,
        delimiter=",",
        header=",".join(names),
        comments="",
    )
    npz_path = output_dir / f"{stem}.npz"
    np.savez_compressed(npz_path, **trajectory)
    return [csv_path.name, npz_path.name]


def _run_one(
    output_dir: Path,
    experiment_id: str,
    profile: str,
    *,
    stem: str | None = None,
    points: int = DEFAULT_POINTS,
    spin_fraction: float = 0.10,
    parameters: dict[str, float] | None = None,
    constraint_perturbation: float = 0.0,
    notes: list[str] | None = None,
) -> tuple[dict[str, Any], Any]:
    matter = MatterClosure(spin_fraction=spin_fraction)
    result = build_initial_data(
        profile,
        points=points,
        matter=matter,
        parameters=parameters or {},
        constraint_perturbation=constraint_perturbation,
    )
    artifact_names = _write_result_artifacts(
        output_dir,
        stem or experiment_id.lower().replace("-", "_"),
        result,
    )
    parameters_record: dict[str, Any] = {
        "profile": profile,
        "spin_fraction": spin_fraction,
        "points": points,
        "constraint_perturbation": constraint_perturbation,
        "profile_parameters": parameters or {},
    }
    return (
        _result_record(
            experiment_id,
            result,
            parameters=parameters_record,
            artifact_names=artifact_names,
            notes=notes,
        ),
        result,
    )


def _run_grid_convergence(
    output_dir: Path,
) -> tuple[dict[str, Any], Any]:
    resolutions = (101, 201, 401, 801)
    variants: list[dict[str, Any]] = []
    primary_result = None
    all_artifacts: list[str] = []
    for points in resolutions:
        result = build_initial_data(
            "central_density",
            points=points,
            matter=MatterClosure(spin_fraction=0.10),
            parameters={"velocity_scale": -0.20, "velocity_shape": 0.2},
        )
        stem = f"v5_exp_016_grid_{points}"
        artifacts = _write_result_artifacts(output_dir, stem, result)
        all_artifacts.extend(artifacts)
        summary = result.summary()
        variants.append(
            {
                "points": points,
                "classification": result.classification,
                "max_hamiltonian": summary["max_residuals"]["hamiltonian"],
                "max_mass_consistency": summary["max_residuals"][
                    "mass_consistency"
                ],
                "surface_mass": float(result.mass[-1]),
                "surface_chi": float(result.chi[-1]),
                "artifacts": artifacts,
            }
        )
        if points == DEFAULT_POINTS:
            primary_result = result
    assert primary_result is not None
    record = _result_record(
        "V5-EXP-016",
        primary_result,
        parameters={
            "profile": "central_density",
            "spin_fraction": 0.10,
            "resolutions": resolutions,
            "time_convergence": TIME_STATUS,
        },
        artifact_names=all_artifacts,
        notes=[
            "radial grid convergence is measured across the listed resolutions",
            "temporal convergence remains UNRESOLVED because no evolution exists",
        ],
    )
    record["grid_convergence"] = variants
    return record, primary_result


def _run_limit_comparison(
    output_dir: Path,
) -> tuple[dict[str, Any], Any]:
    zero = build_initial_data(
        "homogeneous",
        points=DEFAULT_POINTS,
        matter=MatterClosure(spin_fraction=0.0),
    )
    ec = build_initial_data(
        "homogeneous",
        points=DEFAULT_POINTS,
        matter=MatterClosure(spin_fraction=0.10),
    )
    artifacts = []
    artifacts.extend(_write_result_artifacts(output_dir, "v5_exp_017_gr", zero))
    artifacts.extend(_write_result_artifacts(output_dir, "v5_exp_017_ec", ec))
    record = _result_record(
        "V5-EXP-017",
        ec,
        parameters={
            "comparison": ["zero-spin GR", "homogeneous EC"],
            "points": DEFAULT_POINTS,
        },
        artifact_names=artifacts,
        notes=[
            "zero-spin and homogeneous comparisons are slice-level checks",
            "Phase 4 time-trajectory reproduction remains a separate Phase 4 result",
        ],
    )
    record["comparison"] = {
        "zero_spin_classification": zero.classification,
        "ec_classification": ec.classification,
        "zero_spin_surface_mass": float(zero.mass[-1]),
        "ec_surface_mass": float(ec.mass[-1]),
        "zero_spin_surface_chi": float(zero.chi[-1]),
        "ec_surface_chi": float(ec.chi[-1]),
        "same_closed_geometry": bool(
            np.max(np.abs(zero.U - ec.U)) < 2.0e-5
        ),
    }
    return record, ec


def _run_negative_cases(
    output_dir: Path,
) -> tuple[dict[str, Any], Any]:
    cases = [
        ("invalid_center", {}, 0.0),
        ("invalid_negative_density", {}, 0.0),
        ("homogeneous", {}, 0.02),
    ]
    case_records: list[dict[str, Any]] = []
    all_artifacts: list[str] = []
    primary = None
    for index, (profile, parameters, perturbation) in enumerate(cases, 1):
        result = build_initial_data(
            profile,
            points=DEFAULT_POINTS,
            matter=MatterClosure(spin_fraction=0.10),
            parameters=parameters,
            constraint_perturbation=perturbation,
        )
        stem = f"v5_exp_018_case_{index}"
        artifacts = _write_result_artifacts(output_dir, stem, result)
        all_artifacts.extend(artifacts)
        case_records.append(
            {
                "profile": profile,
                "constraint_perturbation": perturbation,
                "classification": result.classification,
                "failure_reason": result.failure_reason,
                "artifacts": artifacts,
            }
        )
        if primary is None:
            primary = result
    assert primary is not None
    record = _result_record(
        "V5-EXP-018",
        primary,
        parameters={"negative_cases": case_records},
        artifact_names=all_artifacts,
        notes=[
            "negative cases remain in the artifact set",
            "no failed case is relabelled a physical singularity",
        ],
    )
    record["negative_cases"] = case_records
    return record, primary


def _plot_overview(output_dir: Path, records: list[dict[str, Any]]) -> str:
    representative = [
        ("V5-EXP-001", "v5_exp_001"),
        ("V5-EXP-002", "v5_exp_002"),
        ("V5-EXP-003", "v5_exp_003"),
        ("V5-EXP-012", "v5_exp_012"),
    ]
    figure, axes = plt.subplots(1, 2, figsize=(11, 4.5), constrained_layout=True)
    for label, stem in representative:
        csv_path = output_dir / f"{stem}.csv"
        if not csv_path.exists():
            continue
        data = np.genfromtxt(csv_path, delimiter=",", names=True)
        axes[0].plot(data["radius"], data["chi"], label=label)
        axes[1].plot(data["radius"], data["compactness"], label=label)
    axes[0].axhline(0.0, color="black", linewidth=0.8)
    axes[0].set_title("Local horizon indicator chi")
    axes[0].set_xlabel("normalized areal radius")
    axes[0].set_ylabel("U^2 - V^2")
    axes[1].set_title("Misner–Sharp compactness 2m/R")
    axes[1].set_xlabel("normalized areal radius")
    axes[1].set_ylabel("1 - chi")
    axes[0].legend(fontsize=8)
    chart = output_dir / "v5_geometry_overview.png"
    figure.savefig(chart, dpi=140)
    plt.close(figure)
    return chart.name


def run(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []

    record, _ = _run_one(
        output_dir,
        "V5-EXP-001",
        "homogeneous",
        spin_fraction=0.0,
        notes=["zero-spin GR reference; no time evolution is claimed"],
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-002",
        "homogeneous",
        spin_fraction=0.10,
        notes=["homogeneous EC slice compared with the Phase 4 initial state"],
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-003",
        "central_density",
        parameters={"velocity_scale": -0.20, "velocity_shape": 0.2},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-004",
        "fermion_number",
        parameters={"velocity_scale": -0.20, "velocity_shape": 0.2},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-005",
        "spin_correction",
        parameters={"velocity_scale": -0.20, "velocity_shape": 0.2},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-006",
        "homogeneous",
        parameters={"velocity_scale": -0.25, "velocity_shape": 0.6},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-007",
        "pressure_gradient",
        parameters={"velocity_scale": -0.20},
        notes=["lapse responds to the radial effective-pressure gradient"],
    )
    records.append(record)
    record, _ = _run_one(output_dir, "V5-EXP-008", "invalid_center")
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-009",
        "central_density",
        parameters={"velocity_scale": -0.20, "velocity_shape": 0.2},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-010",
        "fermion_number",
        parameters={"velocity_scale": -0.20},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-011",
        "central_density",
        parameters={"velocity_scale": -0.30},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-012",
        "central_density",
        parameters={
            "velocity_scale": -0.50,
            "density_amplitude": 4.0,
            "density_width": 0.60,
        },
        notes=[
            "local trapped-surface feasibility only; this is not an evolved collapse"
        ],
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-013",
        "central_density",
        parameters={
            "velocity_scale": -0.50,
            "density_amplitude": 4.0,
            "density_width": 0.60,
        },
        notes=["marginal chi=0 is a local apparent-horizon condition"],
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-014",
        "surface_taper",
        parameters={"velocity_scale": -0.20},
    )
    records.append(record)
    record, _ = _run_one(
        output_dir,
        "V5-EXP-015",
        "surface_taper",
        parameters={"velocity_scale": -0.20},
        notes=[
            "local taper condition passes; complete Riemann-Cartan matching is UNRESOLVED"
        ],
    )
    records.append(record)
    record, _ = _run_grid_convergence(output_dir)
    records.append(record)
    record, _ = _run_limit_comparison(output_dir)
    records.append(record)
    record, _ = _run_negative_cases(output_dir)
    records.append(record)

    chart_name = _plot_overview(output_dir, records)
    for record in records:
        record["artifact_names"].append(chart_name)

    for record in records:
        record["artifact_sha256"] = {
            name: _sha256(output_dir / name)
            for name in record["artifact_names"]
            if (output_dir / name).exists()
        }

    results_path = output_dir / "experiment_results.json"
    _write_json(
        results_path,
        {
            "model_id": MODEL_ID,
            "source_convention": SOURCE_CONVENTION,
            "units": "normalized geometrized demonstrations; G=c=hbar=1",
            "time_evolution": TIME_STATUS,
            "experiments": records,
        },
    )
    _write_json(
        output_dir / "parameter_manifest.json",
        {
            "model_id": MODEL_ID,
            "source_convention": SOURCE_CONVENTION,
            "matter_defaults": MatterClosure().manifest(),
            "experiments": [
                {
                    "experiment_id": record["experiment_id"],
                    "parameters": record["parameters"],
                    "classification": record["classification"],
                }
                for record in records
            ],
        },
    )
    (output_dir / "reproduction_command.txt").write_text(
        ".\\.venv\\Scripts\\python.exe research/v5/independent_spherical_derivation.py "
        "--output research/v5/artifacts/independent_derivation.json\n"
        ".\\.venv\\Scripts\\python.exe research/v5/run_experiments.py "
        "--output-dir research/v5/artifacts\n"
        ".\\.venv\\Scripts\\python.exe -m pytest research/v5/tests -q\n",
        encoding="utf-8",
    )

    files = sorted(
        path.name
        for path in output_dir.iterdir()
        if path.is_file() and path.name != "sha256_manifest.json"
    )
    manifest = {
        "algorithm": "sha256",
        "model_id": MODEL_ID,
        "files": {name: _sha256(output_dir / name) for name in files},
    }
    _write_json(output_dir / "sha256_manifest.json", manifest)
    return {
        "model_id": MODEL_ID,
        "experiment_count": len(records),
        "classifications": {
            record["experiment_id"]: record["classification"]
            for record in records
        },
        "artifact_count": len(files) + 1,
        "hash_manifest": "sha256_manifest.json",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    print(json.dumps(run(args.output_dir), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
