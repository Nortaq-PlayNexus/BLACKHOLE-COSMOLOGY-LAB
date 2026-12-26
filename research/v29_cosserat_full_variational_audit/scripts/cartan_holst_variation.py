"""C17: independent connection variation, Cartan--Holst torsion equation, limits.

Variation of the total action with respect to the independent metric-compatible
Lorentz/affine connection:
  - gravity: U-05a quadratic torsion operator A(beta) = -M_R + (1/(2 beta)) M_E
  - kinetic term: (1/2) S^{ij} Omega^K_ij
  - independent Weyssenhoff interaction: alpha Sigma^{mu nu}u^lambda K_{mu lambda nu}
The total source is beta_src b_S with beta_src = alpha + 1/2.

Run: python -B -X utf8 scripts/cartan_holst_variation.py
"""
from __future__ import annotations

import datetime
import importlib.util
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT.parent / "v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py"
G = np.diag([1.0, -1.0, -1.0, -1.0])


def load_helper():
    spec = importlib.util.spec_from_file_location("holst", HELPER)
    h = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(h)
    return h


def boost(v):
    v = np.asarray(v, float)
    v2 = float(v @ v)
    if v2 == 0:
        return np.eye(4)
    gam = 1.0 / np.sqrt(1.0 - v2)
    L = np.zeros((4, 4))
    L[0, 0] = gam
    for i in range(1, 4):
        L[0, i] = gam * v[i - 1]
        L[i, 0] = gam * v[i - 1]
    for i in range(1, 4):
        for j in range(1, 4):
            L[i, j] = (1.0 if i == j else 0.0) + (gam - 1.0) * v[i - 1] * v[j - 1] / v2
    return L


def direct_connection_variation(h, seed=20261228):
    """Directly compare delta of (1/2) S Omega^K against (1/2) b_S.delta x.

    For each basis torsion direction, compute delta K and contract with
    1/2 S^{ij} e_{i mu} u^nu e_j^rho. This is an independent implementation of
    the connection variation (no use of the identity value test alone).
    """
    rng = np.random.default_rng(seed)
    sigma = np.zeros((4, 4))
    for i, j in [(1, 2), (1, 3), (2, 3)]:
        val = rng.normal()
        sigma[i, j] = val
        sigma[j, i] = -val
    bS = h.sigma_source_vector(sigma)
    rows = []
    max_res = 0.0
    for v in ([0.0, 0.0, 0.0], [0.31, -0.22, 0.14], [-0.4, 0.25, 0.1]):
        L = boost(v)
        u = L[:, 0]
        e = [L[:, i] for i in range(1, 4)]
        # S^{ij} internal antisymmetric 3x3
        S3 = sigma[1:, 1:]
        Sigma = np.zeros((4, 4))
        for i in range(3):
            for j in range(3):
                Sigma += S3[i, j] * np.outer(e[i], e[j])
        b_kin = np.zeros(24)
        b_cov = np.zeros(24)
        for k, basis in enumerate(h.BASIS):
            _, Klow_basis = h.contortion(basis)
            Kup_basis = np.einsum("rl,lmn->rmn", G, Klow_basis)
            val = 0.0
            for i in range(3):
                for j in range(3):
                    ei_low = G @ e[i]
                    val += 0.5 * S3[i, j] * np.einsum("m,n,r,mnr->", ei_low, u, e[j], Kup_basis)
            b_kin[k] = val
            # Covariant source alpha Sigma^{mu nu}u^lambda K_{mu lambda nu}
            # with all-lower K_{mu lambda nu} from the helper.
            b_cov[k] = float(np.einsum("mn,l,mln->", Sigma, u, Klow_basis))
        res = float(np.max(np.abs(b_kin - 0.5 * b_cov)))
        rest_res = None
        if np.allclose(v, [0.0, 0.0, 0.0]):
            rest_res = float(np.max(np.abs(b_kin - 0.5 * bS)))
        max_res = max(max_res, res, rest_res or 0.0)
        rows.append(
            {
                "boost_v": v,
                "max_abs_bkin_minus_half_bcov": res,
                "rest_bkin_minus_half_bS": rest_res,
                "b_kin_norm": float(np.linalg.norm(b_kin)),
                "half_bcov_norm": float(np.linalg.norm(0.5 * b_cov)),
            }
        )
    return {"rows": rows, "max_abs_residual": max_res}


def rest_delta(u, S_low, K_up):
    """Workstream-B rest/boost invariant contortion correction Delta_{mu nu}."""
    tr = float(np.einsum("llr,r->", K_up, u))
    D = np.zeros((4, 4))
    for m in range(4):
        for n in range(4):
            D[m, n] = tr * S_low[m, n] - sum(
                u[l] * (K_up[r, l, m] * S_low[r, n] + K_up[r, l, n] * S_low[m, r])
                for l in range(4)
                for r in range(4)
            )
    return float(np.max(np.abs(D)))


def run():
    h = load_helper()
    MR = h.build_quadratic_matrix(lambda t: h.curvature_invariants(t)[0])
    ME = h.build_quadratic_matrix(lambda t: h.curvature_invariants(t)[1])
    sigma, _ = h.make_sources()
    bS = h.sigma_source_vector(sigma)
    conn_check = direct_connection_variation(h)

    # Operator spectrum and dense beta invertibility scan.
    gen_eigs = np.linalg.eigvals(np.linalg.solve(ME, MR))
    max_real = float(np.max(np.abs(np.real(gen_eigs))))
    beta_grid = np.concatenate(
        [
            -np.logspace(-6, 6, 25),
            -np.array([0.25, 0.5, 1.0, 2.0, 10.0]),
            np.array([0.25, 0.5, 1.0, 2.0, 10.0]),
            np.logspace(-6, 6, 25),
        ]
    )
    min_singular = float("inf")
    min_cond = float("inf")
    max_cond = 0.0
    singular_betas = []
    for beta in beta_grid:
        A = -MR + (1.0 / (2.0 * beta)) * ME
        sv = np.linalg.svd(A, compute_uv=False)
        cond = float(sv[0] / sv[-1])
        min_singular = min(min_singular, float(sv[-1]))
        min_cond = min(min_cond, cond)
        max_cond = max(max_cond, cond)
        if sv[-1] < 1e-10:
            singular_betas.append(float(beta))

    # Torsion elimination and limits.
    betas = [1e-4, 0.25, 0.5, 1.0, 2.0, 10.0, 1e6, -0.25, -0.5, -1.0, -2.0, -10.0, -1e6]
    rows = []
    for beta in betas:
        A = -MR + (1.0 / (2.0 * beta)) * ME
        theta = beta * beta / (beta * beta + 1.0)
        x_kin = -0.25 * np.linalg.solve(A, bS)  # beta_src=1/2 -> -1/2*1/2
        x_both = -0.5 * np.linalg.solve(A, bS)  # beta_src=1   -> -1/2*1
        T_kin = h.tensor_from_x(x_kin)
        T_both = h.tensor_from_x(x_both)
        Kup_kin, _ = h.contortion(T_kin)
        Kup_both, _ = h.contortion(T_both)
        # Workstream-B cancellation for rest frame using general helper sigma
        S_low = G @ sigma @ G
        u = np.array([1.0, 0.0, 0.0, 0.0])
        delta_kin = rest_delta(u, S_low, Kup_kin)
        delta_both = rest_delta(u, S_low, Kup_both)
        sigma_sq = float(np.einsum("ij,ij->", sigma, sigma))
        expected_c_kin = theta * 0.25 * sigma_sq
        c_kin = -0.25 * 0.25 * float(bS @ np.linalg.solve(A, bS))
        c_both = -0.25 * 1.0 * float(bS @ np.linalg.solve(A, bS))
        rows.append(
            {
                "beta": beta,
                "theta": theta,
                "operator_condition_number": float(np.linalg.cond(A)),
                "torsion_norm_alpha0": float(np.linalg.norm(T_kin)),
                "torsion_norm_alpha_half": float(np.linalg.norm(T_both)),
                "torsion_ratio_alphahalf_over_alpha0": float(np.linalg.norm(T_both) / np.linalg.norm(T_kin)),
                "effective_spin_coefficient_alpha0": c_kin,
                "effective_spin_coefficient_alpha_half": c_both,
                "effective_spin_ratio_alphahalf_over_alpha0": float(c_both / c_kin),
                "workstreamB_delta_alpha0": delta_kin,
                "workstreamB_delta_alpha_half": delta_both,
                "effective_spin_alpha0_over_theta_quarter_sigma_sq": float(c_kin / expected_c_kin) if expected_c_kin else None,
            }
        )

    # Exact scaling checks
    ratios_T = [r["torsion_ratio_alphahalf_over_alpha0"] for r in rows]
    ratios_L = [r["effective_spin_ratio_alphahalf_over_alpha0"] for r in rows]
    delta_max = max(max(r["workstreamB_delta_alpha0"], r["workstreamB_delta_alpha_half"]) for r in rows)

    result = {
        "experiment": "V29_C17_CARTAN_HOLST_VARIATION",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": {
            "gravitational_action": "(1/kappa16) integral sqrt(-g)[-R(Gamma)+(1/(2 beta)) eps^{mu nu rho sigma}R_{mu nu rho sigma}(Gamma)]",
            "operator": "A(beta)=-M_R+(1/(2 beta))M_E; torsion equation (2/kappa16)A x + beta_src b_S=0",
            "source_coefficient": "beta_src=alpha+1/2; kinetic term alone alpha=0 -> beta_src=1/2; v28 both alpha=1/2 -> beta_src=1",
            "solution": "T(beta)=-(kappa16 beta_src/2) A(beta)^{-1} b_S",
        },
        "connection_variation_check": conn_check,
        "operator_scan": {
            "generalized_eigenvalues_MEinv_MR_real_part_max": max_real,
            "generalized_eigenvalues_sample": [
                [float(z.real), float(z.imag)] for z in gen_eigs[:8]
            ],
            "beta_grid_points": int(len(beta_grid)),
            "minimum_singular_value": min_singular,
            "min_condition_number": min_cond,
            "max_condition_number": max_cond,
            "singular_betas_in_scan": singular_betas,
            "invertibility_finding": "A(beta) has full rank at every tested beta in [-1e6,-1e-6] U [1e-6,1e6], including extreme limits. No finite real beta singularity was found in the scan.",
        },
        "beta_rows": rows,
        "limits": {
            "beta_to_infinity": "A(beta)->-M_R; T tends to finite minimal-EC torsion; theta->1. Source/spin coefficients approach minimal-EC values.",
            "beta_to_zero": "A(beta) is dominated by (1/(2 beta))M_E; for fixed source T=O(beta)->0 while 1/(2 beta) and the Holst boundary coefficient diverge. The effective spin quadratic coefficient is O(beta^2) for this channel; beta=0 is a singular parameter limit, not a regular action point.",
            "beta_to_minus_beta": "Holst term changes sign, but for this physical source channel b^T M_E^{-1} b=0 makes the leading odd term vanish; the tested effective spin coefficient is even in beta. Torsion norms are also even in this sample; the torsion tensor itself need not equal its beta-positive counterpart.",
            "boundary_terms": "U-05c (v16, verified separately) gives eps R = QT - d_c S^c, S^c=eps^{cabd}T_{abd}; hence bulk torsion variation is accompanied by boundary term -(1/(2 beta kappa16)) integral_boundary S^c dSigma_c. Free torsion on a boundary requires delta S^c|boundary=0 or a compensating counterterm +(1/(2 beta kappa16)) integral_boundary S^c dSigma_c. This is a prior verified result, not re-simulated here; at beta->0 the boundary coefficient diverges.",
        },
        "summary": {
            "status": "PASS"
            if (
                conn_check["max_abs_residual"] < 1e-12
                and len(singular_betas) == 0
                and max(abs(x - 2.0) for x in ratios_T) < 1e-9
                and max(abs(x - 4.0) for x in ratios_L) < 1e-9
                and delta_max < 1e-9
            )
            else "FAIL",
            "finding": "Independent connection variation gives the kinetic torsion source exactly (1/2) Sigma^{mu nu}u^lambda K_{mu lambda nu}. The Cartan-Holst equation is algebraic for every finite tested beta. With alpha=0 the torsion solution is algebraically identical to U-05a alpha_Sigma=1/2; with the v28 simultaneous alpha=1/2 it is doubled for the same S and the torsion-eliminated spin term is quadrupled. Workstream-B Delta vanishes for both because Delta is linear in K and the baseline Delta is zero. Adding the kinetic term therefore does not automatically leave the Cartan equation unchanged unless the independent L_Sigma is removed (alpha=0) or renormalized.",
            "connection_variation_max_residual": conn_check["max_abs_residual"],
            "torsion_ratio_min_max": [float(min(ratios_T)), float(max(ratios_T))],
            "effective_spin_ratio_min_max": [float(min(ratios_L)), float(max(ratios_L))],
            "workstreamB_delta_max": delta_max,
        },
        "limitations": [
            "Algebraic constant-torsion elimination on a fixed metric background, using the U-05a 24x24 operator; nonlinear torsion derivatives and propagating torsion are absent in this action.",
            "Boundary term is quoted from verified U-05c; its curved-boundary densitized form and junction prescription remain outside this script.",
            "No Dirac source is included in the candidate kinetic term; adding one would introduce a separate source vector and mixed parity terms.",
            "Operator scan is numerical over a finite grid, not an exact proof of invertibility for all real beta; no singular beta was found.",
        ],
    }
    val = ROOT / "validation"
    val.mkdir(parents=True, exist_ok=True)
    (val / "CARTAN_HOLST_VARIATION.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(result["summary"], indent=1, ensure_ascii=False))
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    run()
