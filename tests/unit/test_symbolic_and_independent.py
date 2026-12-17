from __future__ import annotations

import numpy as np

from core.validation.independent import compare_component_paths
from core.validation.symbolic import verify_constant_w_continuity


def test_symbolic_constant_w_continuity_identity() -> None:
    result = verify_constant_w_continuity()
    assert result["passed"]


def test_independent_component_path_matches_known_scaling() -> None:
    a = np.array([1.0, 2.0, 4.0])
    result = compare_component_paths(
        a,
        a0=1.0,
        rho_m0=8.0,
        rho_r0=16.0,
        rho_m=8.0 * a**-3,
        rho_r=16.0 * a**-4,
    )
    assert result["passed"]
