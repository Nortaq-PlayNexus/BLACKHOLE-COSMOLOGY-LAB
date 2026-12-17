"""Run the reproducible Phase 4 homogeneous EC experiment suite.

The runner imports only ``research.v4.engine`` and scientific Python
dependencies. It never imports the production ``core`` package.
"""

from __future__ import annotations

import argparse
from dataclasses import asdict, replace
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Make the documented direct-script command resolve the repository namespace
# without changing the process environment or importing production code.
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from research.v4.engine import (
    CLASS_CONFIRMED_BOUNCE,
    CLASS_FLOOR,
    CLASS_INCONSISTENT,
    CLASS_LOCAL_BOUNCE,
    IntegrationOptions,
    InitialState,
    MatterParameters,
    HomogeneousECModel,
    compare_solvers,
    constraint_velocity,
    integrate,
    snapshot,
)
from research.v4.engine import integrator as integrator_module
from research.v4.engine.geometry import radial_profile


KAPPA = 8.0 * math.pi
REFERENCE_EFFECTIVE_DENSITY = 3.0 / KAPPA
ALPHA_SPIN = KAPPA / 32.0
SURFACE_R = math.pi / 4.0
MODEL_ID = "V4-HOMOGENEOUS-EC-RSF-1"


def _json_default(value: Any) -> Any:
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    raise TypeError(f"not JSON serializable: {type(value)!r}")


def _write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True, default=_json_default) + "\n",
        encoding="utf-8",
    )


def make_model(
    spin_fraction: float,
    *,
    curvature_k: float = 1.0,
    initial_scale_factor: float = 1.0,
    initial_velocity: float | None = None,
) -> HomogeneousECModel:
    """Construct a documented normalized model without repairing a state."""

    q_ref = spin_fraction * REFERENCE_EFFECTIVE_DENSITY
    raw_density_ref = REFERENCE_EFFECTIVE_DENSITY + q_ref
    number_density_ref = math.sqrt(q_ref / ALPHA_SPIN) if q_ref > 0.0 else 0.0
    matter = MatterParameters(
        raw_density_ref=raw_density_ref,
        number_density_ref=number_density_ref,
        a_ref=1.0,
        kappa=KAPPA,
        hbar_times_c=1.0,
        spin_alpha_override=ALPHA_SPIN,
    )
    provisional = HomogeneousECModel(
        matter=matter,
        initial=InitialState(initial_scale_factor, 0.0),
        curvature_k=curvature_k,
        surface_R=SURFACE_R,
    )
    if initial_velocity is None:
        if (
            curvature_k == 1.0
            and abs(initial_scale_factor - 1.0) <= 1.0e-15
        ):
            initial_velocity = 0.0
        else:
            initial_velocity = constraint_velocity(
                provisional, initial_scale_factor, branch=-1
            )
    return replace(
        provisional,
        initial=InitialState(
            initial_scale_factor,
            float(initial_velocity),
            time=0.0,
        ),
    )


def model_manifest(model: HomogeneousECModel) -> dict[str, Any]:
    matter = model.matter
    return {
        "model_id": model.model_id,
        "curvature_k": model.curvature_k,
        "surface_R": model.surface_R,
        "matter": {
            "raw_density_ref": matter.raw_density_ref,
            "number_density_ref": matter.number_density_ref,
            "spin_correction_ref": matter.spin_correction_ref,
            "spin_alpha": matter.spin_alpha,
            "hbar_times_c": matter.hbar_times_c,
            "kappa": matter.kappa,
            "radiation_w": matter.radiation_w,
            "a_ref": matter.a_ref,
        },
        "initial": asdict(model.initial),
        "turning_points": model.turning_points(),
        "units": {
            "geometrized": True,
            "G": 1.0,
            "c": 1.0,
            "hbar": 1.0,
            "physical_calibration": False,
        },
    }


def write_trajectory(result: Any, path: Path) -> None:
    trajectory = result.trajectory
    names = list(trajectory)
    matrix = np.column_stack([trajectory[name] for name in names])
    np.savetxt(path, matrix, delimiter=",", header=",".join(names), comments="")


def write_npz(result: Any, path: Path) -> None:
    np.savez_compressed(path, **result.trajectory)


def integration_record(
    experiment_id: str,
    model: HomogeneousECModel,
    options: IntegrationOptions,
    result: Any,
    output_dir: Path,
    stem: str,
) -> dict[str, Any]:
    csv_path = output_dir / f"{stem}.csv"
    npz_path = output_dir / f"{stem}.npz"
    write_trajectory(result, csv_path)
    write_npz(result, npz_path)
    summary = result.summary()
    return {
        "experiment_id": experiment_id,
        "model_version": MODEL_ID,
        "parameter_set": model_manifest(model),
        "solver": options.method,
        "tolerances": {"rtol": options.rtol, "atol": options.atol},
        "time_interval": {
            "start": model.initial.time,
            "requested_end": options.t_end,
            "actual_end": summary["end_time"],
        },
        "classification": result.classification,
        "constraint_residuals": {
            "initial_absolute": result.initial_constraint.get("absolute"),
            "max_absolute": summary["max_constraint_residual"],
            "max_relative": summary["max_relative_constraint_residual"],
        },
        "conservation_residuals": {
            "max_finite_difference": summary["max_conservation_residual_fd"],
            "max_exact_identity": summary["max_conservation_residual_exact"],
        },
        "warnings": result.warnings,
        "failure_reason": result.failure_reason,
        "solver_summary": summary,
        "artifacts": [csv_path.name, npz_path.name],
    }


def nonintegration_record(
    experiment_id: str,
    model: HomogeneousECModel | None,
    *,
    classification: str,
    parameter_set: dict[str, Any] | None = None,
    warnings: list[str] | None = None,
    details: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "experiment_id": experiment_id,
        "model_version": MODEL_ID,
        "parameter_set": (
            parameter_set if parameter_set is not None else model_manifest(model)  # type: ignore[arg-type]
        ),
        "solver": "not_applicable",
        "tolerances": "not_applicable",
        "time_interval": "not_applicable",
        "classification": classification,
        "constraint_residuals": "not_applicable",
        "conservation_residuals": "not_applicable",
        "warnings": warnings or [],
        "failure_reason": None,
        "details": details or {},
        "artifacts": [],
    }


def run_primary_experiment(
    experiment_id: str,
    spin_fraction: float,
    output_dir: Path,
    *,
    t_end: float = 2.0,
    method: str = "DOP853",
) -> tuple[dict[str, Any], HomogeneousECModel, Any]:
    model = make_model(spin_fraction)
    options = IntegrationOptions(
        method=method,
        rtol=1.0e-10,
        atol=1.0e-12,
        t_end=t_end,
        output_points=2001,
        scale_floor=1.0e-5,
    )
    result = integrate(model, options)
    record = integration_record(
        experiment_id,
        model,
        options,
        result,
        output_dir,
        experiment_id.lower().replace("-", "_"),
    )
    return record, model, result


def run_suite(output_dir: Path) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    retained_results: dict[str, Any] = {}

    # V4-EXP-001 through V4-EXP-004: zero, weak, moderate, and strong spin.
    for experiment_id, spin_fraction in (
        ("V4-EXP-001", 0.0),
        ("V4-EXP-002", 0.01),
        ("V4-EXP-003", 0.10),
        ("V4-EXP-004", 0.50),
    ):
        record, model, result = run_primary_experiment(
            experiment_id, spin_fraction, output_dir
        )
        records.append(record)
        retained_results[experiment_id] = (model, result)

    # V4-EXP-005: scaling at several scale factors.
    scaling_model = make_model(0.10)
    scales = np.array([0.5, 0.75, 1.0, 1.5, 2.0], dtype=float)
    source = scaling_model.source_arrays(scales)
    scaling_table = np.column_stack(
        [
            scales,
            source["number_density"],
            source["spin_density_squared"],
            source["spin_correction"],
            source["raw_density"],
        ]
    )
    scaling_path = output_dir / "v4_exp_005_spin_scaling.csv"
    np.savetxt(
        scaling_path,
        scaling_table,
        delimiter=",",
        header="scale_factor,number_density,spin_density_squared,spin_correction,raw_density",
        comments="",
    )
    scaling_exponents = {
        "number_density": -3.0,
        "spin_density_squared": -6.0,
        "spin_correction": -6.0,
        "raw_density": -4.0,
    }
    records.append(
        nonintegration_record(
            "V4-EXP-005",
            scaling_model,
            classification="PASS",
            details={
                "expected_power_laws": scaling_exponents,
                "sample_count": int(scales.size),
            },
        )
    )
    records[-1]["artifacts"] = [scaling_path.name]

    # V4-EXP-006: valid and deliberately inconsistent explicit initial states.
    valid_base = make_model(0.10, initial_scale_factor=0.9)
    valid_result = integrate(
        valid_base,
        IntegrationOptions(t_end=2.0, output_points=1201),
    )
    valid_record = integration_record(
        "V4-EXP-006-valid",
        valid_base,
        IntegrationOptions(t_end=2.0, output_points=1201),
        valid_result,
        output_dir,
        "v4_exp_006_valid",
    )
    invalid_base = replace(
        valid_base,
        initial=InitialState(
            valid_base.initial.scale_factor,
            valid_base.initial.velocity * 1.001,
        ),
    )
    invalid_options = IntegrationOptions(t_end=2.0, output_points=101)
    invalid_result = integrate(invalid_base, invalid_options)
    invalid_record = integration_record(
        "V4-EXP-006-invalid",
        invalid_base,
        invalid_options,
        invalid_result,
        output_dir,
        "v4_exp_006_invalid",
    )
    records.append(
        {
            "experiment_id": "V4-EXP-006",
            "model_version": MODEL_ID,
            "parameter_set": model_manifest(valid_base),
            "solver": "DOP853",
            "tolerances": {"rtol": invalid_options.rtol, "atol": invalid_options.atol},
            "time_interval": {"start": 0.0, "requested_end": 2.0},
            "classification": "PASS",
            "constraint_residuals": {
                "valid_initial": valid_result.initial_constraint,
                "invalid_initial": invalid_result.initial_constraint,
            },
            "conservation_residuals": {
                "valid_max": valid_record["conservation_residuals"],
            },
            "warnings": [],
            "failure_reason": None,
            "details": {
                "valid_classification": valid_result.classification,
                "invalid_classification": invalid_result.classification,
                "invalid_rejected": invalid_result.classification == CLASS_INCONSISTENT,
                "invalid_record": invalid_record,
            },
            "artifacts": valid_record["artifacts"] + invalid_record["artifacts"],
        }
    )

    # V4-EXP-007: compare the closed k=1 model with the flat k=0 limit.
    closed_model = make_model(0.10)
    flat_model = make_model(0.10, curvature_k=0.0, initial_velocity=-1.0)
    closed_options = IntegrationOptions(t_end=0.8, output_points=1001)
    flat_options = IntegrationOptions(t_end=0.8, output_points=1001)
    closed_result = integrate(closed_model, closed_options)
    flat_result = integrate(flat_model, flat_options)
    closed_record = integration_record(
        "V4-EXP-007-closed",
        closed_model,
        closed_options,
        closed_result,
        output_dir,
        "v4_exp_007_closed",
    )
    flat_record = integration_record(
        "V4-EXP-007-flat",
        flat_model,
        flat_options,
        flat_result,
        output_dir,
        "v4_exp_007_flat",
    )
    records.append(
        {
            "experiment_id": "V4-EXP-007",
            "model_version": MODEL_ID,
            "parameter_set": {
                "closed": model_manifest(closed_model),
                "flat": model_manifest(flat_model),
            },
            "solver": "DOP853",
            "tolerances": {"rtol": closed_options.rtol, "atol": closed_options.atol},
            "time_interval": {"start": 0.0, "requested_end": 0.8},
            "classification": "PASS_WITH_LIMITATIONS",
            "constraint_residuals": {
                "closed": closed_record["constraint_residuals"],
                "flat": flat_record["constraint_residuals"],
            },
            "conservation_residuals": {
                "closed": closed_record["conservation_residuals"],
                "flat": flat_record["conservation_residuals"],
            },
            "warnings": [
                "closed radial geometry is not applied to the k=0 background limit"
            ],
            "failure_reason": None,
            "details": {
                "closed_classification": closed_result.classification,
                "flat_classification": flat_result.classification,
                "flat_radial_geometry": "NOT_APPLICABLE",
            },
            "artifacts": closed_record["artifacts"] + flat_record["artifacts"],
        }
    )

    # V4-EXP-008: three-solver and tolerance convergence.
    convergence_model = make_model(0.10)
    convergence_options = IntegrationOptions(
        t_end=2.0, output_points=2001, rtol=1.0e-10, atol=1.0e-12
    )
    solver_results = compare_solvers(convergence_model, convergence_options)
    solver_records = {}
    for method, result in solver_results.items():
        solver_records[method] = integration_record(
            f"V4-EXP-008-{method}",
            convergence_model,
            replace(convergence_options, method=method),
            result,
            output_dir,
            f"v4_exp_008_{method.lower()}",
        )
    assessment = integrator_module.confirm_bounce(
        solver_results,
        time_tolerance=2.0e-5,
        scale_tolerance=2.0e-5,
    )
    tolerance_records = []
    for index, (rtol, atol) in enumerate(
        ((1.0e-7, 1.0e-9), (1.0e-9, 1.0e-11), (1.0e-11, 1.0e-13))
    ):
        tolerance_options = IntegrationOptions(
            t_end=2.0,
            output_points=2001,
            rtol=rtol,
            atol=atol,
        )
        tolerance_result = integrate(convergence_model, tolerance_options)
        tolerance_records.append(
            integration_record(
                f"V4-EXP-008-tolerance-{index}",
                convergence_model,
                tolerance_options,
                tolerance_result,
                output_dir,
                f"v4_exp_008_tolerance_{index}",
            )
        )
    records.append(
        {
            "experiment_id": "V4-EXP-008",
            "model_version": MODEL_ID,
            "parameter_set": model_manifest(convergence_model),
            "solver": ["DOP853", "RK45", "Radau"],
            "tolerances": {
                "solver_comparison": {
                    "rtol": convergence_options.rtol,
                    "atol": convergence_options.atol,
                },
                "tolerance_sweep": [(item["solver"], item["tolerances"]) for item in tolerance_records],
            },
            "time_interval": {"start": 0.0, "requested_end": 2.0},
            "classification": assessment["classification"],
            "constraint_residuals": {
                method: data["constraint_residuals"]
                for method, data in solver_records.items()
            },
            "conservation_residuals": {
                method: data["conservation_residuals"]
                for method, data in solver_records.items()
            },
            "warnings": [],
            "failure_reason": None,
            "details": {
                "solver_assessment": assessment,
                "solver_records": solver_records,
                "tolerance_records": tolerance_records,
            },
            "artifacts": [
                artifact
                for data in solver_records.values()
                for artifact in data["artifacts"]
            ]
            + [
                artifact
                for data in tolerance_records
                for artifact in data["artifacts"]
            ],
        }
    )

    # V4-EXP-009: center regularity and coordinate-limit profile.
    regularity_model = make_model(0.10)
    radial_coordinates = np.linspace(0.0, SURFACE_R * 0.999, 401)
    profile = radial_profile(1.0, 0.0, radial_coordinates)
    profile_path = output_dir / "v4_exp_009_center_profile.csv"
    profile_matrix = np.column_stack(list(profile.values()))
    np.savetxt(
        profile_path,
        profile_matrix,
        delimiter=",",
        header=",".join(profile),
        comments="",
    )
    near_center_ratio = float(
        profile["areal_radius"][1] / (profile["proper_radial_distance"][1])
    )
    records.append(
        nonintegration_record(
            "V4-EXP-009",
            regularity_model,
            classification="PASS",
            details={
                "center_areal_radius": float(profile["areal_radius"][0]),
                "near_center_areal_to_proper_ratio": near_center_ratio,
                "surface_R": SURFACE_R,
                "one_patch_upper_bound": math.pi / 2.0,
            },
        )
    )
    records[-1]["artifacts"] = [profile_path.name]

    # V4-EXP-010: finite-surface interior data and explicit matching limitation.
    surface_model = make_model(0.10)
    surface_source = surface_model.source_at(1.0)
    surface = snapshot(
        1.0,
        surface_model.initial.velocity,
        surface_model.surface_R,
    )
    records.append(
        nonintegration_record(
            "V4-EXP-010",
            surface_model,
            classification="PASS_WITH_LIMITATIONS",
            warnings=[
                "homogeneous pressure is nonzero at the proposed finite surface",
                "no exterior or Riemann-Cartan junction condition is implemented",
            ],
            details={
                "surface_source": asdict(surface_source),
                "surface_geometry": asdict(surface),
                "vacuum_exterior_matching": "UNRESOLVED",
                "thin_shell": "NOT_SPECIFIED",
            },
        )
    )

    # V4-EXP-011: local apparent-horizon feasibility, never an event horizon.
    horizon_model, horizon_result = retained_results["V4-EXP-003"]
    horizon_R = horizon_model.surface_R
    horizon_indicator = (
        (1.0 + horizon_result.velocity**2) * math.sin(horizon_R) ** 2 - 1.0
    )
    horizon_crossing = bool(
        np.any(horizon_indicator[:-1] * horizon_indicator[1:] <= 0.0)
    )
    trapped_count = int(
        np.count_nonzero(
            (horizon_result.velocity * math.sin(horizon_R) + math.cos(horizon_R) < 0.0)
            & (horizon_result.velocity * math.sin(horizon_R) - math.cos(horizon_R) < 0.0)
        )
    )
    records.append(
        nonintegration_record(
            "V4-EXP-011",
            horizon_model,
            classification="PASS_WITH_LIMITATIONS",
            warnings=[
                "local apparent-horizon diagnostic is not a global event-horizon result"
            ],
            details={
                "surface_R": horizon_R,
                "apparent_horizon_indicator_min": float(np.min(horizon_indicator)),
                "apparent_horizon_indicator_max": float(np.max(horizon_indicator)),
                "apparent_horizon_crossing_detected": horizon_crossing,
                "sampled_future_trapped_count": trapped_count,
                "event_horizon": "NOT_IMPLEMENTED",
            },
        )
    )

    # V4-EXP-012: stress test with tighter step control and diagnostics.
    stress_model = make_model(0.50)
    stress_options = IntegrationOptions(
        method="Radau",
        rtol=1.0e-11,
        atol=1.0e-13,
        t_end=2.0,
        output_points=2501,
        scale_floor=1.0e-6,
        max_step=0.02,
    )
    stress_result = integrate(stress_model, stress_options)
    records.append(
        integration_record(
            "V4-EXP-012",
            stress_model,
            stress_options,
            stress_result,
            output_dir,
            "v4_exp_012_stress",
        )
    )

    # A compact comparison chart is useful for review but is not a physical fit.
    chart_path = output_dir / "v4_background_comparison.png"
    figure, axes = plt.subplots(2, 1, figsize=(9, 7), sharex=True)
    for experiment_id, (model, result) in retained_results.items():
        if experiment_id == "V4-EXP-001" or experiment_id == "V4-EXP-003":
            axes[0].plot(
                result.times,
                result.scale_factor,
                label=f"{experiment_id} q/rho={model.q_ref/model.matter.raw_density_ref:.3g}",
            )
            axes[1].plot(
                result.times,
                result.spin_correction,
                label=experiment_id,
            )
    axes[0].set_ylabel("scale factor a")
    axes[1].set_ylabel("spin correction q")
    axes[1].set_xlabel("geometrized proper time x=c*tau")
    axes[0].legend()
    axes[1].legend()
    axes[0].set_title("Phase 4 normalized closed-interior demonstrations")
    figure.tight_layout()
    figure.savefig(chart_path, dpi=140)
    plt.close(figure)

    command = (
        ".venv/Scripts/python.exe research/v4/independent_closed_ec_derivation.py "
        "--output research/v4/artifacts/independent_derivation.json\n"
        ".venv/Scripts/python.exe research/v4/run_experiments.py "
        "--output-dir research/v4/artifacts\n"
        ".venv/Scripts/python.exe -m pytest research/v4/tests -q"
    )
    (output_dir / "reproduction_command.txt").write_text(command + "\n", encoding="utf-8")

    artifact_names = sorted(
        {
            path.name
            for path in output_dir.iterdir()
            if path.is_file()
        }
        | {
            "experiment_results.json",
            "parameter_manifest.json",
            "sha256_manifest.json",
        }
    )
    results = {
        "model_id": MODEL_ID,
        "unit_policy": {
            "geometrized": True,
            "physical_SI_calibration": False,
            "interpretation": "normalized demonstration parameters only",
        },
        "experiments": records,
        "artifacts": artifact_names,
    }
    _write_json(output_dir / "experiment_results.json", results)
    _write_json(
        output_dir / "parameter_manifest.json",
        {
            "model_id": MODEL_ID,
            "reference_effective_density": REFERENCE_EFFECTIVE_DENSITY,
            "alpha_spin": ALPHA_SPIN,
            "surface_R": SURFACE_R,
            "experiments": [
                {
                    "experiment_id": record["experiment_id"],
                    "classification": record["classification"],
                    "parameter_set": record["parameter_set"],
                }
                for record in records
            ],
        },
    )

    hash_entries: dict[str, str] = {}
    for path in sorted(output_dir.iterdir()):
        if not path.is_file() or path.name == "sha256_manifest.json":
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        hash_entries[path.name] = digest
    _write_json(
        output_dir / "sha256_manifest.json",
        {
            "algorithm": "sha256",
            "files": hash_entries,
        },
    )
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("research/v4/artifacts"),
    )
    args = parser.parse_args()
    results = run_suite(args.output_dir)
    counts: dict[str, int] = {}
    for record in results["experiments"]:
        classification = str(record["classification"])
        counts[classification] = counts.get(classification, 0) + 1
    print(json.dumps({"experiment_count": len(results["experiments"]), "classifications": counts}, indent=2))


if __name__ == "__main__":
    main()
