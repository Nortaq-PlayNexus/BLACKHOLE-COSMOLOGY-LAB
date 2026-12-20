"""Small independent checks for Phase 14B. No historical import."""

import json

import sympy as sp

mu, nu = 0, 1
u = [1, 0]
X = sp.Matrix([[sp.Symbol("x00"), sp.Symbol("x01")], [sp.Symbol("x10"), sp.Symbol("x11")]])
lhs = 2 * sum(u[rho] * (u[mu] * X[rho, nu] - u[nu] * X[rho, mu]) / 2 for rho in range(2))
target = sum(u[rho] * (u[mu] * X[rho, nu] - u[nu] * X[rho, mu]) for rho in range(2))
antisymmetry_identity = sp.simplify(lhs - target) == 0

kappa, hbar, c, n = sp.symbols("kappa hbar c n", positive=True)
q = kappa * ((hbar * c * n) ** 2 / 8) / 4
coefficient_identity = sp.simplify(q - kappa * (hbar * c) ** 2 * n**2 / 32) == 0

s2 = sp.symbols("s2", positive=True)
normalization_difference = sp.factor(kappa * s2 - kappa * s2 / 4)
print(
    json.dumps(
        {
            "antisymmetrization_identity": antisymmetry_identity,
            "selected_coefficient_identity": coefficient_identity,
            "BHL_minus_project_if_S2_equals_s2": str(normalization_difference),
            "normalization_ratio_if_S2_equals_s2": str(sp.factor((kappa * s2) / (kappa * s2 / 4))),
        },
        indent=2,
    )
)
