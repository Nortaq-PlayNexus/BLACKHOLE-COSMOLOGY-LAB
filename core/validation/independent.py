"""Independent algebraic checks for selected component laws."""

from __future__ import annotations

import numpy as np


def independent_power_law(
    rho0: float | np.ndarray,
    a: float | np.ndarray,
    exponent: float,
    *,
    a0: float = 1.0,
) -> np.ndarray:
    """Evaluate a power law through a separate direct expression."""

    return np.asarray(rho0, dtype=float) * np.power(
        np.asarray(a0, dtype=float) / np.asarray(a, dtype=float),
        exponent,
    )


def compare_component_paths(
    a: np.ndarray,
    *,
    a0: float,
    rho_m0: float,
    rho_r0: float,
    rho_m: np.ndarray,
    rho_r: np.ndarray,
    tolerance: float = 1e-12,
) -> dict[str, object]:
    """Compare direct matter/radiation laws with stored model diagnostics."""

    matter_direct = independent_power_law(rho_m0, a, 3.0, a0=a0)
    radiation_direct = independent_power_law(rho_r0, a, 4.0, a0=a0)
    matter_error = float(np.max(np.abs(matter_direct - rho_m)))
    radiation_error = float(np.max(np.abs(radiation_direct - rho_r)))
    return {
        "passed": matter_error <= tolerance and radiation_error <= tolerance,
        "tolerance": tolerance,
        "matter_max_absolute_error": matter_error,
        "radiation_max_absolute_error": radiation_error,
    }
