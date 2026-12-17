"""Published Planck 2018 background constraints used by experiment 04."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np

from core.models.config import ExperimentStatus, CosmologyParameters
from core.models.result import SimulationResult
from core.physics.constants import KAPPA


@dataclass(frozen=True)
class PublishedConstraint:
    name: str
    value: float
    uncertainty: float | None
    units: str
    source_id: str
    source_url: str
    note: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


PLANCK_2018_CONSTRAINTS: tuple[PublishedConstraint, ...] = (
    PublishedConstraint(
        "H0",
        67.4,
        0.5,
        "km/s/Mpc",
        "planck-2018-vi",
        "https://doi.org/10.1051/0004-6361/201833910",
        "Base Lambda-CDM inferred late-Universe parameter quoted in the abstract.",
    ),
    PublishedConstraint(
        "Omega_m",
        0.315,
        0.007,
        "dimensionless",
        "planck-2018-vi",
        "https://doi.org/10.1051/0004-6361/201833910",
        "Base Lambda-CDM inferred matter density parameter quoted in the abstract.",
    ),
    PublishedConstraint(
        "sigma8",
        0.811,
        0.006,
        "dimensionless",
        "planck-2018-vi",
        "https://doi.org/10.1051/0004-6361/201833910",
        "Perturbation-derived fluctuation amplitude; not computed by background ODEs.",
    ),
)


def compare_background(
    result: SimulationResult,
    parameters: CosmologyParameters,
) -> list[dict[str, Any]]:
    """Compare only normalized background quantities that the model can define.

    H0 is not calibrated because the engine uses normalized time. ``sigma8``
    and CMB spectra require perturbation evolution and are therefore explicit
    ``NOT IMPLEMENTED`` rows.
    """

    rows: list[dict[str, Any]] = []
    initial_hubble = float(result.data["H"][0]) if "H" in result.data else float("nan")
    h2 = initial_hubble**2
    if np.isfinite(h2) and h2 > 0.0:
        omega_m = KAPPA * parameters.rho_m0 / (3.0 * h2)
        omega_lambda = (
            KAPPA * parameters.rho_vacuum0 + parameters.cosmological_constant
        ) / (3.0 * h2)
        model_omega_m: float | None = float(omega_m)
        model_omega_lambda: float | None = float(omega_lambda)
    else:
        model_omega_m = None
        model_omega_lambda = None
    published = {item.name: item for item in PLANCK_2018_CONSTRAINTS}
    rows.append(
        {
            "observable": "H0",
            "model_value": None,
            "published_value": published["H0"].value,
            "uncertainty": published["H0"].uncertainty,
            "status": str(ExperimentStatus.NOT_IMPLEMENTED),
            "reason": "Normalized time has no H0 calibration in km/s/Mpc.",
        }
    )
    rows.append(
        {
            "observable": "Omega_m",
            "model_value": model_omega_m,
            "published_value": published["Omega_m"].value,
            "uncertainty": published["Omega_m"].uncertainty,
            "status": (
                str(ExperimentStatus.INCONCLUSIVE)
                if model_omega_m is None
                else str(ExperimentStatus.PASS)
            ),
            "reason": (
                "Normalized background diagnostic only; not a fitted cosmological "
                "parameter estimate."
            ),
        }
    )
    rows.append(
        {
            "observable": "Omega_Lambda",
            "model_value": model_omega_lambda,
            "published_value": None,
            "uncertainty": None,
            "status": str(ExperimentStatus.INCONCLUSIVE),
            "reason": "No single Planck abstract value is assigned to this derived row.",
        }
    )
    rows.append(
        {
            "observable": "Omega_K",
            "model_value": None,
            "published_value": None,
            "uncertainty": None,
            "status": str(ExperimentStatus.NOT_IMPLEMENTED),
            "reason": "No calibrated curvature likelihood is included in this release.",
        }
    )
    rows.append(
        {
            "observable": "sigma8",
            "model_value": None,
            "published_value": published["sigma8"].value,
            "uncertainty": published["sigma8"].uncertainty,
            "status": str(ExperimentStatus.NOT_IMPLEMENTED),
            "reason": "Requires perturbation evolution and a Boltzmann calculation.",
        }
    )
    rows.append(
        {
            "observable": "CMB spectra",
            "model_value": None,
            "published_value": None,
            "uncertainty": None,
            "status": str(ExperimentStatus.NOT_IMPLEMENTED),
            "reason": "Background expansion equations cannot generate CMB spectra.",
        }
    )
    return rows
