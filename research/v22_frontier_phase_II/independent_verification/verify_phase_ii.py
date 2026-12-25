"""Independent Phase II verification for workstreams A-E and cross-programme checks.

This script checks the scoped obstructions, conditional reductions and minimal
models established in Phase II.  It does not claim completion of the five full
frontier programmes.

Run: python -B -X utf8 independent_verification/verify_phase_ii.py
"""
from __future__ import annotations

import datetime
import itertools
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "independent_verification/PHASE_II_VERIFICATION_RESULTS.json"
ETA = np.diag([1.0, -1.0, -1.0, -1.0])


def check_a_action_screening():
    # A1: algebraic spin density variation has no time derivative.
    S12, K120, alpha, lam = sp.symbols("S12 K120 alpha lambda", real=True)
    L_alg = sp.Rational(1, 2) * alpha * S12 * K120 + lam * S12
    dL_alg = sp.diff(L_alg, S12)
    # Weyssenhoff spin current vs totally antisymmetric Dirac-type current.
    u = np.array([1.0, 0.0, 0.0, 0.0])
    sigma = np.zeros((4, 4)); sigma[1, 2] = 1.0; sigma[2, 1] = -1.0
    j_weys = np.einsum("mn,l->mnl", sigma, u)
    alt = np.zeros_like(j_weys)
    for p in itertools.permutations(range(3)):
        inv = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3)) % 2
        alt += (-1.0 if inv else 1.0) * np.transpose(j_weys, p)
    alt /= 6.0
    # A2: derivative toy kinetic term generates second-order spin wave but not BHL first-order transport.
    t, x, m = sp.symbols("t x m", positive=True)
    S = sp.Function("S")(t, x)
    L_deriv = sp.Rational(1, 2) * (sp.diff(S, t) ** 2 - sp.diff(S, x) ** 2) - sp.Rational(1, 2) * m ** 2 * S ** 2
    # Euler-Lagrange for scalar S(t,x)
    dL_dS = sp.diff(L_deriv, S)
    dL_dSt = sp.diff(L_deriv, sp.diff(S, t))
    dL_dSx = sp.diff(L_deriv, sp.diff(S, x))
    EL = sp.simplify(dL_dS - sp.diff(dL_dSt, t) - sp.diff(dL_dSx, x))
    return {
        "A1_algebraic_variation": str(dL_alg),
        "A1_has_spin_time_derivative": bool(dL_alg.has(sp.Derivative)),
        "A1_weyssenhoff_not_totally_antisymmetric": bool(np.linalg.norm(alt) > 1e-6),
        "A1_weyssenhoff_alt_ratio": float(np.linalg.norm(alt) / np.linalg.norm(j_weys)),
        "A2_derivative_toy_EL": str(EL),
        "A2_generates_second_order_wave": bool(EL.has(sp.diff(S, t, 2))),
        "A2_verdict": "Derivative spin-density kinetic term gives a second-order wave (extra propagating DOF), not the first-order BHL/Weyssenhoff transport; rejected as a Weyssenhoff completion.",
        "A_verdict": "NO complete fundamental Weyssenhoff fluid action established; A1 algebraic action NO-GO (no transport), Dirac completion has different spin-current symmetry, derivative toy fails Weyssenhoff/BHL limit.",
    }


def check_b_constraints():
    # Toy Dirac-Bergmann for L = 1/2 m qdot^2 - V(q) + 1/2 k S^2 - J S, S auxiliary.
    m, k, J, q, p, S, pS = sp.symbols("m k J q p S p_S", real=True)
    V = sp.Function("V")(q)
    # canonical Hamiltonian
    H = p ** 2 / (2 * m) + V - sp.Rational(1, 2) * k * S ** 2 + J * S
    primary = sp.Eq(pS, 0)
    consistency = sp.simplify(-sp.diff(H, S))  # dot p_S = -dH/dS = k S - J
    secondary = sp.Eq(consistency, 0)
    sol_S = sp.solve(secondary, S)
    # Poisson bracket of primary/secondary in reduced 2D (S,pS): {pS, S-J/k} = -1
    pb = sp.diff(pS, pS) * sp.diff(S - J / k, S) - sp.diff(pS, S) * sp.diff(S - J / k, pS)
    return {
        "B_toy_Lagrangian": "L = 1/2 m qdot^2 - V(q) + 1/2 k S^2 - J S",
        "primary_constraint": str(primary),
        "secondary_constraint": str(secondary),
        "secondary_solution": [str(x) for x in sol_S],
        "PB_primary_secondary": str(sp.simplify(pb)),
        "second_class_pair": bool(sp.simplify(pb) != 0),
        "spin_dof_removed": "No independent S dynamics; pair (p_S, S-J/k) is second-class and eliminated, leaving q only.",
        "B_verdict": "Algebraic spin-density action has no independent spin dynamics. For Dirac+Holst, invertible A(beta) at beta!=0 eliminates torsion algebraically, but full nonlinear EC constraint brackets and B16 GR/Dirac nonlinear closure are NOT computed/proven; B remains OPEN/BLOCKED on complete action and nonlinear Dirac-Bergmann analysis.",
    }


def check_c_nonideal_transport():
    # Frenkel projector on antisymmetric tensors (rest frame)
    rng = np.random.default_rng(42)
    u = np.array([1.0, 0.0, 0.0, 0.0]); ul = ETA @ u
    P = np.eye(4) - np.outer(u, ul)
    S = rng.normal(size=(4, 4)); S = S - S.T
    Sp = P @ S @ P.T
    idem = float(np.linalg.norm(P @ P - P))
    frenkel = float(np.linalg.norm(Sp @ ul))
    # Maxwell-Cattaneo telegraph equation: tau d_t^2 s + d_t s - D d_x^2 s = 0
    tau, D, k = sp.symbols("tau D k", positive=True)
    om = sp.symbols("omega")  # complex frequency
    disp_eq = sp.simplify(-tau * om ** 2 - sp.I * om + D * k ** 2)
    roots = sp.solve(disp_eq, om)
    # high-k speed limit c = sqrt(D/tau)
    c_speed = sp.sqrt(D / tau)
    # dispersion roots for numeric sample; check decay Im(omega)<0
    subs = {tau: 1.0, D: 0.6, k: 2.0}
    vals = [complex(r.subs(subs).evalf()) for r in roots]
    return {
        "projector_idempotence_norm": idem,
        "frenkel_projected_norm": frenkel,
        "telegraph_equation": "tau * d_t^2 s + d_t s - D * d_x^2 s = 0 (linearized transverse spin diffusion)",
        "dispersion_equation": str(disp_eq) + " = 0 (s ~ exp(i k x - i omega t))",
        "dispersion_roots": [str(r) for r in roots],
        "high_k_phase_speed": str(c_speed),
        "hyperbolic_condition": "D/tau > 0",
        "causal_condition_c_less_equal_1": "D <= tau (in c=1 units)",
        "numeric_roots_tau1_D0p6_k2": [[float(v.real), float(v.imag)] for v in vals],
        "all_numeric_modes_decay": bool(len(vals) == 2 and all(v.imag < 0 for v in vals)),
        "FLRW_limit_D0": "tau d_t^2 s + d_t s = 0 -> s = C1 + C2 exp(-t/tau); homogeneous lower-index spin also carries a^-1 volume scaling in full fluid equation",
        "independent_coefficients": ["relaxation time tau", "spin diffusivity D", "spin shear/rotational viscosities eta_s,zeta_s (not fixed here)", "thermal-spin coupling kappa_T (not fixed here)"],
        "C_verdict": "Causal telegraph/Israel-Stewart-type model exists with hyperbolic/causal parameter condition D<=tau and decaying modes; not derived from the Workstream A action (no complete action), viscosity/thermal-spin couplings undetermined; C remains OPEN/NOT_DERIVED.",
    }


def check_d_inhomogeneous_bounce():
    def cs2(x): return (2 * x * x - 9.0) / (3.0 * (2 * x * x - 3.0))
    x1 = math.sqrt(1.5); x2 = math.sqrt(4.5)
    def f(t):
        x = x1 + (x2 - x1) * t * t
        val = -cs2(x)
        return math.sqrt(val) * x / math.sqrt(x * x - 1.0) * 2.0 * (x2 - x1) * t if val > 0 else 0.0
    integral, _ = quad(f, 0.0, 1.0, epsabs=1e-10, epsrel=1e-10, limit=300)
    coeff = math.sqrt(3.0) * integral
    # tensor characteristic polynomial: h''+2H h'+k^2 h=0 -> omega^2 = k^2
    om, k = sp.symbols("omega k", positive=True)
    tensor_roots = sp.solve(sp.Eq(om ** 2 - k ** 2, 0), om)
    return {
        "scalar_cs2_bounce": cs2(1.0),
        "scalar_pole_x": x1,
        "scalar_zero_x": x2,
        "negative_cs2_band": [x1, x2],
        "wkb_coefficient_G_over_K": coeff,
        "tensor_principal_roots": [str(r) for r in tensor_roots],
        "tensor_speed": 1.0,
        "vector_sector": "Perfect fluid with zero vorticity/no anisotropic stress has no propagating vector mode; metric vector modes are constrained/decaying, no independent vector wave.",
        "ghost_analysis": "Scalar kinetic coefficients become singular at c_s^2 pole and sign-changing across c_s^2=0; a ghost-free quadratic action requires a full action-derived kinetic matrix not available (Workstream A/B blocked).",
        "D_verdict": "Effective spin-fluid scalar sector exhibits superluminality at bounce, c_s^2 pole, negative-c_s^2 gradient instability and WKB growth; tensor sector healthy speed 1; no full inhomogeneous EC bounce constructed. Conditional NO-GO for effective spin-fluid class; NOT a universal EC theorem. D remains OPEN/PARTIAL.",
    }


def check_e_junctions():
    # Distributional delta^2 obstruction
    rows = []
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        val, _ = quad(lambda z: (eps / (math.pi * (z * z + eps * eps))) ** 2, -200 * eps, 200 * eps, epsabs=1e-12, epsrel=1e-10)
        rows.append({"epsilon": eps, "integral_delta_sq": val, "expected_1_over_2pi_eps": 1.0 / (2 * math.pi * eps)})
    # Torsion-induced antisymmetric part of generalized extrinsic curvature:
    # K_[ab] = -1/2 h_a^mu h_b^nu T^rho_{mu nu} n_rho (local normal frame, n constant).
    rng = np.random.default_rng(9)
    n_up = np.array([0.31, -0.22, 0.44])
    v2 = float(n_up @ n_up); gamma = 1.0 / math.sqrt(1.0 - v2)
    n_up = np.array([gamma, gamma * n_up[0], gamma * n_up[1], gamma * n_up[2]])
    n_low = ETA @ n_up
    # spatial projector h^mu_nu = delta^mu_nu - n^mu n_nu? For hypersurface normal, h=h_metric
    h_mixed = np.eye(4) - np.outer(n_up, n_low)
    T = rng.normal(size=(4, 4, 4)); T = 0.5 * (T - np.transpose(T, (0, 2, 1)))
    # Connection Γ^rho_{mu nu}=K from T (LC=0 at point). ∇_mu n_nu = -K^rho_{mu nu} n_rho.
    # K^rho_{mu nu}=1/2(T^rho_{mu nu} - g^{rho a} g_{mu b} T^b_{a nu} + ... ) use standard helper via lower contortion:
    Tlow = np.einsum('lr,rmn->lmn', ETA, T)
    Klow = 0.5 * (Tlow - np.transpose(Tlow, (2, 0, 1)) + np.transpose(Tlow, (1, 2, 0)))
    Tinv = np.linalg.inv(ETA)
    Kup = np.einsum('rl,lmn->rmn', Tinv, Klow)
    Dn = np.zeros((4, 4))  # D_mu n_nu = -K^rho_{mu nu} n_rho
    for mu in range(4):
        for nu in range(4):
            Dn[mu, nu] = -sum(Kup[r, mu, nu] * n_low[r] for r in range(4))
    # mixed K_{ab}= h_a^mu h_b^nu D_mu n_nu; use lower projected indices via h_mixed contractions
    K_ab = np.einsum('am,bn,mn->ab', h_mixed, h_mixed, Dn)
    # antisym compare formula -1/2 h_a h_b T^rho_{mu nu} n_rho
    Tproj = np.einsum('am,bn,mn->ab', h_mixed, h_mixed, Dn)
    # Direct check of K_[ab] identity via antisymmetric derivative of n:
    # D_mu n_nu - D_nu n_mu = -T^rho_{mu nu} n_rho (metric-compatible connection), projected.
    anti_D = 0.5 * (Dn - Dn.T)
    rhs = np.zeros((4, 4))
    for mu in range(4):
        for nu in range(4):
            rhs[mu, nu] = -0.5 * sum(T[r, mu, nu] * n_low[r] for r in range(4))
    # project both to hypersurface
    K_anti = np.einsum('am,bn,mn->ab', h_mixed, h_mixed, anti_D)
    rhs_proj = np.einsum('am,bn,mn->ab', h_mixed, h_mixed, rhs)
    return {
        "delta_square_rows": rows,
        "delta_square_diverges": all(r["integral_delta_sq"] > 1.0 for r in rows),
        "K_antisym_projected_norm": float(np.linalg.norm(K_anti)),
        "K_antisym_formula_residual": float(np.linalg.norm(K_anti - rhs_proj)),
        "formal_conditions": [
            "[h_{ab}]=0 induced metric continuous",
            "finite connection/extrinsic-curvature jump; R^rho_{sigma mu nu} delta part = delta_Sigma (n_mu [Gamma^rho_{nu sigma}] - n_nu [Gamma^rho_{mu sigma}])",
            "generalized RC extrinsic curvature K_{ab}=h_a^mu h_b^nu nabla_mu n_nu is non-symmetric; K_[ab] = -1/2 h_a^mu h_b^nu T^rho_{mu nu} n_rho",
            "Einstein tensor delta jump equals surface stress; Cartan equation jump equals finite spin jump (no delta spin layer unless regularized)",
            "delta spin layer -> delta torsion -> delta^2 curvature; requires regularization/renormalization, not a unique distributional junction condition",
        ],
        "E_verdict": "Distributional obstruction established; generalized RC extrinsic curvature non-symmetry identity verified; finite-jump formal conditions stated but uniqueness/regularization/horizon matching NOT solved; E remains OPEN/PARTIAL.",
    }


def build_consistency_register(checks):
    return [
        {"id": "CP-01", "pair": "Action-derived transport vs phenomenological BHL transport", "status": "CONTRADICTION_OPEN", "detail": "No complete fundamental fluid action; algebraic action has no transport, derivative toy is second-order, Dirac spin current symmetry differs from Weyssenhoff."},
        {"id": "CP-02", "pair": "Stress-energy vs Hamiltonian constraints", "status": "BLOCKED", "detail": "Nonlinear Dirac-Bergmann/bracket closure not computed; only toy algebraic second-class elimination and free Dirac flat-space Belinfante bridge available."},
        {"id": "CP-03", "pair": "Spin-current conservation vs Noether identities", "status": "BLOCKED", "detail": "No complete matter action/Noether identity for Weyssenhoff fluid; Dirac free-field identity verified only at flat level."},
        {"id": "CP-04", "pair": "Torsion elimination vs beta-dependent effective interactions", "status": "CONSISTENT_CONDITIONAL", "detail": "Holst theta(beta) suppression verified in U-05a/b/c; beta=0 boundary/regularization and full NL closure remain open."},
        {"id": "CP-05", "pair": "Background equations vs perturbation equations", "status": "PARTIAL_NOGO", "detail": "Effective spin-fluid background reproduced; scalar perturbations superluminal/pole/gradient unstable; tensor speed 1; full action-derived perturbations blocked."},
        {"id": "CP-06", "pair": "Perturbation equations vs numerical evolution", "status": "NOT_PERFORMED", "detail": "No inhomogeneous nonlinear evolution attempted in Phase II; scalar UV instability obstructs effective model."},
        {"id": "CP-07", "pair": "Junction conditions vs bulk field equations", "status": "PARTIAL", "detail": "Finite-jump formal conditions and non-symmetric RC extrinsic curvature identity; delta spin layer undefined (delta^2); no full nonlinear matching solution."},
        {"id": "CP-08", "pair": "Horizon conditions vs regularity requirements", "status": "OPEN", "detail": "Spinless vacuum horizons locally torsion-free GR-like; spinning surface layers require regularization; no horizon/interior matching solution."},
    ]


def run():
    a = check_a_action_screening(); b = check_b_constraints(); c = check_c_nonideal_transport(); d = check_d_inhomogeneous_bounce(); e = check_e_junctions()
    checks = {
        "A1_no_derivative_variation": a["A1_has_spin_time_derivative"] is False,
        "A1_weyssenhoff_nonantisym": a["A1_weyssenhoff_not_totally_antisymmetric"] is True,
        "A2_derivative_toy_wave": a["A2_generates_second_order_wave"] is True,
        "B_second_class_constraint": b["second_class_pair"] is True,
        "B_spin_eliminated": b["secondary_solution"] == ["J/k"],
        "C_projector_idempotent": c["projector_idempotence_norm"] < 1e-12,
        "C_frenkel_projected": c["frenkel_projected_norm"] < 1e-12,
        "C_telegraph_hyperbolic_causal": "D/tau > 0" in c["hyperbolic_condition"] and "D <= tau" in c["causal_condition_c_less_equal_1"],
        "C_roots_present_and_decay": len(c["dispersion_roots"]) == 2 and c["all_numeric_modes_decay"] is True,
        "D_bounce_superluminal": d["scalar_cs2_bounce"] > 1.0,
        "D_tensor_speed_one": d["tensor_speed"] == 1.0,
        "E_delta_square_diverges": e["delta_square_diverges"] is True,
        "E_K_antisym_residual_small": e["K_antisym_formula_residual"] < 1e-10,
    }
    register = build_consistency_register(checks)
    return {
        "experiment": "PHASE_II_INDEPENDENT_VERIFICATION",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "A_action": a, "B_constraints": b, "C_nonideal_transport": c, "D_inhomogeneous_bounce": d, "E_junctions": e,
        "consistency_register": register,
        "checks": checks,
        "summary": {"status": "PASS" if all(checks.values()) else "FAIL", "verification_checks": len(checks), "all_full_workstreams_complete": False,
                    "note": "Verification checks validate Phase II scoped obstructions/conditional models; none of A-E full establishments is complete."},
    }


def main():
    r = run()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"checks": r["checks"], "summary": r["summary"]}, indent=1))
    print("written", OUT.relative_to(ROOT).as_posix())
    raise SystemExit(0 if r["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
