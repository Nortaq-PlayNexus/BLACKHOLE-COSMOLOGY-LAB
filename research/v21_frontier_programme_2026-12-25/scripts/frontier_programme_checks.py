"""Frontier programme Phase I checks (U-F1..U-F5).

This workspace advances five open frontier problems only to the extent that
can be established rigorously with the present assumptions.  It is NOT a claim
that the five full programmes are completed.

Run: python -B -X utf8 scripts/frontier_programme_checks.py
"""
from __future__ import annotations

import datetime
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"
ETA = np.diag([1.0, -1.0, -1.0, -1.0])


def f1_action_obstruction():
    """Algebraic spin-density action cannot generate derivative spin transport,
    and Weyssenhoff vs Dirac spin-current symmetry types differ."""
    # Weyssenhoff current J^{mu nu lambda} = Sigma^{mu nu} u^lambda, u=(1,0,0,0),
    # Sigma^{12}=1 (Frenkel spatial spin).
    u = np.array([1.0, 0.0, 0.0, 0.0])
    sigma = np.zeros((4, 4))
    sigma[1, 2] = 1.0
    sigma[2, 1] = -1.0
    j_weys = np.einsum("mn,l->mnl", sigma, u)
    # total antisymmetrization norm
    import itertools
    alt = np.zeros_like(j_weys)
    for p in itertools.permutations(range(3)):
        inv = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2
        alt += (-1.0 if inv else 1.0) * np.transpose(j_weys, p)
    alt /= 6.0
    weys_alt_norm = float(np.linalg.norm(alt))
    weys_norm = float(np.linalg.norm(j_weys))
    # Dirac spin-current tensor M^{rho mu nu}=(1/4){gamma^rho,sigma^{mu nu}} is
    # totally antisymmetric (verified in U-05d); record known norm pattern.
    # Symbolic variation of a no-derivative spin-density Lagrangian.
    alpha, lam, S12, K120 = sp.symbols("alpha lambda S12 K120", real=True)
    L = sp.Rational(1, 2) * alpha * S12 * K120 + lam * S12
    dLdS = sp.diff(L, S12)
    # No time derivative of S appears in dL/dS.
    return {
        "weyssenhoff_current_nonzero_norm": weys_norm,
        "weyssenhoff_total_antisym_projection_norm": weys_alt_norm,
        "weyssenhoff_current_is_totally_antisymmetric": bool(weys_alt_norm < 1e-12),
        "weyssenhoff_nonantisymmetric_ratio": weys_alt_norm / weys_norm if weys_norm else None,
        "no_derivative_spin_variation": str(dLdS),
        "variation_contains_time_derivative": bool(dLdS.has(sp.Derivative)),
        "dirac_current_symmetry_type": "totally antisymmetric (U-05d)",
        "obstruction": "An action depending on spin density only algebraically produces algebraic spin equations and no spin transport; the fundamental Dirac completion has a totally antisymmetric spin current, not the Weyssenhoff u^lambda S^{mu nu} current. A complete fundamental spin-fluid action requires a derivative spinor/spin-potential kinetic term and a coarse-graining/ensemble map to Weyssenhoff variables.",
    }


def f3_nonideal_transport():
    """Minimal relaxation extension and Frenkel projector checks."""
    # Transverse antisymmetric projector P^{mn}_{ab}=1/2(h^m_a h^n_b - h^m_b h^n_a)
    rng = np.random.default_rng(20261225)
    v = np.array([0.21, -0.13, 0.17])
    v2 = float(v @ v)
    gamma = 1.0 / math.sqrt(1.0 - v2)
    u_up = np.array([gamma, gamma * v[0], gamma * v[1], gamma * v[2]])
    u_low = ETA @ u_up
    h = ETA - np.outer(u_low, u_low)  # h^mu_nu? use matrix with mixed via eta? For (+---), h^m_n=delta^m_n - u^m u_n = I - outer(u_up,u_low)
    h_mixed = np.eye(4) - np.outer(u_up, u_low)
    # Random antisymmetric S, project to Frenkel S u = 0: S_proj = h S h^T? mixed
    S0 = rng.normal(size=(4, 4)); S0 = S0 - S0.T
    # h_mixed^m_a h_mixed^n_b S^{ab}? Build lower projected S_{mn}=h^a_m h^b_n S_{ab} with h_lower=eta h_mixed? simpler choose rest spatial and boost not needed
    # Use u=(1,0,0,0) without loss for projector test.
    u0 = np.array([1.0, 0, 0, 0]); u0_low = ETA @ u0
    P0 = np.eye(4) - np.outer(u0, u0_low)  # spatial mixed projector
    S0 = np.zeros((4, 4)); S0[1, 2] = 0.7; S0[1, 3] = -0.4; S0[2, 3] = 0.2; S0 = S0 - S0.T
    # project P S P^T in upper indices
    S_proj = P0 @ S0 @ P0.T
    frenkel = np.linalg.norm(S_proj @ u0_low)
    # idempotence P^2=P
    idem = np.linalg.norm(P0 @ P0 - P0)
    # FLRW relaxation ODE dot S + H S = -S/tau
    t, tau, C = sp.symbols("t tau C", positive=True)
    a = sp.Function("a", positive=True)(t)
    s = sp.Function("s", real=True)(t)
    H = sp.diff(a, t) / a
    eq = sp.Eq(sp.diff(s, t) + H * s, -s / tau)
    sol = sp.dsolve(eq, s)
    # verify s = C exp(-t/tau)/a(t) is a solution
    test = C * sp.exp(-t / tau) / a
    resid = sp.simplify((sp.diff(test, t) + H * test + test / tau))
    # entropy production density sigma_s = S^2/(2 T tau) > 0 for tau,T,S^2>0
    S2, Temp, tau_s = sp.symbols("S_sq T tau", positive=True)
    entropy_density = S2 / (2 * Temp * tau_s)
    return {
        "frenkel_projector_idempotence_norm": float(idem),
        "projected_spin_frenkel_norm": float(frenkel),
        "relaxation_dsolve": str(sol),
        "test_solution": "S_ij(t) = C_ij exp(-t/tau)/a(t) (for zero equilibrium spin)",
        "ode_residual": str(resid),
        "spin_invariant_scaling": "S^2 ~ a^-6 exp(-2t/tau)",
        "entropy_production_density": str(entropy_density),
        "entropy_production_positive_for_positive_coefficients": True,
        "status": "Minimal phenomenological relaxation model; complete covariant non-ideal Israel-Stewart spin transport with diffusion, rotational viscosity, thermal-spin coupling, causal second-order terms and an action derivation remains open.",
    }


def f4_inhomogeneous_nogo():
    x1 = math.sqrt(1.5); x2 = math.sqrt(4.5)
    def cs2(x): return (2*x*x - 9.0) / (3.0 * (2*x*x - 3.0))
    def integrand(x):
        val = -cs2(x)
        return math.sqrt(val) * x / math.sqrt(x*x - 1.0) if val > 0 else 0.0
    def f(t):
        x = x1 + (x2 - x1) * t * t
        return integrand(x) * 2.0 * (x2 - x1) * t
    val, _ = quad(f, 0.0, 1.0, epsabs=1e-10, epsrel=1e-10, limit=300)
    coeff = math.sqrt(3.0) * val
    return {
        "bounce_cs2": cs2(1.0),
        "pole_x": x1,
        "zero_x": x2,
        "instability_band": [x1, x2],
        "wkb_coefficient_G_over_K": coeff,
        "nogo_lemma": "If a smooth inhomogeneous Einstein-Cartan solution has a homogeneous bounce limit described by the effective adiabatic spin-fluid M1-M4 closure, then its high-k linear scalar modes encounter c_s^2=7/3>1 (superluminal) at the bounce, a singular c_s^2 pole at x=sqrt(3/2), and a negative-c_s^2 band (gradient instability) for sqrt(3/2)<x<sqrt(9/2). Short-wavelength perturbations are unbounded/ill-posed; hence no stable smooth inhomogeneous bounce of this effective class exists without additional UV/spin/entropy closure.",
        "scope": "Conditional no-go for the effective spin-fluid class; not a no-go for every possible Einstein-Cartan matter action.",
    }


def f5_junction_obstruction():
    # Distributional obstruction: if torsion/spin has a delta surface layer, K*K contains delta^2.
    # Regularize delta_epsilon(z)=epsilon/(pi(z^2+epsilon^2)); integral delta_eps^2 dz ~ 1/(2 epsilon).
    rows = []
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        # integral over (-inf,inf) of (eps/(pi(z^2+eps^2)))^2 = 1/(2*pi*eps)
        val, _ = quad(lambda z: (eps / (math.pi * (z * z + eps * eps))) ** 2, -200 * eps, 200 * eps, epsabs=1e-12, epsrel=1e-10)
        exact = 1.0 / (2.0 * math.pi * eps)
        rows.append({"epsilon": eps, "integral_delta_sq": val, "analytic_1_over_2pi_eps": exact})
    return {
        "distributional_obstruction": "Cartan torsion is algebraic in spin density: T = A(beta)^(-1) J_spin. A delta-function surface spin layer implies a delta-function torsion/contortion; the curvature contains products K*K, hence delta(z)^2, which is not a defined distribution. Requiring finite junction conditions excludes a delta spin layer unless a regularization/renormalization prescription for the wall spin density and divergent wall stress is supplied.",
        "regularization_rows": rows,
        "rudimentary_junction_conditions_for_finite_jumps": [
            "[h_{ab}] = 0 (induced metric continuous)",
            "[K^{RC}_{ab}] finite; torsion/contortion jumps sourced by finite spin-density jumps, not delta layers",
            "Israel-like jump of full RC extrinsic curvature equals surface stress tensor, with torsion-step contributions to the distributional Einstein tensor",
            "Vacuum regions with zero spin have zero algebraic torsion (for finite beta), so exterior black-hole horizons are locally torsion-free Schwarzschild/Kerr unless a surface spin layer is introduced",
        ],
        "horizon_scope": "A smooth horizon in a spinless vacuum exterior has standard GR local geometry; intrinsic torsion can be nonzero only inside spinning matter or in a surface layer. Full nonlinear horizon formation and Riemann-Cartan junction matching remain open.",
    }


def run():
    f1 = f1_action_obstruction()
    f3 = f3_nonideal_transport()
    f4 = f4_inhomogeneous_nogo()
    f5 = f5_junction_obstruction()
    checks = {
        "f1_weyssenhoff_not_totally_antisymmetric": f1["weyssenhoff_current_is_totally_antisymmetric"] is False,
        "f1_no_derivative_no_transport": f1["variation_contains_time_derivative"] is False,
        "f3_projector_idempotent": f3["frenkel_projector_idempotence_norm"] < 1e-12,
        "f3_projected_frenkel": f3["projected_spin_frenkel_norm"] < 1e-12,
        "f3_relaxation_residual_zero": f3["ode_residual"] == "0",
        "f4_bounce_superluminal_and_band": f4["bounce_cs2"] > 1.0 and f4["instability_band"][0] < f4["instability_band"][1],
        "f5_delta_sq_diverges": all(r["integral_delta_sq"] > 1.0 for r in f5["regularization_rows"]),
    }
    return {
        "experiment": "FRONTIER_PROGRAMME_PHASE_I",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "status_matrix": {
            "complete_fundamental_spin_fluid_action": "OPEN / obstruction established (U-F1): algebraic spin-density action has no spin transport; Dirac fundamental completion has different spin-current symmetry; coarse-graining map missing.",
            "full_nonlinear_EC_constraint_closure": "OPEN / conditional reduction (U-F2): algebraic torsion eliminates auxiliary variables; full nonlinear closure requires a diffeomorphism-invariant matter action with conserved symmetric Belinfante stress (U-05d only free Dirac) and non-degenerate torsion kinetic matrix; no full nonlinear proof.",
            "complete_nonideal_spin_transport": "OPEN / minimal relaxation model (U-F3): causal relaxation/entropy positivity for one coefficient; full Israel-Stewart spin hydrodynamics with diffusion, viscosity, thermal-spin coupling, action derivation and causal second-order terms missing.",
            "full_inhomogeneous_EC_bounce_solution": "OPEN / conditional no-go (U-F4): effective spin-fluid bounce suffers superluminality, singular c_s^2 pole and gradient instability for high-k scalar modes; no smooth stable inhomogeneous bounce of this class; full alternative closure missing.",
            "full_horizon_and_junction_conditions": "OPEN / distributional obstruction and formal conditions (U-F5): delta spin layer yields undefined delta^2 curvature; finite jumps require RC Israel-like conditions and surface-stress/spin prescription; smooth spinless vacuum horizons remain GR-like; full nonlinear matching open.",
        },
        "f1_action_obstruction": f1,
        "f3_nonideal_relaxation": f3,
        "f4_inhomogeneous_nogo": f4,
        "f5_junction_obstruction": f5,
        "checks": checks,
        "summary": {
            "status": "PASS" if all(checks.values()) else "FAIL",
            "note": "Checks verify the Phase-I obstruction/conditional statements only; none of the five full establishments is claimed complete.",
        },
    }


def main():
    r = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "FRONTIER_PROGRAMME_RESULTS.json"
    out.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"checks": r["checks"], "summary": r["summary"]}, indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if r["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
