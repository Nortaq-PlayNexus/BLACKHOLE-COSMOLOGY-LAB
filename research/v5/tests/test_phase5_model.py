"""Validation and negative-case tests for the Phase 5 reduced prototype."""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import numpy as np

from research.v4.engine.geometry import snapshot as phase4_snapshot
from research.v4.run_experiments import make_model
from research.v5.engine import (
    CLASS_FAIL,
    CLASS_OUTSIDE_DOMAIN,
    CLASS_PASS_LIMITATIONS,
    CLASS_UNRESOLVED,
    MatterClosure,
    build_initial_data,
    intrinsic_scalar_curvature,
    misner_sharp_mass,
    null_expansions,
)
from research.v5.independent_spherical_derivation import derive


ROOT = Path(__file__).resolve().parents[3]
ARTIFACTS = ROOT / "research" / "v5" / "artifacts"


def test_independent_spherical_symbolic_checks_pass() -> None:
    report = derive()
    assert report["all_checks_pass"]
    assert report["geometry"]["pass"]
    assert report["conservation"]["pass"]
    assert report["homogeneous_limit"]["pass"]


def test_zero_spin_gr_limit_is_regular_without_spin_source() -> None:
    result = build_initial_data(
        matter=MatterClosure(spin_fraction=0.0),
        points=401,
    )
    assert result.classification == CLASS_PASS_LIMITATIONS
    assert np.allclose(result.number_density, 0.0)
    assert np.allclose(result.spin_correction, 0.0)
    assert result.summary()["max_residuals"]["hamiltonian"] < 1.0e-6


def test_homogeneous_limit_matches_phase4_local_geometry() -> None:
    spin_fraction = 0.10
    result = build_initial_data(
        matter=MatterClosure(spin_fraction=spin_fraction),
        points=401,
    )
    phase4_model = make_model(spin_fraction)
    phase4_point = phase4_snapshot(1.0, 0.0, math.pi / 4.0)
    assert np.allclose(result.U, np.sqrt(1.0 - result.radius**2), atol=3.0e-6)
    assert np.allclose(result.lapse, 1.0)
    assert math.isclose(
        result.effective_density[0],
        phase4_model.source_at(1.0).effective_density,
        rel_tol=0.0,
        abs_tol=1.0e-14,
    )
    assert math.isclose(
        result.mass[-1],
        phase4_point.misner_sharp_mass,
        rel_tol=0.0,
        abs_tol=5.0e-6,
    )
    assert math.isclose(
        result.chi[-1],
        1.0 - phase4_point.compactness,
        rel_tol=0.0,
        abs_tol=5.0e-6,
    )


def test_flat_curvature_reference_is_zero() -> None:
    radius = np.linspace(0.0, 0.7, 101)
    U = np.ones_like(radius)
    U_r = np.zeros_like(radius)
    curvature = intrinsic_scalar_curvature(
        radius, U, U_r, center_limit=0.0
    )
    assert np.allclose(curvature, 0.0)


def test_center_regular_profiles_have_even_limits() -> None:
    result = build_initial_data(
        profile="central_density",
        parameters={"velocity_scale": -0.2},
    )
    assert result.radius[0] == 0.0
    assert result.velocity[0] == 0.0
    assert math.isclose(result.U[0], 1.0, abs_tol=1.0e-12)
    assert math.isfinite(result.spatial_curvature[0])
    assert result.metadata["matter_status"]["full_spin_current_transport"] == (
        CLASS_UNRESOLVED
    )


def test_radial_hamiltonian_constraint_is_preserved() -> None:
    result = build_initial_data(
        profile="central_density",
        parameters={"velocity_scale": -0.2, "velocity_shape": 0.2},
    )
    assert result.classification == CLASS_PASS_LIMITATIONS
    assert (
        result.summary()["max_residuals"]["hamiltonian"] < 1.0e-6
    )


def test_mixed_radial_temporal_constraint_is_explicitly_checked() -> None:
    result = build_initial_data(
        profile="fermion_number",
        parameters={"velocity_scale": -0.2},
    )
    assert np.max(np.abs(result.residuals["mixed_radial_temporal"])) == 0.0


def test_matter_and_scalar_spin_conservation_closure() -> None:
    result = build_initial_data(
        profile="spin_correction",
        parameters={"velocity_scale": -0.2},
    )
    assert np.max(np.abs(result.residuals["raw_number_conservation"])) == 0.0
    assert np.max(np.abs(result.residuals["effective_energy_conservation"])) < 1.0e-12
    assert np.max(np.abs(result.residuals["scalar_spin_evolution"])) == 0.0
    assert result.metadata["matter_status"]["local_isotropic_average"] == (
        CLASS_PASS_LIMITATIONS
    )


def test_radial_grid_convergence_reduces_mass_discretization_error() -> None:
    coarse = build_initial_data(
        profile="central_density",
        points=101,
        parameters={"velocity_scale": -0.2},
    )
    fine = build_initial_data(
        profile="central_density",
        points=401,
        parameters={"velocity_scale": -0.2},
    )
    coarse_error = coarse.summary()["max_residuals"]["mass_consistency"]
    fine_error = fine.summary()["max_residuals"]["mass_consistency"]
    assert fine_error < coarse_error
    assert abs(coarse.mass[-1] - fine.mass[-1]) < 1.0e-5


def test_time_convergence_is_not_claimed_without_evolution() -> None:
    result = build_initial_data()
    assert result.metadata["time_resolution"].startswith(
        "NOT_APPLICABLE"
    )


def test_misner_sharp_mass_profile_consistency() -> None:
    result = build_initial_data(
        profile="central_density",
        parameters={"velocity_scale": -0.3},
    )
    mass = misner_sharp_mass(result.radius, result.U, result.velocity)
    assert np.allclose(mass, result.mass, equal_nan=True)
    interior = slice(2, -2)
    mass_r = np.gradient(result.mass, result.radius, edge_order=2)
    expected = (
        MatterClosure().kappa
        * result.effective_density
        * result.radius**2
        / 2.0
    )
    assert np.max(np.abs(mass_r[interior] - expected[interior])) < 1.0e-3


def test_null_expansion_identity_and_trapped_surface_condition() -> None:
    result = build_initial_data(
        profile="central_density",
        parameters={
            "velocity_scale": -0.5,
            "density_amplitude": 4.0,
            "density_width": 0.6,
        },
    )
    outgoing, ingoing = null_expansions(
        result.radius, result.U, result.velocity
    )
    noncenter = result.radius > 0.0
    assert np.allclose(
        outgoing[noncenter] * ingoing[noncenter],
        -4.0
        * result.chi[noncenter]
        / result.radius[noncenter] ** 2,
    )
    assert int(result.trapped.sum()) > 0


def test_apparent_horizon_is_local_chi_zero_not_event_horizon() -> None:
    result = build_initial_data(
        profile="central_density",
        parameters={
            "velocity_scale": -0.5,
            "density_amplitude": 4.0,
            "density_width": 0.6,
        },
    )
    assert result.summary()["minimum_chi"] < 0.0
    assert result.summary()["maximum_chi"] > 0.0
    assert result.metadata["horizon_status"]["event_horizon"] == (
        "NOT_IMPLEMENTED"
    )


def test_surface_taper_has_zero_local_pressure_but_no_complete_match() -> None:
    result = build_initial_data(
        profile="surface_taper",
        parameters={"velocity_scale": -0.2},
    )
    assert result.classification == CLASS_PASS_LIMITATIONS
    assert abs(result.effective_pressure[-1]) < 1.0e-14
    assert result.metadata["surface_status"] == "UNRESOLVED"


def test_radial_pressure_gradient_requires_lapse_and_preserves_momentum() -> None:
    result = build_initial_data(
        profile="pressure_gradient",
        parameters={"velocity_scale": -0.2},
    )
    assert result.classification == CLASS_PASS_LIMITATIONS
    assert np.max(np.abs(result.lapse - 1.0)) > 1.0e-4
    assert result.summary()["max_residuals"]["radial_momentum"] < 1.0e-12


def test_constraint_inconsistent_supplied_slice_is_rejected() -> None:
    result = build_initial_data(constraint_perturbation=0.02)
    assert result.classification == CLASS_FAIL
    assert result.failure_reason == (
        "hamiltonian_constraint_residual_exceeds_tolerance"
    )


def test_center_and_negative_density_cases_are_not_hidden() -> None:
    center = build_initial_data(profile="invalid_center")
    negative = build_initial_data(profile="invalid_negative_density")
    assert center.classification == CLASS_FAIL
    assert center.failure_reason == "center_regularity_failed"
    assert negative.classification == CLASS_OUTSIDE_DOMAIN
    assert negative.failure_reason == "negative_raw_density"


def test_full_spin_current_and_exterior_are_explicitly_unresolved() -> None:
    result = build_initial_data()
    assert result.metadata["matter_status"]["full_spin_current_transport"] == (
        CLASS_UNRESOLVED
    )
    assert result.metadata["surface_status"] == CLASS_UNRESOLVED
    assert result.metadata["curvature_status"]["four_dimensional_scalars"] == (
        "NOT_IMPLEMENTED"
    )


def test_random_spin_convention_is_not_dirac_branch() -> None:
    closure = MatterClosure(spin_fraction=0.1)
    assert math.isclose(closure.spin_alpha, closure.kappa / 32.0)
    result = build_initial_data(matter=closure)
    assert result.metadata["source_convention"] == (
        "random-spin/Weyssenhoff local isotropic average"
    )
    assert result.effective_pressure[0] < result.raw_pressure[0]


def test_reproducibility_manifest_matches_phase5_artifacts() -> None:
    manifest_path = ARTIFACTS / "sha256_manifest.json"
    assert manifest_path.is_file()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    failures: list[str] = []
    for name, expected in manifest["files"].items():
        path = ARTIFACTS / name
        if not path.is_file():
            failures.append(f"missing:{name}")
            continue
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            failures.append(f"hash:{name}")
    assert failures == []

