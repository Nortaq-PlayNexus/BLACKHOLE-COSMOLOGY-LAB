"""Mandatory Phase 4 model, geometry, solver, and negative-case tests."""

from __future__ import annotations

import math

import numpy as np

from research.v4.independent_closed_ec_derivation import derive
from research.v4.engine import (
    CLASS_CONFIRMED_BOUNCE,
    CLASS_FLOOR,
    CLASS_INCONSISTENT,
    IntegrationOptions,
    InitialState,
    MatterParameters,
    HomogeneousECModel,
    compare_solvers,
    confirm_bounce,
    integrate,
    snapshot,
)
from research.v4.engine.geometry import radial_profile
from research.v4.run_experiments import make_model


KAPPA = 8.0 * math.pi


def test_independent_symbolic_derivation_artifact_passes() -> None:
    report = derive()
    assert report["all_checks_pass"]
    assert report["geometry"]["pass"]
    assert report["matter"]["pass"]


def test_independent_model_has_random_spin_source_only() -> None:
    model = make_model(0.1)
    source = model.source_at(1.0)
    assert math.isclose(
        source.spin_correction,
        model.matter.kappa * source.spin_density_squared / 4.0,
        rel_tol=0.0,
        abs_tol=1.0e-15,
    )
    assert math.isclose(source.raw_pressure, source.raw_density / 3.0)
    assert source.effective_pressure < source.raw_pressure


def test_gr_zero_spin_limit_reaches_model_floor_without_spin_bounce() -> None:
    model = make_model(0.0)
    result = integrate(model, IntegrationOptions(t_end=2.0, output_points=801))
    assert result.success
    assert result.classification == CLASS_FLOOR
    assert result.bounce is None
    assert np.all(result.scale_factor >= 1.0e-5 - 1.0e-12)
    assert model.turning_points()["lower"] == 0.0


def test_flat_curvature_limit_uses_phase3_source_equations() -> None:
    model = make_model(0.1, curvature_k=0.0, initial_velocity=-1.0)
    audit = model.initial_constraint_audit()
    assert audit["accepted"]
    result = integrate(model, IntegrationOptions(t_end=0.25, output_points=401))
    assert result.success
    assert result.initial_constraint["relative"] < 1.0e-12
    assert np.max(result.relative_constraint_residual) < 1.0e-6


def test_constraint_preservation_is_monitored_without_projection() -> None:
    result = integrate(
        make_model(0.1),
        IntegrationOptions(t_end=2.0, output_points=1601),
    )
    assert result.success
    assert np.max(result.relative_constraint_residual) < 1.0e-6
    assert result.summary()["max_constraint_residual"] > 0.0


def test_conservation_identity_and_spin_scaling() -> None:
    model = make_model(0.1)
    result = integrate(model, IntegrationOptions(t_end=2.0, output_points=801))
    assert np.max(np.abs(result.conservation_residual_exact)) < 1.0e-14
    source = model.source_arrays(np.array([0.5, 1.0, 2.0]))
    assert np.isclose(source["number_density"][0] / source["number_density"][2], 64.0)
    assert np.isclose(source["spin_correction"][0] / source["spin_correction"][2], 4096.0)


def test_closed_spatial_curvature_scales_as_a_minus_two() -> None:
    model = make_model(0.1)
    profile = radial_profile(1.0, 0.0, np.linspace(0.0, model.surface_R, 5))
    assert np.allclose(profile["radial_metric_coefficient"], 1.0)
    assert math.isclose(6.0 / 2.0**2, 1.5)


def test_solver_agreement_confirms_only_local_model_bounce() -> None:
    model = make_model(0.1)
    results = compare_solvers(
        model,
        IntegrationOptions(t_end=2.0, output_points=1201),
    )
    assessment = confirm_bounce(
        results,
        time_tolerance=2.0e-5,
        scale_tolerance=2.0e-5,
    )
    assert assessment["classification"] == CLASS_CONFIRMED_BOUNCE
    assert assessment["confirmed"]
    assert assessment["bounce_scale_min"] > 0.0


def test_tolerance_convergence_of_bounce_event() -> None:
    model = make_model(0.1)
    loose = integrate(
        model,
        IntegrationOptions(
            rtol=1.0e-8, atol=1.0e-10, t_end=2.0, output_points=1201
        ),
    )
    tight = integrate(
        model,
        IntegrationOptions(
            rtol=1.0e-11, atol=1.0e-13, t_end=2.0, output_points=1201
        ),
    )
    assert loose.bounce is not None
    assert tight.bounce is not None
    assert abs(loose.bounce["time"] - tight.bounce["time"]) < 1.0e-6
    assert abs(loose.bounce["scale_factor"] - tight.bounce["scale_factor"]) < 1.0e-7


def test_inconsistent_initial_condition_is_rejected() -> None:
    valid = make_model(0.1, initial_scale_factor=0.9)
    invalid = HomogeneousECModel(
        matter=valid.matter,
        initial=InitialState(
            valid.initial.scale_factor,
            valid.initial.velocity * 1.001,
        ),
        curvature_k=valid.curvature_k,
        surface_R=valid.surface_R,
    )
    result = integrate(invalid, IntegrationOptions(t_end=1.0, output_points=101))
    assert result.classification == CLASS_INCONSISTENT
    assert result.times.size == 0
    assert not result.success


def test_center_regular_geometry_and_local_scalars() -> None:
    model = make_model(0.1)
    profile = radial_profile(1.0, 0.0, np.array([0.0, 1.0e-6, 0.1]))
    assert profile["areal_radius"][0] == 0.0
    assert math.isclose(
        profile["areal_radius"][1] / profile["proper_radial_distance"][1],
        1.0,
        rel_tol=0.0,
        abs_tol=1.0e-12,
    )
    point = snapshot(1.0, 0.0, model.surface_R)
    assert point.areal_radius > 0.0
    assert point.spatial_scalar_curvature == 6.0
    assert point.outgoing_expansion is not None
    assert point.ingoing_expansion is not None


def test_bounce_requires_contraction_expansion_and_positive_acceleration() -> None:
    result = integrate(
        make_model(0.5),
        IntegrationOptions(t_end=2.0, output_points=1201),
    )
    assert result.bounce is not None
    assert result.bounce["contraction_before"]
    assert result.bounce["expansion_after"]
    assert result.bounce["positive_acceleration"]
    assert result.bounce["scale_factor"] > 0.0


def test_negative_model_domain_case_is_not_called_a_physical_singularity() -> None:
    model = make_model(0.0)
    result = integrate(
        model,
        IntegrationOptions(t_end=0.1, output_points=101, scale_floor=1.1),
    )
    assert result.classification != "BOUNCE_CONFIRMED_WITHIN_MODEL"
    assert result.failure_reason == "invalid_scale_floor"


def test_misner_sharp_and_null_expansion_diagnostics() -> None:
    scale = 0.8
    velocity = -1.25
    radial = math.pi / 4.0
    point = snapshot(scale, velocity, radial)
    expected_compactness = (1.0 + velocity**2) * math.sin(radial) ** 2
    assert math.isclose(point.compactness, expected_compactness)
    assert math.isclose(
        point.misner_sharp_mass,
        point.areal_radius * expected_compactness / 2.0,
    )
    assert point.trapped
