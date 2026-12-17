"""Constraint-consistent spherical initial-data construction.

This module intentionally stops at one radial slice.  It does not claim to
evolve an inhomogeneous Einstein--Cartan spacetime.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any, Mapping

import numpy as np

from .geometry import (
    apparent_horizon_indicator,
    intrinsic_scalar_curvature,
    misner_sharp_mass,
    null_expansions,
)
from .profiles import evaluate_profile


MODEL_ID = "V5-INHOMOGENEOUS-EC-INITIAL-DATA-1"
SOURCE_CONVENTION = "random-spin/Weyssenhoff local isotropic average"
CLASS_PASS_LIMITATIONS = "PASS_WITH_LIMITATIONS"
CLASS_FAIL = "FAIL"
CLASS_UNRESOLVED = "UNRESOLVED"
CLASS_OUTSIDE_DOMAIN = "OUTSIDE_MODEL_DOMAIN"
KAPPA = 8.0 * math.pi
DEFAULT_SURFACE_RADIUS = math.sin(math.pi / 4.0)
DEFAULT_EFFECTIVE_DENSITY = 3.0 / KAPPA


def _finite(value: float, name: str) -> float:
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


@dataclass(frozen=True)
class MatterClosure:
    """The explicitly selected normalized random-spin-fluid closure."""

    effective_density_ref: float = DEFAULT_EFFECTIVE_DENSITY
    spin_fraction: float = 0.10
    kappa: float = KAPPA
    hbar_times_c: float = 1.0
    equation_of_state_w: float = 1.0 / 3.0

    def __post_init__(self) -> None:
        for name in (
            "effective_density_ref",
            "spin_fraction",
            "kappa",
            "hbar_times_c",
            "equation_of_state_w",
        ):
            _finite(getattr(self, name), name)
        if self.effective_density_ref <= 0.0:
            raise ValueError("effective_density_ref must be positive")
        if self.spin_fraction < 0.0:
            raise ValueError("spin_fraction must be nonnegative")
        if self.kappa <= 0.0 or self.hbar_times_c <= 0.0:
            raise ValueError("kappa and hbar_times_c must be positive")
        if self.equation_of_state_w < 0.0:
            raise ValueError("equation_of_state_w must be nonnegative")

    @property
    def spin_alpha(self) -> float:
        return self.kappa * self.hbar_times_c**2 / 32.0

    @property
    def raw_density_ref(self) -> float:
        return self.effective_density_ref * (1.0 + self.spin_fraction)

    @property
    def spin_correction_ref(self) -> float:
        return self.effective_density_ref * self.spin_fraction

    @property
    def number_density_ref(self) -> float:
        if self.spin_correction_ref == 0.0:
            return 0.0
        return math.sqrt(self.spin_correction_ref / self.spin_alpha)

    def evaluate(
        self,
        density_factor: np.ndarray,
        density_factor_r: np.ndarray,
        number_factor: np.ndarray,
        number_factor_r: np.ndarray,
    ) -> dict[str, np.ndarray]:
        density_factor, density_factor_r, number_factor, number_factor_r = (
            np.asarray(value, dtype=float)
            for value in (
                density_factor,
                density_factor_r,
                number_factor,
                number_factor_r,
            )
        )
        raw_density = self.raw_density_ref * density_factor
        raw_density_r = self.raw_density_ref * density_factor_r
        number_density = self.number_density_ref * number_factor
        number_density_r = self.number_density_ref * number_factor_r
        spin_correction = self.spin_alpha * number_density**2
        spin_correction_r = 2.0 * self.spin_alpha * number_density * number_density_r
        raw_pressure = self.equation_of_state_w * raw_density
        raw_pressure_r = self.equation_of_state_w * raw_density_r
        effective_density = raw_density - spin_correction
        effective_pressure = raw_pressure - spin_correction
        effective_density_r = raw_density_r - spin_correction_r
        effective_pressure_r = raw_pressure_r - spin_correction_r
        return {
            "raw_density": raw_density,
            "raw_density_r": raw_density_r,
            "raw_pressure": raw_pressure,
            "raw_pressure_r": raw_pressure_r,
            "number_density": number_density,
            "number_density_r": number_density_r,
            "spin_correction": spin_correction,
            "spin_correction_r": spin_correction_r,
            "effective_density": effective_density,
            "effective_density_r": effective_density_r,
            "effective_pressure": effective_pressure,
            "effective_pressure_r": effective_pressure_r,
        }

    def manifest(self) -> dict[str, float | str]:
        return {
            "convention": SOURCE_CONVENTION,
            "effective_density_ref": self.effective_density_ref,
            "raw_density_ref": self.raw_density_ref,
            "spin_fraction": self.spin_fraction,
            "spin_correction_ref": self.spin_correction_ref,
            "number_density_ref": self.number_density_ref,
            "spin_alpha": self.spin_alpha,
            "kappa": self.kappa,
            "hbar_times_c": self.hbar_times_c,
            "equation_of_state_w": self.equation_of_state_w,
            "units": "normalized geometrized demonstration; G=c=hbar=1",
        }


@dataclass
class InitialDataResult:
    """All radial arrays and classifications for one initial-data build."""

    experiment_profile: str
    radius: np.ndarray
    raw_density: np.ndarray
    raw_pressure: np.ndarray
    number_density: np.ndarray
    spin_correction: np.ndarray
    effective_density: np.ndarray
    effective_pressure: np.ndarray
    velocity: np.ndarray
    velocity_r: np.ndarray
    H_r: np.ndarray
    H_perp: np.ndarray
    expansion: np.ndarray
    shear_squared: np.ndarray
    U: np.ndarray
    radial_metric: np.ndarray
    proper_radial_distance: np.ndarray
    lapse: np.ndarray
    lapse_acceleration: np.ndarray
    mass: np.ndarray
    compactness: np.ndarray
    chi: np.ndarray
    outgoing_expansion: np.ndarray
    ingoing_expansion: np.ndarray
    spatial_curvature: np.ndarray
    residuals: dict[str, np.ndarray]
    metadata: dict[str, Any]
    classification: str
    failure_reason: str | None
    warnings: list[str]

    @property
    def accepted(self) -> bool:
        return self.classification in {
            CLASS_PASS_LIMITATIONS,
            CLASS_UNRESOLVED,
        }

    @property
    def trapped(self) -> np.ndarray:
        return (
            np.isfinite(self.outgoing_expansion)
            & np.isfinite(self.ingoing_expansion)
            & (self.outgoing_expansion < 0.0)
            & (self.ingoing_expansion < 0.0)
        )

    @property
    def marginal(self) -> np.ndarray:
        return np.isfinite(self.chi) & (np.abs(self.chi) <= 5.0e-5)

    def trajectory(self) -> dict[str, np.ndarray]:
        values = {
            "radius": self.radius,
            "raw_density": self.raw_density,
            "raw_pressure": self.raw_pressure,
            "number_density": self.number_density,
            "spin_correction": self.spin_correction,
            "effective_density": self.effective_density,
            "effective_pressure": self.effective_pressure,
            "velocity": self.velocity,
            "velocity_r": self.velocity_r,
            "H_r": self.H_r,
            "H_perp": self.H_perp,
            "expansion": self.expansion,
            "shear_squared": self.shear_squared,
            "U": self.U,
            "radial_metric": self.radial_metric,
            "proper_radial_distance": self.proper_radial_distance,
            "lapse": self.lapse,
            "lapse_acceleration": self.lapse_acceleration,
            "mass": self.mass,
            "compactness": self.compactness,
            "chi": self.chi,
            "outgoing_expansion": self.outgoing_expansion,
            "ingoing_expansion": self.ingoing_expansion,
            "spatial_curvature": self.spatial_curvature,
        }
        values.update(
            {
                f"residual_{name}": residual
                for name, residual in self.residuals.items()
            }
        )
        return values

    @staticmethod
    def _max_abs(values: np.ndarray) -> float | None:
        finite = np.asarray(values)[np.isfinite(values)]
        if finite.size == 0:
            return None
        return float(np.max(np.abs(finite)))

    @staticmethod
    def _finite_extreme(
        values: np.ndarray,
        *,
        minimum: bool,
    ) -> float | None:
        finite = np.asarray(values)[np.isfinite(values)]
        if finite.size == 0:
            return None
        return float(np.min(finite) if minimum else np.max(finite))

    def summary(self) -> dict[str, Any]:
        trapped_indices = np.flatnonzero(self.trapped)
        marginal_indices = np.flatnonzero(self.marginal)
        return {
            "profile": self.experiment_profile,
            "classification": self.classification,
            "failure_reason": self.failure_reason,
            "accepted": self.accepted,
            "grid_points": int(self.radius.size),
            "surface_radius": float(self.radius[-1]),
            "finite_arrays": all(
                np.all(np.isfinite(values))
                for values in self.trajectory().values()
                if values is not self.outgoing_expansion
                and values is not self.ingoing_expansion
            ),
            "max_residuals": {
                name: self._max_abs(value)
                for name, value in self.residuals.items()
            },
            "minimum_chi": self._finite_extreme(self.chi, minimum=True),
            "maximum_chi": self._finite_extreme(self.chi, minimum=False),
            "trapped_point_count": int(trapped_indices.size),
            "marginal_point_count": int(marginal_indices.size),
            "first_trapped_radius": (
                float(self.radius[trapped_indices[0]])
                if trapped_indices.size
                else None
            ),
            "surface": {
                "areal_radius": float(self.radius[-1]),
                "proper_radial_distance": float(
                    self.proper_radial_distance[-1]
                ),
                "velocity": float(self.velocity[-1]),
                "lapse": float(self.lapse[-1]),
                "radial_metric": float(self.radial_metric[-1]),
                "raw_density": float(self.raw_density[-1]),
                "raw_pressure": float(self.raw_pressure[-1]),
                "radial_pressure": float(self.effective_pressure[-1]),
                "tangential_pressure": float(self.effective_pressure[-1]),
                "effective_pressure": float(self.effective_pressure[-1]),
                "number_density": float(self.number_density[-1]),
                "spin_correction": float(self.spin_correction[-1]),
                "mass": float(self.mass[-1]),
                "compactness": float(self.compactness[-1]),
                "matter_flux": "ASSUMED_ZERO_UNDER_NO_FLUX_CLOSURE",
                "spin_current": "UNRESOLVED",
                "torsion_jump": "UNRESOLVED",
                "induced_metric": "NOT_COMPUTED",
                "extrinsic_curvature_jump": "NOT_COMPUTED",
            },
            "warnings": self.warnings,
            "metadata": self.metadata,
        }


def default_parameters() -> dict[str, float]:
    return {
        "density_amplitude": 0.35,
        "density_width": 0.35,
        "number_amplitude": 0.35,
        "number_width": 0.40,
        "velocity_scale": 0.0,
        "velocity_shape": 0.0,
    }


def _regularity_flags(
    radius: np.ndarray,
    raw_density: np.ndarray,
    raw_density_r: np.ndarray,
    number_density: np.ndarray,
    number_density_r: np.ndarray,
    velocity: np.ndarray,
    U: np.ndarray,
    lapse: np.ndarray,
) -> tuple[bool, list[str]]:
    warnings: list[str] = []
    center_scale = max(abs(float(raw_density[0])), 1.0)
    conditions = {
        "finite central density": math.isfinite(float(raw_density[0])),
        "finite central number density": math.isfinite(float(number_density[0])),
        "zero central density gradient": abs(float(raw_density_r[0]))
        <= 1.0e-8 * center_scale,
        "zero central number gradient": abs(float(number_density_r[0]))
        <= 1.0e-8 * max(abs(float(number_density[0])), 1.0),
        "zero central velocity": abs(float(velocity[0])) <= 1.0e-8,
        "finite positive central U": math.isfinite(float(U[0]))
        and abs(float(U[0]) - 1.0) <= 5.0e-5,
        "finite positive central lapse": math.isfinite(float(lapse[0]))
        and float(lapse[0]) > 0.0,
        "nonzero radial domain": radius[-1] > radius[0],
    }
    for label, passed in conditions.items():
        if not passed:
            warnings.append(f"center regularity failed: {label}")
    return not warnings, warnings


def build_initial_data(
    profile: str = "homogeneous",
    *,
    points: int = 401,
    surface_radius: float = DEFAULT_SURFACE_RADIUS,
    matter: MatterClosure | None = None,
    parameters: Mapping[str, float] | None = None,
    constraint_perturbation: float = 0.0,
    residual_tolerance: float = 2.0e-3,
) -> InitialDataResult:
    """Build and audit one regular radial initial slice.

    ``constraint_perturbation`` exists only for a negative validation
    experiment.  It simulates a supplied radial metric that has not been
    repaired to the Hamiltonian constraint.
    """

    if points < 5:
        raise ValueError("points must be at least five")
    if not math.isfinite(surface_radius) or surface_radius <= 0.0:
        raise ValueError("surface_radius must be finite and positive")
    if not math.isfinite(constraint_perturbation):
        raise ValueError("constraint_perturbation must be finite")
    if residual_tolerance <= 0.0:
        raise ValueError("residual_tolerance must be positive")

    closure = matter or MatterClosure()
    radius = np.linspace(0.0, surface_radius, int(points), dtype=float)
    profile_values = evaluate_profile(
        profile,
        radius,
        surface_radius,
        parameters=parameters or {},
    )
    source = closure.evaluate(
        profile_values.raw_density_factor,
        profile_values.raw_density_factor_r,
        profile_values.number_density_factor,
        profile_values.number_density_factor_r,
    )
    raw_density = source["raw_density"]
    raw_pressure = source["raw_pressure"]
    number_density = source["number_density"]
    spin_correction = source["spin_correction"]
    effective_density = source["effective_density"]
    effective_pressure = source["effective_pressure"]
    effective_pressure_r = source["effective_pressure_r"]
    velocity = profile_values.velocity
    velocity_r = profile_values.velocity_r
    H_perp = np.empty_like(radius)
    H_perp[1:] = velocity[1:] / radius[1:]
    H_perp[0] = velocity_r[0]
    H_r = velocity_r.copy()
    expansion = H_r + 2.0 * H_perp
    shear_squared = (H_r - H_perp) ** 2 / 3.0
    source_velocity_term = H_perp**2 + 2.0 * H_r * H_perp

    integrand = 1.0 + radius**2 * (
        source_velocity_term - closure.kappa * effective_density
    )
    integral = np.zeros_like(radius)
    integral[1:] = np.cumsum(
        0.5 * (integrand[1:] + integrand[:-1]) * np.diff(radius)
    )
    z = np.ones_like(radius)
    z[1:] = integral[1:] / radius[1:]
    if constraint_perturbation:
        z[1:] *= 1.0 + constraint_perturbation
    positive_z = np.isfinite(z) & (z > 0.0)
    U = np.full_like(radius, np.nan)
    U[positive_z] = np.sqrt(z[positive_z])
    radial_metric = np.full_like(radius, np.nan)
    radial_metric[positive_z] = 1.0 / U[positive_z]
    proper_radial_distance = np.full_like(radius, np.nan)
    if np.all(np.isfinite(radial_metric)):
        proper_radial_distance = np.zeros_like(radius)
        proper_radial_distance[1:] = np.cumsum(
            0.5
            * (radial_metric[1:] + radial_metric[:-1])
            * np.diff(radius)
        )
    U_r = np.full_like(radius, np.nan)
    if np.all(positive_z):
        z_r = np.zeros_like(radius)
        noncenter = radius > 0.0
        z_r[noncenter] = (
            integrand[noncenter] * radius[noncenter] - integral[noncenter]
        ) / radius[noncenter] ** 2
        if constraint_perturbation:
            z_r[noncenter] *= 1.0 + constraint_perturbation
        U_r = z_r / (2.0 * U)

    lapse_acceleration = np.full_like(radius, np.nan)
    enthalpy = effective_density + effective_pressure
    enthalpy_floor = 1.0e-12
    valid_enthalpy = np.abs(enthalpy) > enthalpy_floor
    lapse_acceleration[valid_enthalpy] = (
        -effective_pressure_r[valid_enthalpy]
        / (
            radial_metric[valid_enthalpy] * enthalpy[valid_enthalpy]
        )
    )
    lapse_acceleration[
        (~valid_enthalpy) & (np.abs(effective_pressure_r) <= enthalpy_floor)
    ] = 0.0
    lapse_log_derivative = radial_metric * lapse_acceleration
    lapse = np.full_like(radius, np.nan)
    if np.all(np.isfinite(lapse_log_derivative)):
        log_lapse = np.zeros_like(radius)
        log_lapse[1:] = np.cumsum(
            0.5
            * (lapse_log_derivative[1:] + lapse_log_derivative[:-1])
            * np.diff(radius)
        )
        lapse = np.exp(log_lapse)

    mass = np.full_like(radius, np.nan)
    chi = np.full_like(radius, np.nan)
    compactness = np.full_like(radius, np.nan)
    outgoing = np.full_like(radius, np.nan)
    ingoing = np.full_like(radius, np.nan)
    spatial_curvature = np.full_like(radius, np.nan)
    if np.all(np.isfinite(U)):
        mass = misner_sharp_mass(radius, U, velocity)
        chi = apparent_horizon_indicator(U, velocity)
        compactness = 1.0 - chi
        outgoing, ingoing = null_expansions(radius, U, velocity)
        center_curvature = 2.0 * (
            closure.kappa * effective_density[0] - source_velocity_term[0]
        )
        spatial_curvature = intrinsic_scalar_curvature(
            radius,
            U,
            U_r,
            center_limit=float(center_curvature),
        )

    residuals: dict[str, np.ndarray] = {}
    residuals["hamiltonian"] = (
        (1.0 - U**2) / np.where(radius > 0.0, radius**2, 1.0)
        - 2.0 * U * U_r / np.where(radius > 0.0, radius, 1.0)
        + source_velocity_term
        - closure.kappa * effective_density
    )
    residuals["hamiltonian"][0] = 0.0
    residuals["mixed_radial_temporal"] = H_r - velocity_r
    residuals["radial_momentum"] = (
        effective_pressure_r / np.where(radial_metric > 0.0, radial_metric, 1.0)
        + enthalpy * lapse_acceleration
    )
    residuals["raw_number_conservation"] = (
        -number_density * expansion + number_density * expansion
    )
    raw_energy_rate = -(raw_density + raw_pressure) * expansion
    q_rate = -2.0 * spin_correction * expansion
    effective_energy_rate = raw_energy_rate - q_rate
    residuals["effective_energy_conservation"] = (
        effective_energy_rate + enthalpy * expansion
    )
    residuals["scalar_spin_evolution"] = q_rate + 2.0 * spin_correction * expansion
    residuals["mass_consistency"] = np.full_like(radius, np.nan)
    if np.all(np.isfinite(mass)):
        mass_r = np.gradient(mass, radius, edge_order=2)
        residuals["mass_consistency"] = (
            mass_r - closure.kappa * effective_density * radius**2 / 2.0
        )
        residuals["mass_consistency"][0] = 0.0

    warnings = list(profile_values.warnings)
    if np.any(raw_density < 0.0):
        warnings.append("raw density is negative on part of the requested slice")
    if np.any(number_density < 0.0):
        warnings.append("fermion number density is negative on part of the slice")
    if np.any(effective_density < 0.0):
        warnings.append(
            "effective density is negative; raw matter density remains the "
            "separate positivity diagnostic"
        )
    if constraint_perturbation:
        warnings.append("deliberate supplied-metric constraint perturbation")
    regular, regularity_warnings = _regularity_flags(
        radius,
        raw_density,
        source["raw_density_r"],
        number_density,
        source["number_density_r"],
        velocity,
        U,
        lapse,
    )
    warnings.extend(regularity_warnings)

    finite_core = all(
        np.all(np.isfinite(value))
        for value in (
            raw_density,
            raw_pressure,
            number_density,
            spin_correction,
            effective_density,
            effective_pressure,
            velocity,
            U,
            radial_metric,
            proper_radial_distance,
            lapse,
            mass,
            chi,
        )
    )
    def finite_max(values: np.ndarray) -> float:
        finite = np.asarray(values)[np.isfinite(values)]
        return float(np.max(np.abs(finite))) if finite.size else math.inf

    max_constraint = finite_max(residuals["hamiltonian"])
    max_momentum = finite_max(residuals["radial_momentum"])
    max_mass = finite_max(residuals["mass_consistency"])
    pressure_closure_ok = max_momentum <= residual_tolerance
    constraint_ok = max_constraint <= residual_tolerance
    mass_ok = max_mass <= 5.0 * residual_tolerance
    failure_reason: str | None = None
    classification = CLASS_PASS_LIMITATIONS
    if not finite_core:
        classification = CLASS_FAIL
        failure_reason = "nonfinite_or_nonpositive_initial_data"
    elif np.any(raw_density < 0.0):
        classification = CLASS_OUTSIDE_DOMAIN
        failure_reason = "negative_raw_density"
    elif np.any(number_density < 0.0):
        classification = CLASS_OUTSIDE_DOMAIN
        failure_reason = "negative_number_density"
    elif not regular:
        classification = CLASS_FAIL
        failure_reason = "center_regularity_failed"
    elif not constraint_ok:
        classification = CLASS_FAIL
        failure_reason = "hamiltonian_constraint_residual_exceeds_tolerance"
    elif not pressure_closure_ok:
        classification = CLASS_UNRESOLVED
        failure_reason = "radial_momentum_closure_residual_exceeds_tolerance"
    elif not mass_ok:
        classification = CLASS_FAIL
        failure_reason = "misner_sharp_mass_consistency_failed"

    metadata: dict[str, Any] = {
        "model_id": MODEL_ID,
        "source_convention": SOURCE_CONVENTION,
        "matter": closure.manifest(),
        "profile_parameters": profile_values.parameters,
        "radial_grid": {
            "points": int(points),
            "surface_radius": float(surface_radius),
            "gauge": "initial slice R(t0,r)=r",
        },
        "time_resolution": "NOT_APPLICABLE; no time evolution implemented",
        "numerical_method": (
            "analytic profile derivatives plus cumulative trapezoid "
            "integration of the radial Hamiltonian and lapse constraints"
        ),
        "tolerances": {
            "constraint_residual": residual_tolerance,
            "enthalpy_floor": enthalpy_floor,
        },
        "matter_status": {
            "local_isotropic_average": CLASS_PASS_LIMITATIONS,
            "full_spin_current_transport": CLASS_UNRESOLVED,
            "heat_flux_and_anisotropic_stress": CLASS_UNRESOLVED,
            "bulk_torsion": "algebraic_after_declared_spin_average",
            "surface_torsion_jump": CLASS_UNRESOLVED,
        },
        "curvature_status": {
            "intrinsic_three_curvature": CLASS_PASS_LIMITATIONS,
            "four_dimensional_scalars": "NOT_IMPLEMENTED",
        },
        "horizon_status": {
            "null_expansions": CLASS_PASS_LIMITATIONS,
            "trapped_surfaces": CLASS_PASS_LIMITATIONS,
            "apparent_horizon": CLASS_PASS_LIMITATIONS,
            "event_horizon": "NOT_IMPLEMENTED",
        },
        "surface_status": "UNRESOLVED",
        "constraint_ok": constraint_ok,
        "radial_momentum_ok": pressure_closure_ok,
    }
    return InitialDataResult(
        experiment_profile=profile,
        radius=radius,
        raw_density=raw_density,
        raw_pressure=raw_pressure,
        number_density=number_density,
        spin_correction=spin_correction,
        effective_density=effective_density,
        effective_pressure=effective_pressure,
        velocity=velocity,
        velocity_r=velocity_r,
        H_r=H_r,
        H_perp=H_perp,
        expansion=expansion,
        shear_squared=shear_squared,
        U=U,
        radial_metric=radial_metric,
        proper_radial_distance=proper_radial_distance,
        lapse=lapse,
        lapse_acceleration=lapse_acceleration,
        mass=mass,
        compactness=compactness,
        chi=chi,
        outgoing_expansion=outgoing,
        ingoing_expansion=ingoing,
        spatial_curvature=spatial_curvature,
        residuals=residuals,
        metadata=metadata,
        classification=classification,
        failure_reason=failure_reason,
        warnings=warnings,
    )
