"""Optional SymPy checks for equations that have closed symbolic forms."""

from __future__ import annotations

import sympy as sp


def verify_constant_w_continuity() -> dict[str, object]:
    """Verify ``rho_dot + 3H(rho+p)=0`` for constant ``w`` symbolically."""

    t = sp.symbols("t", real=True)
    a0, rho0, w = sp.symbols("a0 rho0 w", positive=True)
    a = sp.Function("a")(t)
    rho = rho0 * (a / a0) ** (-3 * (1 + w))
    pressure = w * rho
    hubble = sp.diff(a, t) / a
    residual = sp.simplify(sp.diff(rho, t) + 3 * hubble * (rho + pressure))
    return {"passed": residual == 0, "residual": str(residual)}
