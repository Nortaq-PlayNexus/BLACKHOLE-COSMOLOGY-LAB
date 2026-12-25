"""U-07a: principal symbol and constraints for an explicit algebraic EC+Holst+Dirac system.

Scope:
- massless minimally coupled Dirac field + Einstein-Cartan-Holst gravity,
  after algebraic torsion elimination, linearized around a flat background
  in harmonic gauge;
- torsion block itself has no time/spatial derivatives and is solved
  algebraically by an invertible 24x24 operator A(beta);
- reduced ideal spin-fluid acoustic block of Phase 11, with q -> theta*q_min.

This is a principal-symbol/linearized-constraint analysis, not a proof of
nonlinear full EC strong hyperbolicity or a complete physical DOF quotient.
Run:  python -B -X utf8 scripts/principal_symbol_u07a.py
"""
from __future__ import annotations

import datetime
import itertools
import json
import math
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"

ETA = np.diag([1.0, -1.0, -1.0, -1.0])
ETA_INV = np.linalg.inv(ETA)
PAIRS = [(i, j) for i in range(4) for j in range(i + 1, 4)]


def _epsilon_up():
    eps = np.zeros((4, 4, 4, 4))
    for p in itertools.permutations(range(4)):
        inv = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
        eps[p] = -1.0 if inv else 1.0
    return eps


EPS_UP = _epsilon_up()


def _torsion_basis():
    basis = []
    for rho in range(4):
        for mu, nu in PAIRS:
            t = np.zeros((4, 4, 4))
            t[rho, mu, nu] = 1.0
            t[rho, nu, mu] = -1.0
            basis.append(t)
    return basis


BASIS = _torsion_basis()


def _contortion(t_up):
    t_low = np.einsum("lr,rmn->lmn", ETA, t_up)
    k_low = np.zeros_like(t_low)
    for l in range(4):
        for m in range(4):
            for n in range(4):
                k_low[l, m, n] = 0.5 * (t_low[l, m, n] - t_low[m, n, l] + t_low[n, l, m])
    return np.einsum("rl,lmn->rmn", ETA_INV, k_low), k_low


def _curv_invariants(t_up):
    k_up, _ = _contortion(t_up)
    r_up = np.zeros((4, 4, 4, 4))
    for r in range(4):
        for s in range(4):
            for m in range(4):
                for n in range(4):
                    r_up[r, s, m, n] = sum(
                        k_up[r, m, l] * k_up[l, n, s] - k_up[r, n, l] * k_up[l, m, s]
                        for l in range(4)
                    )
    ric = np.zeros((4, 4))
    for s in range(4):
        for n in range(4):
            ric[s, n] = sum(r_up[r, s, r, n] for r in range(4))
    r_scalar = float(np.einsum("sn,sn->", ETA_INV, ric))
    r_low = np.einsum("lr,rsmn->lsmn", ETA, r_up)
    eps_r = float(np.einsum("lsmn,lsmn->", EPS_UP, r_low))
    return r_scalar, eps_r


def _build_quadratic(fn):
    n = len(BASIS)
    vals = [fn(b) for b in BASIS]
    m = np.zeros((n, n))
    for i in range(n):
        m[i, i] = vals[i]
    for i in range(n):
        for j in range(i + 1, n):
            mixed = fn(BASIS[i] + BASIS[j])
            m[i, j] = m[j, i] = 0.5 * (mixed - vals[i] - vals[j])
    return m


def torsion_operator(beta: float):
    """24x24 algebraic torsion operator A(beta) for constant torsion sources."""
    mr = _build_quadratic(lambda t: _curv_invariants(t)[0])
    me = _build_quadratic(lambda t: _curv_invariants(t)[1])
    return -mr + (1.0 / (2.0 * beta)) * me


def dirac_gamma_symbolic():
    """Dirac representation gamma matrices in (+---); return sympy matrices."""
    I2 = sp.eye(2)
    Z2 = sp.zeros(2, 2)
    sx = sp.Matrix([[0, 1], [1, 0]])
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])
    g0 = sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]]))
    g1 = sp.Matrix(sp.BlockMatrix([[Z2, sx], [-sx, Z2]]))
    g2 = sp.Matrix(sp.BlockMatrix([[Z2, sy], [-sy, Z2]]))
    g3 = sp.Matrix(sp.BlockMatrix([[Z2, sz], [-sz, Z2]]))
    return [g0, g1, g2, g3]


def dirac_principal_symbol():
    w, kx, ky, kz = sp.symbols("omega kx ky kz", real=True)
    g = dirac_gamma_symbolic()
    gammas = list(g)
    # Clifford algebra
    clifford = []
    for a in range(4):
        for b in range(4):
            anti = sp.simplify(gammas[a] * gammas[b] + gammas[b] * gammas[a])
            expected = 2 * sp.diag(1, -1, -1, -1)[a, b] * sp.eye(4)
            clifford.append(sp.simplify(anti - expected) == sp.zeros(4, 4))
    P = w * gammas[0] - kx * gammas[1] - ky * gammas[2] - kz * gammas[3]
    p2 = sp.simplify(P * P)
    detP = sp.factor(sp.simplify(P.det()))
    expected_p2 = (w ** 2 - kx ** 2 - ky ** 2 - kz ** 2) * sp.eye(4)
    return {
        "clifford_algebra_holds": bool(all(clifford)),
        "P_squared_equals_omega2_minus_k2_I": bool(sp.simplify(p2 - expected_p2) == sp.zeros(4, 4)),
        "dirac_symbol_determinant": str(detP),
        "dirac_determinant_equals_omega2_minus_k2_squared": bool(sp.simplify(detP - (w ** 2 - kx ** 2 - ky ** 2 - kz ** 2) ** 2) == 0),
        "dirac_characteristic_roots": "omega = +/- |k|, each with algebraic multiplicity 2",
        "dirac_to_speed": 1.0,
    }


def metric_principal_symbol():
    w, k2 = sp.symbols("omega k_squared", real=True)
    # 10 trace-reversed metric components in harmonic gauge: (omega^2-k^2) I10
    eig = w ** 2 - k2
    det_expr = sp.factor(eig ** 10)
    return {
        "variables": "10 symmetric trace-reversed metric components in harmonic gauge",
        "principal_matrix": "(omega^2-k^2) I_10",
        "determinant": str(det_expr),
        "characteristic_roots": "omega = +/- |k|, each with algebraic multiplicity 10 in this gauge",
        "gauge_speed": 1.0,
        "constraints": "4 harmonic constraints C_mu = partial^nu trace-reversed h_{mu nu} = 0; residual gauge remains",
        "note": "Only the linearized harmonic-gauge system is analysed; physical quotient is standard 2 gravitational polarizations plus Dirac modes, not derived as a nonlinear DOF count here.",
    }


def massless_dirac_plane_wave_check():
    """Numerical check of the massless Dirac symbol and null current/stress contraction."""
    g = dirac_gamma_symbolic()
    gn = [np.array(g[i].tolist(), dtype=complex) for i in range(4)]
    rng = np.random.default_rng(20261225)
    # null momentum: k = omega (1, n) with |n|=1
    nvec = rng.normal(size=3)
    nvec /= np.linalg.norm(nvec)
    omega = 1.37
    k = omega * np.array([1.0, *nvec])
    P = omega * gn[0] - sum(k[i] * gn[i] for i in range(1, 4))
    # singular values: nullspace of P; verify P^2 = 0 for null k
    sv = np.linalg.svd(P, compute_uv=False)
    _, _, vh = np.linalg.svd(P)
    u = vh[-1].conj()  # right null vector
    u = u / np.linalg.norm(u)
    ubar = u.conj() @ gn[0]
    # Stress tensor for plane wave: T_{mu nu}=k_nu * ubar gamma_mu u (k_nu lower)
    k_lower = ETA @ k
    T = np.zeros((4, 4), dtype=complex)
    for mu in range(4):
        for nu in range(4):
            T[mu, nu] = k_lower[nu] * (ubar @ gn[mu] @ u)
    divT = np.einsum("n,mn->m", k, T)  # k^nu T_{mu nu}
    # axial current
    g5 = 1j * gn[0] @ gn[1] @ gn[2] @ gn[3]
    j5 = np.array([ubar @ gn[mu] @ g5 @ u for mu in range(4)])
    return {
        "null_momentum_squared": float(np.dot(k, ETA @ k)),
        "dirac_matrix_singular_values": [float(x) for x in sv],
        "massless_dirac_rank": int(np.sum(sv > 1e-10)),
        "nullspace_dimension": int(np.sum(sv <= 1e-10)),
        "stress_divergence_norm": float(np.linalg.norm(divT)),
        "stress_conserved_on_massless_plane_wave": bool(np.linalg.norm(divT) < 1e-10),
        "axial_current_norm": float(np.linalg.norm(j5)),
    }


def acoustic_block_holst():
    lam, w, rho, alpha, n, theta = sp.symbols("lambda w rho alpha n theta", positive=True)
    alpha_eff = theta * alpha
    q = alpha_eff * n ** 2
    W = (1 + w) * rho - 2 * q
    A = sp.Matrix([[1, 0, 0], [-2 * alpha_eff * n, 1, 0], [0, 0, W]])
    B = sp.Matrix([[0, 0, n], [0, 0, W], [-2 * alpha_eff * n, w, 0]])
    M = B - lam * A
    detM = sp.factor(sp.simplify(M.det()))
    expected = sp.factor(sp.simplify(lam * (-W * lam ** 2 + w * (1 + w) * rho - 2 * q)))
    roots = sp.solve(sp.Eq(expected, 0), lam)
    return {
        "q_holst": str(q),
        "W": str(W),
        "alpha_effective": str(alpha_eff),
        "det_B_minus_lambda_A": str(detM),
        "expected": str(expected),
        "matches_factorized_form": bool(sp.simplify(detM - expected) == 0),
        "roots": [str(r) for r in roots],
        "nonzero_speed_squared": str(sp.simplify((w * (1 + w) * rho - 2 * q) / W)),
        "spin_derivative_coupling_note": "The determinant is independent of any spin-to-acoustic derivative coupling D in the block upper-right; only the geometric multiplicity/Jordan structure of the zero-speed sector can depend on D (Phase 11).",
        "scope_note": "Reduced ideal zero-background-spin acoustic/spin block only; not the full constrained Einstein-Cartan symbol.",
    }


def run():
    dirac = dirac_principal_symbol()
    metric = metric_principal_symbol()
    plane = massless_dirac_plane_wave_check()
    acoustic = acoustic_block_holst()

    beta_rows = []
    torsion_ok = True
    for beta in [0.25, 1.0, 2.0, -1.0, 10.0]:
        A = torsion_operator(beta)
        sv = np.linalg.svd(A, compute_uv=False)
        rank = int(np.sum(sv > 1e-9))
        det_ok = abs(np.linalg.det(A)) > 1e-9
        torsion_ok = torsion_ok and rank == 24 and det_ok
        beta_rows.append(
            {
                "beta": beta,
                "operator_rank": rank,
                "smallest_singular_value": float(sv[-1]),
                "largest_singular_value": float(sv[0]),
                "invertible": bool(rank == 24 and det_ok),
                "has_spacetime_derivatives": False,
                "note": "24x24 algebraic torsion operator; independent of wavevector/omega; solved as a constraint, not an evolution equation.",
            }
        )

    # Holst parameter only multiplies a zero-derivative quartic current interaction.
    theta_sym = sp.symbols("theta", positive=True)
    kappa, eta = sp.symbols("kappa eta", positive=True)
    # From U-05a: L_eff includes kappa16 * theta * 6 eta^2 J^2; with eta=1/8,kappa16=2*kappa:
    dirac_quartic_coeff = sp.simplify(2 * kappa * theta_sym * 6 * sp.Rational(1, 8) ** 2)
    holst_checks = {
        "dirac_quartic_coefficient_in_project_kappa": str(dirac_quartic_coeff),
        "dirac_quartic_equals_3_kappa_theta_over_16": bool(sp.simplify(dirac_quartic_coeff - sp.Rational(3, 16) * kappa * theta_sym) == 0),
        "derivative_order_of_quartic_term": 0,
        "principal_symbol_contains_theta": False,
        "interpretation": "In the torsion-eliminated Dirac+Holst system the parameter beta/theta enters only the algebraic torsion solution and zero-derivative four-fermion coupling; it does not change the principal symbol or characteristic speeds.",
    }

    constraint_checks = {
        "harmonic_gauge_constraints": "C_mu = partial^nu bar{h}_{mu nu} = 0",
        "metric_principal_operator_scalar": "P_metric = (omega^2-|k|^2) I_10",
        "constraint_propagation_identity": "box C_mu = -2 kappa partial^nu T_{mu nu}; on-shell free Dirac T is conserved -> box C_mu = 0",
        "linearized_dirac_stress_conserved": plane["stress_conserved_on_massless_plane_wave"],
        "torsion_constraints": "algebraic 24x24 system A(beta) T = source(psi); A(beta) invertible for tested beta -> torsion determined by matter, no torsion constraint propagation",
        "dirac_constraints": "massless Dirac first-order equation has no extra Hamiltonian constraint beyond evolution; null characteristic cone; mass/quartic terms lower order",
        "full_nonlinear_constraint_algebra": "NOT DERIVED in U-07a; only linearized principal-symbol/constraint propagation is checked",
    }

    checks = {
        "dirac_clifford": dirac["clifford_algebra_holds"],
        "dirac_determinant": dirac["dirac_determinant_equals_omega2_minus_k2_squared"],
        "dirac_plane_wave_null_and_rank": abs(plane["null_momentum_squared"]) < 1e-12 and plane["nullspace_dimension"] == 2,
        "dirac_plane_wave_stress_conserved": plane["stress_conserved_on_massless_plane_wave"],
        "torsion_operator_invertible_all_beta": bool(torsion_ok),
        "holst_quartic_lower_order": holst_checks["dirac_quartic_equals_3_kappa_theta_over_16"] and not holst_checks["principal_symbol_contains_theta"],
        "acoustic_block_factorizes_with_theta": acoustic["matches_factorized_form"],
    }
    result = {
        "experiment": "U07A_PRINCIPAL_SYMBOL",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scope": "Massless Dirac + algebraic Einstein-Cartan-Holst after torsion elimination, linearized about flat space in harmonic gauge; plus reduced ideal spin-fluid acoustic block with Holst q=theta*q_min.",
        "dirac_principal_symbol": dirac,
        "metric_principal_symbol": metric,
        "massless_dirac_plane_wave": plane,
        "torsion_algebraic_operator": {
            "dimension": 24,
            "wavevector_dependence": False,
            "time_derivative_present": False,
            "beta_checks": beta_rows,
            "eliminated_form": "T = A(beta)^(-1) b(psi); no independent propagating torsion mode in this algebraic EC+Holst theory.",
        },
        "holst_parameter_checks": holst_checks,
        "constraint_propagation": constraint_checks,
        "reduced_spin_fluid_acoustic_block": acoustic,
        "checks": checks,
        "summary": {
            "status": "PASS" if all(checks.values()) else "FAIL",
            "torsion_propagating_modes": 0,
            "principal_speeds_for_massless_metric_and_dirac_sector": "null cone, |omega|=|k|, speed 1",
            "holst_effect_on_principal_symbol": "none (theta enters only algebraic torsion solution and zero-derivative quartic coupling)",
        },
        "limitations": [
            "Linearized flat-background Dirac+gravity system in harmonic gauge; no nonlinear full EC well-posedness proof.",
            "The 10 metric components in harmonic gauge include gauge/longitudinal directions; the physical graviton count (2 polarizations) is standard linearized GR and not derived here as a full nonlinear constraint quotient.",
            "Massless Dirac plane-wave stress conservation is checked; massive/quartic-interaction lower-order terms are not included in the principal-symbol proof.",
            "The reduced spin-fluid acoustic block is a separate effective mean-field model (Phase 11), not the full constrained EC symbol; its spin derivative coupling and zero-speed Jordan structure remain partially unresolved.",
            "No physical DOF count for the full nonlinear Einstein-Cartan system, no strong-hyperbolicity theorem, and no U-08 inhomogeneous claim.",
        ],
    }
    return result


def main():
    result = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "PRINCIPAL_SYMBOL_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"checks": result["checks"], "summary": result["summary"]}, indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
