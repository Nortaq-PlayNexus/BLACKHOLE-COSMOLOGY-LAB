"""U-05a: independent component check of Holst/Immirzi torsion elimination.

Conventions (all explicit):
- Minkowski metric eta = diag(+1,-1,-1,-1), c = hbar = 1.
- Torsion T^rho_{mu nu} = Gamma^rho_{mu nu} - Gamma^rho_{nu mu}.
- Contortion Gamma^rho_{mu nu} = LC + K^rho_{mu nu},
  K_{lambda mu nu} = 1/2 (T_{lambda mu nu} - T_{mu nu lambda} + T_{nu lambda mu}).
- Curvature R^rho_{sigma mu nu} = d_mu Gamma^rho_{nu sigma} - d_nu Gamma^rho_{mu sigma}
  + Gamma^rho_{mu lambda} Gamma^lambda_{nu sigma}
  - Gamma^rho_{nu lambda} Gamma^lambda_{mu sigma}.
- Levi-Civita tensor: eps^{0123} = +1, eps_{0123} = -1.
- Gravitational density: (1/kappa16) [-R(Gamma) + 1/(2 beta) eps^{mu nu rho sigma} R_{mu nu rho sigma}(Gamma)]
  with kappa16 = 16 pi G = 2 kappa_project, kappa_project = 8 pi G.
- Weyssenhoff source channel: L_Sigma = alpha_Sigma Sigma^{ij} U^0 K_{i 0 j},
  U^0 = 1 and Frenkel Sigma^{mu 0} = 0. The index ordering is the channel that
  reproduces the standard minimal-EC spin term; the swapped K_{ij0} channel is
  checked separately as a null/pure-constraint channel.
- Dirac source channel: L_J = eta S_mu J^mu with
  S^sigma = eps^{sigma mu alpha beta} T_{mu alpha beta}, eta = 1/8.

For constant torsion (all that survives algebraic torsion elimination on a
fixed metric background), R(Gamma) and eps R(Gamma) are quadratic in the 24
independent torsion components.  We build their exact 24x24 quadratic forms
from the component definitions, add linear sources, solve the stationary
condition, and compare the resulting effective action with the closed-form
Holst result.

Run:  python -B -X utf8 scripts/verify_holst_elimination.py
"""
from __future__ import annotations

import datetime
import itertools
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"

ETA = np.diag([1.0, -1.0, -1.0, -1.0])
ETA_INV = np.linalg.inv(ETA)
PAIRS = [(i, j) for i in range(4) for j in range(i + 1, 4)]
U_VEC = np.array([1.0, 0.0, 0.0, 0.0])
ETA0 = 1.0 / 8.0  # Dirac minimal torsion coupling in the paper's convention


def _epsilon_up():
    eps = np.zeros((4, 4, 4, 4))
    for p in itertools.permutations(range(4)):
        inversions = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
        eps[p] = -1.0 if inversions else 1.0
    return eps


EPS_UP = _epsilon_up()
EPS_DN = np.einsum("aa,bb,cc,dd,abcd->abcd", ETA, ETA, ETA, ETA, EPS_UP)


def _make_basis():
    basis = []
    for rho in range(4):
        for mu, nu in PAIRS:
            t = np.zeros((4, 4, 4))
            t[rho, mu, nu] = 1.0
            t[rho, nu, mu] = -1.0
            basis.append(t)
    return basis


BASIS = _make_basis()
N_TORSION = len(BASIS)  # 24 independent components in four dimensions


def contortion(t_up):
    """Return K^rho_{mu nu} and all-lower K_{lambda mu nu}."""
    t_low = np.einsum("lr,rmn->lmn", ETA, t_up)
    k_low = np.zeros_like(t_low)
    for l in range(4):
        for m in range(4):
            for n in range(4):
                k_low[l, m, n] = 0.5 * (
                    t_low[l, m, n] - t_low[m, n, l] + t_low[n, l, m]
                )
    k_up = np.einsum("rl,lmn->rmn", ETA_INV, k_low)
    return k_up, k_low


def curvature_invariants(t_up):
    """Constant-torsion R(Gamma) and eps^{l s m n} R_{l s m n}."""
    k_up, _ = contortion(t_up)
    r_up = np.zeros((4, 4, 4, 4))
    for r in range(4):
        for s in range(4):
            for m in range(4):
                for n in range(4):
                    r_up[r, s, m, n] = sum(
                        k_up[r, m, l] * k_up[l, n, s]
                        - k_up[r, n, l] * k_up[l, m, s]
                        for l in range(4)
                    )
    ric = np.zeros((4, 4))
    for s in range(4):
        for n in range(4):
            ric[s, n] = sum(r_up[r, s, r, n] for r in range(4))
    r_scalar = np.einsum("sn,sn->", ETA_INV, ric)
    r_low = np.einsum("lr,rsmn->lsmn", ETA, r_up)
    eps_r = np.einsum("lsmn,lsmn->", EPS_UP, r_low)
    return float(r_scalar), float(eps_r)


def build_quadratic_matrix(fn):
    """Symmetric matrix M with fn(T(x)) = x^T M x by polarization."""
    values = [fn(b) for b in BASIS]
    mat = np.zeros((N_TORSION, N_TORSION))
    for i in range(N_TORSION):
        mat[i, i] = values[i]
    for i in range(N_TORSION):
        for j in range(i + 1, N_TORSION):
            mixed = fn(BASIS[i] + BASIS[j])
            mat[i, j] = mat[j, i] = 0.5 * (mixed - values[i] - values[j])
    return mat


def tensor_from_x(x):
    t = np.zeros((4, 4, 4))
    for coeff, b in zip(x, BASIS):
        t += coeff * b
    return t


def x_from_tensor(t):
    return np.array([t[rho, mu, nu] for rho in range(4) for mu, nu in PAIRS])


def sigma_source_vector(sigma_up):
    """b_Sigma such that L_Sigma = alpha_Sigma * b_Sigma . x."""
    b = np.zeros(N_TORSION)
    for k, basis in enumerate(BASIS):
        _, k_low = contortion(basis)
        b[k] = sum(sigma_up[i, j] * k_low[i, 0, j] for i in range(1, 4) for j in range(1, 4))
    return b


def sigma_source_vector_swapped(sigma_up):
    """Negative control: K_{ij0} ordering (must be a null effective channel)."""
    b = np.zeros(N_TORSION)
    for k, basis in enumerate(BASIS):
        _, k_low = contortion(basis)
        b[k] = sum(sigma_up[i, j] * k_low[i, j, 0] for i in range(1, 4) for j in range(1, 4))
    return b


def current_source_vector(j_up):
    """b_J such that L_J = eta * b_J . x for L_J = eta S_mu J^mu."""
    b = np.zeros(N_TORSION)
    for k, basis in enumerate(BASIS):
        t_low = np.einsum("lr,rmn->lmn", ETA, basis)
        s_up = np.einsum("sabc,abc->s", EPS_UP, t_low)
        s_low = ETA @ s_up
        b[k] = float(s_low @ j_up)
    return b


def effective_coefficients(b1, b2, mat):
    """Return (C11, C22, C12) for L = alpha^2 x^T A x + alpha b.x etc."""
    inv_b1 = np.linalg.solve(mat, b1)
    inv_b2 = np.linalg.solve(mat, b2)
    c11 = -0.25 * float(b1 @ inv_b1)
    c22 = -0.25 * float(b2 @ inv_b2)
    c12 = -0.25 * float(b1 @ inv_b2 + b2 @ inv_b1)
    return c11, c22, c12


def make_sources(seed=20261225):
    rng = np.random.default_rng(seed)
    sigma = np.zeros((4, 4))
    for i in range(1, 4):
        for j in range(i + 1, 4):
            value = rng.normal()
            sigma[i, j] = value
            sigma[j, i] = -value
    j_up = rng.normal(size=4)
    return sigma, j_up


def cross_orientation(sigma, j_up):
    """eps^{mu nu alpha beta} J_mu Sigma_{nu alpha} U_beta in components."""
    val = 0.0
    for mu in range(4):
        for nu in range(4):
            for alpha in range(4):
                for beta in range(4):
                    val += EPS_UP[mu, nu, alpha, beta] * j_up[mu] * sigma[nu, alpha] * U_VEC[beta]
    return float(val)


def run_verification():
    sigma, j_up = make_sources()
    sigma_sq = float(np.einsum("ij,ij->", sigma, sigma))
    j_sq = float(ETA @ j_up @ j_up)
    b_sigma = sigma_source_vector(sigma)
    b_sigma_swapped = sigma_source_vector_swapped(sigma)
    b_j = current_source_vector(j_up)
    cross_eps = cross_orientation(sigma, j_up)

    mr = build_quadratic_matrix(lambda t: curvature_invariants(t)[0])
    me = build_quadratic_matrix(lambda t: curvature_invariants(t)[1])

    rng = np.random.default_rng(11)
    t_random = rng.normal(size=(4, 4, 4))
    t_random = 0.5 * (t_random - np.transpose(t_random, (0, 2, 1)))
    x_random = x_from_tensor(t_random)
    r_test, e_test = curvature_invariants(t_random)

    operator_checks = {
        "torsion_components": N_TORSION,
        "MR_symmetric": bool(np.allclose(mr, mr.T, atol=0, rtol=0)),
        "ME_symmetric": bool(np.allclose(me, me.T, atol=0, rtol=0)),
        "MR_quadratic_reproduction_error": abs(float(x_random @ mr @ x_random) - r_test),
        "ME_quadratic_reproduction_error": abs(float(x_random @ me @ x_random) - e_test),
        "MR_rank": int(np.linalg.matrix_rank(mr)),
        "ME_rank": int(np.linalg.matrix_rank(me)),
        "sigma_source_norm": float(np.linalg.norm(b_sigma)),
        "current_source_norm": float(np.linalg.norm(b_j)),
        "swapped_K_ij0_channel_norm": float(np.linalg.norm(b_sigma_swapped)),
    }

    tol = 1e-9
    betas = [0.25, 0.5, 1.0, 2.0, 10.0, -1.0, -2.0, 1e6]
    trials = []
    all_pass = True
    for beta in betas:
        theta = beta * beta / (beta * beta + 1.0)
        mat = -mr + (1.0 / (2.0 * beta)) * me
        c_ss, c_jj, c_sj = effective_coefficients(b_sigma, b_j, mat)
        pred_ss = theta * 0.25 * sigma_sq
        pred_jj = theta * 6.0 * j_sq
        pred_sj = -theta * cross_eps
        # Effective action with alpha_Sigma = eta = 1 has C_total = c_ss + c_jj + c_sj
        ratios = {
            "spin_over_theta_quarter_sigma_sq": c_ss / pred_ss if pred_ss else None,
            "dirac_over_theta_6_eta_sq_J_sq_unit": c_jj / pred_jj if pred_jj else None,
            "cross_over_minus_theta_eps_J_sigma_U": c_sj / pred_sj if pred_sj else None,
        }
        ok = all(
            r is not None and abs(r - 1.0) < tol for r in ratios.values()
        )
        sw_ss, _, _ = effective_coefficients(b_sigma_swapped, b_j, mat)
        swapped_null = abs(sw_ss) < tol * max(1.0, abs(pred_ss))
        all_pass = all_pass and ok
        trials.append(
            {
                "beta": beta,
                "theta": theta,
                "operator_condition_number": float(np.linalg.cond(mat)),
                "spin_coefficient": c_ss,
                "spin_expected": pred_ss,
                "dirac_coefficient": c_jj,
                "dirac_expected": pred_jj,
                "cross_coefficient": c_sj,
                "cross_expected": pred_sj,
                "ratios": ratios,
                "all_ratios_within_1e-9": ok,
                "swapped_K_ij0_channel_effective_coefficient": sw_ss,
                "swapped_K_ij0_channel_is_null": swapped_null,
            }
        )

    # Bounce scale table: a_b(beta) = a_b(minimal EC) * sqrt(theta), with project M1 a_b=0.2.
    a_b_min = 0.2
    bounce = []
    for beta in [0.25, 0.5, 1.0, 2.0, 10.0, -1.0, -2.0, 1e6]:
        theta = beta * beta / (beta * beta + 1.0)
        a_b = a_b_min * math.sqrt(theta)
        bounce.append(
            {
                "beta": beta,
                "theta": theta,
                "a_b": a_b,
                "a_b_over_minimal": a_b / a_b_min,
            }
        )

    # Minimal-EC and strong-Holst limits, evaluated on the same random sources.
    lim_min = {}
    lim_zero = {}
    for label, beta in [("minimal_EC", 1e12), ("strong_Holst_limit", 1e-8)]:
        theta = beta * beta / (beta * beta + 1.0)
        mat = -mr + (1.0 / (2.0 * beta)) * me
        c_ss, c_jj, c_sj = effective_coefficients(b_sigma, b_j, mat)
        entry = {
            "beta": beta,
            "theta": theta,
            "spin_coefficient": c_ss,
            "dirac_coefficient": c_jj,
            "cross_coefficient": c_sj,
        }
        if label == "minimal_EC":
            lim_min = entry
        else:
            lim_zero = entry

    project_mapping = {
        "kappa_project_equals_8piG": True,
        "kappa16_equals_2_kappa_project": True,
        "weyssenhoff_coupling_alpha_sigma_for_minimal_EC_match": 0.5,
        "spin_invariant_s_sq_equals_half_sigma_sq": True,
        "minimal_EC_q_equals_kappa_project_over_4_s_sq": True,
        "holst_q_of_beta_equals_theta_times_minimal_q": True,
        "baseline_alpha0_equals_kappa_project_hbar_c_sq_over_32": True,
        "holst_baseline_alpha_of_beta_equals_theta_alpha0": True,
        "dirac_eta": ETA0,
        "dirac_action_term_coefficient": "kappa16 * theta * 6 * eta^2 * J_mu J^mu = kappa_project * theta * (3/16) * J_mu J^mu",
        "dirac_qD_of_beta_equals_theta_qD_infinity_under_project_source_normalization": True,
        "note": "The overall theta suppression of the Dirac operator is exact at action level. Mapping it to the project's q_D = 9*kappa/16*(hbar*c*n_f)^2 also uses the project's source-model current averaging convention; that step is conditional.",
    }

    limitations = [
        "Constant torsion on a Minkowski background is used; this is equivalent to algebraic torsion elimination on a fixed metric, not a complete curved-spacetime proof with boundaries.",
        "The Weyssenhoff fluid is represented by the standard phenomenological spin-contortion coupling; a first-principles fluid action is not derived.",
        "The spin-fluid coupling alpha_Sigma=1/2 is fixed by matching the project's minimal Einstein-Cartan q=kappa*s^2/4 term, not by a new microscopic derivation.",
        "The Barbero-Immirzi parameter beta is left free; no quantum-gravity or observational determination of beta is made.",
        "The project's baseline micro-average 1/8 remains a convention/assumption; Holst suppression multiplies it by theta independently of that convention.",
        "No complete Noether identity, derivative-stress b_(mu alpha beta), canonical-to-metric bridge, boundary term or inhomogeneous solution is claimed.",
        "U-05 remains PARTIAL/NOT_RESOLVED overall; only the Holst-action torsion-elimination map (U-05a) is addressed here.",
    ]

    result = {
        "experiment": "U05A_HOLST_TORSION_ELIMINATION",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": {
            "metric": "+---",
            "epsilon_upper_0123": 1,
            "epsilon_lower_0123": -1,
            "torsion_definition": "T^rho_{mu nu}=Gamma^rho_{mu nu}-Gamma^rho_{nu mu}",
            "contortion_definition": "K_{lambda mu nu}=1/2(T_{lambda mu nu}-T_{mu nu lambda}+T_{nu lambda mu})",
            "curvature_definition": "R^rho_{sigma mu nu}=d_mu Gamma^rho_{nu sigma}-d_nu Gamma^rho_{mu sigma}+Gamma^rho_{mu lambda}Gamma^lambda_{nu sigma}-Gamma^rho_{nu lambda}Gamma^lambda_{mu sigma}",
            "gravitational_density": "(1/kappa16)[-R(Gamma)+1/(2 beta) eps^{mu nu rho sigma}R_{mu nu rho sigma}(Gamma)]",
            "kappa16": "16*pi*G = 2*kappa_project",
            "weyssenhoff_channel": "alpha_Sigma*Sigma^{ij}*K_{i 0 j}, U^0=1, Sigma^{mu 0}=0",
            "dirac_channel": "eta*S_mu*J^mu, S^sigma=eps^{sigma mu alpha beta}T_{mu alpha beta}, eta=1/8",
        },
        "source_sample": {
            "sigma_sq": sigma_sq,
            "J_sq": j_sq,
            "eps_J_sigma_U_upper_orientation": cross_eps,
            "sigma_nonzero_components": [[i, j, float(sigma[i, j])] for i in range(1, 4) for j in range(i + 1, 4)],
            "J_components": [float(v) for v in j_up],
        },
        "operator_checks": operator_checks,
        "trials": trials,
        "limits": {"minimal_EC": lim_min, "strong_Holst_limit": lim_zero},
        "bounce_scaling": {
            "formula": "a_b(beta) = a_b(minimal EC) * sqrt(theta), theta = beta^2/(1+beta^2)",
            "reference_a_b_minimal": a_b_min,
            "rows": bounce,
        },
        "project_mapping": project_mapping,
        "limitations": limitations,
        "summary": {
            "status": "PASS" if all_pass else "FAIL",
            "trial_count": len(trials),
            "tolerance": tol,
            "closed_form": "L_eff = kappa16*theta*[(alpha_Sigma^2/4)*Sigma_{mu nu}Sigma^{mu nu} - alpha_Sigma*eta*eps^{mu nu rho sigma}J_mu*Sigma_{nu rho}*U_sigma + 6*eta^2*J_mu J^mu] in the orientation of this script",
            "closed_form_note": "The spin and Dirac terms are positive multiples of Sigma^2 and J^2 respectively; J^2 is negative for a purely spatial axial current in (+---), so the Dirac contribution is negative. The cross-term orientation sign is fixed by eps^{0123}=+1; its magnitude and theta scaling are independent of that choice. All coefficients share the same factor theta=beta^2/(1+beta^2).",
            "all_swapped_channels_null": all(t["swapped_K_ij0_channel_is_null"] for t in trials),
        },
    }
    return result


def main():
    result = run_verification()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "HOLST_ELIMINATION_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result["summary"], indent=1, ensure_ascii=False))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
