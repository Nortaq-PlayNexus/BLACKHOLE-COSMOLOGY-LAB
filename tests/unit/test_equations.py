from __future__ import annotations

import numpy as np
import pytest

from core.equations.einstein_cartan import (
    effective_source,
    fermion_number_density,
    spin_correction,
)
from core.equations.gr import (
    density_scaling,
    total_density_pressure,
    validate_gr_dimensions,
)
from core.physics.constants import KAPPA, source_spin_alpha


def test_matter_radiation_and_vacuum_scaling() -> None:
    a = np.array([1.0, 2.0])
    assert np.allclose(density_scaling(3.0, a, 0.0), [3.0, 0.375])
    assert np.allclose(density_scaling(4.0, a, 1.0 / 3.0), [4.0, 0.25])
    assert np.allclose(density_scaling(5.0, a, -1.0), [5.0, 5.0])


def test_component_pressure_equations() -> None:
    rho, pressure, components = total_density_pressure(
        2.0,
        a0=1.0,
        rho_m0=3.0,
        rho_r0=4.0,
        rho_vacuum0=5.0,
    )
    assert rho == pytest.approx(3.0 / 8.0 + 4.0 / 16.0 + 5.0)
    assert pressure == pytest.approx((4.0 / 16.0) / 3.0 - 5.0)
    assert components["p_m"] == pytest.approx(0.0)


def test_spin_density_scaling_and_source_coefficient() -> None:
    alpha = source_spin_alpha()
    n = fermion_number_density(2.0, 8.0)
    assert n == pytest.approx(1.0)
    assert spin_correction(2.0, 8.0, alpha=alpha) == pytest.approx(alpha)
    assert alpha == pytest.approx(KAPPA / 32.0)


def test_effective_spin_fluid_subtracts_same_term_from_density_and_pressure() -> None:
    rho_eff, p_eff, components = effective_source(
        2.0,
        a0=1.0,
        rho_m0=8.0,
        rho_r0=16.0,
        rho_vacuum0=0.0,
        spin_number_density0=8.0,
        spin_alpha=source_spin_alpha(),
    )
    assert components["spin_correction"] == pytest.approx(source_spin_alpha())
    assert rho_eff == pytest.approx(8.0 / 8.0 + 16.0 / 16.0 - source_spin_alpha())
    assert p_eff == pytest.approx((16.0 / 16.0) / 3.0 - source_spin_alpha())


def test_dimensions_are_checked() -> None:
    validate_gr_dimensions()
