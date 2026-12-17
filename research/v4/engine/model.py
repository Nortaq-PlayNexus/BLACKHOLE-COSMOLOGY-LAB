"""Independent closed homogeneous Einstein–Cartan background model.

The module intentionally contains no imports from the production ``core``
package. It implements only the Phase 4 random-spin/Weyssenhoff closure.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Any

import numpy as np


DEFAULT_KAPPA = 8.0 * math.pi
RADIATION_W = 1.0 / 3.0


def _as_float(value: Any, name: str) -> float:
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite")
    return number


@dataclass(frozen=True)
class SourcePoint:
    """Raw and effective source values at one scale factor."""

    raw_density: float
    raw_pressure: float
    number_density: float
    spin_density_squared: float
    spin_correction: float
    effective_density: float
    effective_pressure: float


@dataclass(frozen=True)
class MatterParameters:
    """Random-spin-fluid radiation closure in geometrized units."""

    raw_density_ref: float
    number_density_ref: float
    a_ref: float = 1.0
    kappa: float = DEFAULT_KAPPA
    hbar_times_c: float = 1.0
    radiation_w: float = RADIATION_W
    spin_alpha_override: float | None = None

    def __post_init__(self) -> None:
        for name in (
            "raw_density_ref",
            "number_density_ref",
            "a_ref",
            "kappa",
            "hbar_times_c",
            "radiation_w",
        ):
            _as_float(getattr(self, name), name)
        if self.raw_density_ref <= 0.0:
            raise ValueError("raw_density_ref must be positive")
        if self.number_density_ref < 0.0:
            raise ValueError("number_density_ref must be nonnegative")
        if self.a_ref <= 0.0:
            raise ValueError("a_ref must be positive")
        if self.kappa <= 0.0:
            raise ValueError("kappa must be positive")
        if self.hbar_times_c <= 0.0:
            raise ValueError("hbar_times_c must be positive")
        if self.radiation_w < 0.0:
            raise ValueError("radiation_w must be nonnegative")
        if self.spin_alpha_override is not None:
            alpha = _as_float(self.spin_alpha_override, "spin_alpha_override")
            if alpha < 0.0:
                raise ValueError("spin_alpha_override must be nonnegative")

    @property
    def spin_alpha(self) -> float:
        """Return the random-spin coefficient, not the Dirac coefficient."""

        if self.spin_alpha_override is not None:
            return float(self.spin_alpha_override)
        return self.kappa * self.hbar_times_c**2 / 32.0

    @property
    def spin_correction_ref(self) -> float:
        return self.spin_alpha * self.number_density_ref**2

    def source_arrays(
        self, scale_factor: np.ndarray | float
    ) -> dict[str, np.ndarray]:
        """Return all source components for scalar or array scale factors."""

        scale = np.asarray(scale_factor, dtype=float)
        if np.any(~np.isfinite(scale)) or np.any(scale <= 0.0):
            raise ValueError("scale_factor must be finite and strictly positive")
        ratio = scale / self.a_ref
        raw_density = self.raw_density_ref * ratio**-4.0
        raw_pressure = self.radiation_w * raw_density
        number_density = self.number_density_ref * ratio**-3.0
        spin_density_squared = (self.hbar_times_c * number_density) ** 2 / 8.0
        spin_correction = self.spin_alpha * number_density**2
        effective_density = raw_density - spin_correction
        effective_pressure = raw_pressure - spin_correction
        return {
            "raw_density": raw_density,
            "raw_pressure": raw_pressure,
            "number_density": number_density,
            "spin_density_squared": spin_density_squared,
            "spin_correction": spin_correction,
            "effective_density": effective_density,
            "effective_pressure": effective_pressure,
        }

    def source_at(self, scale_factor: float) -> SourcePoint:
        """Return source values at one scalar scale factor."""

        values = self.source_arrays(scale_factor)
        return SourcePoint(
            raw_density=float(values["raw_density"]),
            raw_pressure=float(values["raw_pressure"]),
            number_density=float(values["number_density"]),
            spin_density_squared=float(values["spin_density_squared"]),
            spin_correction=float(values["spin_correction"]),
            effective_density=float(values["effective_density"]),
            effective_pressure=float(values["effective_pressure"]),
        )


@dataclass(frozen=True)
class InitialState:
    """Explicit initial scale factor and geometrized proper-time velocity."""

    scale_factor: float
    velocity: float
    time: float = 0.0

    def __post_init__(self) -> None:
        for name in ("scale_factor", "velocity", "time"):
            _as_float(getattr(self, name), name)
        if self.scale_factor <= 0.0:
            raise ValueError("initial scale_factor must be positive")


@dataclass(frozen=True)
class HomogeneousECModel:
    """Closed homogeneous EC model with a monitorable Friedmann constraint."""

    matter: MatterParameters
    initial: InitialState
    curvature_k: float = 1.0
    surface_R: float = math.pi / 4.0
    model_id: str = "V4-HOMOGENEOUS-EC-RSF-1"
    constraint_abs_tolerance: float = 1.0e-9
    constraint_rel_tolerance: float = 1.0e-8

    def __post_init__(self) -> None:
        curvature = _as_float(self.curvature_k, "curvature_k")
        surface = _as_float(self.surface_R, "surface_R")
        if curvature < 0.0:
            raise ValueError("curvature_k must be nonnegative")
        if not 0.0 < surface < math.pi / 2.0:
            raise ValueError("surface_R must lie strictly between 0 and pi/2")
        if self.constraint_abs_tolerance <= 0.0:
            raise ValueError("constraint_abs_tolerance must be positive")
        if self.constraint_rel_tolerance <= 0.0:
            raise ValueError("constraint_rel_tolerance must be positive")

    @property
    def q_ref(self) -> float:
        return self.matter.spin_correction_ref

    def source_arrays(self, scale_factor: np.ndarray | float) -> dict[str, np.ndarray]:
        return self.matter.source_arrays(scale_factor)

    def source_at(self, scale_factor: float) -> SourcePoint:
        return self.matter.source_at(scale_factor)

    def acceleration(self, scale_factor: float | np.ndarray) -> float | np.ndarray:
        """Return d²a/dx² from the effective acceleration equation."""

        source = self.source_arrays(scale_factor)
        result = (
            -self.matter.kappa
            * np.asarray(scale_factor, dtype=float)
            * (
                source["effective_density"]
                + 3.0 * source["effective_pressure"]
            )
            / 6.0
        )
        if np.asarray(scale_factor).ndim == 0:
            return float(result)
        return result

    def hubble(self, scale_factor: float, velocity: float) -> float:
        if scale_factor <= 0.0:
            raise ValueError("scale_factor must be positive")
        return float(velocity / scale_factor)

    def constraint_value(self, scale_factor: float, velocity: float) -> float:
        """Return C = v² + k - kappa*rho_eff*a²/3."""

        source = self.source_at(scale_factor)
        return float(
            velocity**2
            + self.curvature_k
            - self.matter.kappa
            * source.effective_density
            * scale_factor**2
            / 3.0
        )

    def constraint_scale(self, scale_factor: float, velocity: float) -> float:
        source = self.source_at(scale_factor)
        lhs = velocity**2 + self.curvature_k
        rhs = self.matter.kappa * source.effective_density * scale_factor**2 / 3.0
        return float(max(abs(lhs), abs(rhs), 1.0))

    def relative_constraint_value(self, scale_factor: float, velocity: float) -> float:
        return abs(self.constraint_value(scale_factor, velocity)) / self.constraint_scale(
            scale_factor, velocity
        )

    def initial_constraint_audit(self) -> dict[str, float | bool]:
        absolute = self.constraint_value(
            self.initial.scale_factor, self.initial.velocity
        )
        scale = self.constraint_scale(
            self.initial.scale_factor, self.initial.velocity
        )
        relative = abs(absolute) / scale
        accepted = (
            abs(absolute)
            <= self.constraint_abs_tolerance
            + self.constraint_rel_tolerance * scale
        )
        return {
            "absolute": float(absolute),
            "relative": float(relative),
            "scale": float(scale),
            "accepted": bool(accepted),
        }

    def rhs(self, _time: float, state: np.ndarray) -> np.ndarray:
        scale_factor = float(state[0])
        velocity = float(state[1])
        if not math.isfinite(scale_factor) or scale_factor <= 0.0:
            raise ValueError("scale factor left the positive model domain")
        return np.array([velocity, float(self.acceleration(scale_factor))])

    def closed_coefficients(self) -> tuple[float, float]:
        """Return A and B in v² = -1 + A/a² - B/a⁴ for k=1."""

        A = (
            self.matter.kappa
            * self.matter.raw_density_ref
            * self.matter.a_ref**4
            / 3.0
        )
        B = (
            self.matter.kappa
            * self.q_ref
            * self.matter.a_ref**6
            / 3.0
        )
        return float(A), float(B)

    def turning_points(self) -> dict[str, float | None]:
        """Return analytic closed-model turning points when they exist."""

        if self.curvature_k == 0.0:
            return {"lower": None, "upper": None, "discriminant": None}
        A, B = self.closed_coefficients()
        discriminant = A**2 - 4.0 * self.curvature_k * B
        if discriminant < 0.0:
            return {
                "lower": None,
                "upper": None,
                "discriminant": float(discriminant),
            }
        root = math.sqrt(max(discriminant, 0.0))
        lower_squared = (A - root) / (2.0 * self.curvature_k)
        upper_squared = (A + root) / (2.0 * self.curvature_k)
        lower = math.sqrt(lower_squared) if lower_squared > 0.0 else 0.0
        upper = math.sqrt(upper_squared) if upper_squared > 0.0 else 0.0
        return {
            "lower": float(lower),
            "upper": float(upper),
            "discriminant": float(discriminant),
        }


def constraint_velocity(
    model: HomogeneousECModel,
    scale_factor: float,
    *,
    branch: int = -1,
) -> float:
    """Derive an explicit velocity from the constraint.

    This is a construction helper. It does not mutate or repair a model's
    supplied initial state.
    """

    if branch not in (-1, 1):
        raise ValueError("branch must be -1 or +1")
    source = model.source_at(scale_factor)
    radicand = (
        model.matter.kappa * source.effective_density * scale_factor**2 / 3.0
        - model.curvature_k
    )
    if radicand < -1.0e-12:
        raise ValueError("the requested scale factor has no real constraint velocity")
    return float(branch * math.sqrt(max(radicand, 0.0)))
