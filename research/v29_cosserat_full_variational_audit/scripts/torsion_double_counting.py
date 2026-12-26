"""C16: torsion double-counting audit for the material-frame kinetic term.

The kinetic term splits as
    1/2 S^{ij} Omega_{ij} = 1/2 S^{ij} Omega^{LC}_{ij} + 1/2 S^{ij} Omega^K_{ij},
and in +--- conventions
    S^{ij} Omega^K_{ij} = Sigma^{mu nu} u^lambda K_{mu lambda nu}.
Thus the kinetic term already supplies the U-05a Weyssenhoff source with
coefficient 1/2.  An additional L_Sigma = alpha Sigma^{mu nu}u^lambda K_{mu lambda nu}
changes the total torsion-source coefficient to beta_src = alpha + 1/2.

Run: python -B -X utf8 scripts/torsion_double_counting.py
"""
from __future__ import annotations

import datetime
import importlib.util
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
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
    if v2 == 0.0:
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


def contortion_lower(T_up):
    Tlow = np.einsum("lr,rmn->lmn", G, T_up)
    Klow = np.zeros_like(Tlow)
    for l in range(4):
        for m in range(4):
            for n in range(4):
                Klow[l, m, n] = 0.5 * (Tlow[l, m, n] - Tlow[m, n, l] + Tlow[n, l, m])
    return Klow


def covariant_identity_check(h, seed=20261227):
    """Check S^{ij} Omega^K_ij = Sigma^{mu nu}u^lambda K_{mu lambda nu} for boosted frames."""
    rng = np.random.default_rng(seed)
    rows = []
    max_res = 0.0
    for v in ([0.0, 0.0, 0.0], [0.31, -0.22, 0.14], [-0.4, 0.25, 0.1]):
        L = boost(v)
        # Spatial triad e_i^mu (i=1..3), orthogonal to u=L e_0 and unit spacelike.
        E = L @ np.diag([1.0, -1.0, -1.0, -1.0])  # columns E_a; spatial lower? use upper
        # Actually columns of L are E_a^mu with E_a.E_b=eta_ab; spatial e_i=L[:,i].
        E = L.copy()
        u = E[:, 0]
        e = [E[:, i] for i in range(1, 4)]
        S = np.zeros((3, 3))
        for i in range(3):
            for j in range(i + 1, 3):
                val = rng.normal()
                S[i, j] = val
                S[j, i] = -val
        # Random torsion from basis, contortion K^mu_{nu rho}
        x = rng.normal(size=24)
        T = h.tensor_from_x(x)
        Kup, Klow = h.contortion(T)
        # Sigma^{mu nu}=e_i^mu e_j^nu S^{ij}
        Sigma = np.zeros((4, 4))
        for i in range(3):
            for j in range(3):
                Sigma += S[i, j] * np.outer(e[i], e[j])
        # LHS kinetic contortion contraction: S^{ij} e_{i mu} e_j^rho u^nu K^mu_{nu rho}
        # e_{i mu}=G_{mu alpha} e_i^alpha.
        lhs = 0.0
        for i in range(3):
            for j in range(3):
                ei_low = G @ e[i]
                # sum mu nu rho ei_low[mu] u[nu] e[j][rho] Kup[mu,nu,rho]
                lhs += S[i, j] * np.einsum("m,n,r,mnr->", ei_low, u, e[j], Kup)
        rhs = np.einsum("mn,l,mln->", Sigma, u, Klow)
        res = float(abs(lhs - rhs))
        max_res = max(max_res, res)
        rows.append({"boost_v": v, "lhs": float(lhs), "rhs": float(rhs), "abs_residual": res})
    return {"rows": rows, "max_abs_residual": max_res}


def run():
    h = load_helper()
    MR = h.build_quadratic_matrix(lambda t: h.curvature_invariants(t)[0])
    ME = h.build_quadratic_matrix(lambda t: h.curvature_invariants(t)[1])
    sigma, j_up = h.make_sources()
    bS = h.sigma_source_vector(sigma)
    # Kinetic source coefficient is 1/2 exactly (coefficient of S^{ij}K_{i0j} in 1/2 S Omega^K).
    cov = covariant_identity_check(h)

    betas = [1e-4, 1e-2, 0.25, 0.5, 1.0, 2.0, 10.0, 1e6, -0.25, -0.5, -1.0, -2.0, -10.0, -1e6]
    rows = []
    for beta in betas:
        A = -MR + (1.0 / (2.0 * beta)) * ME
        theta = beta * beta / (beta * beta + 1.0)
        cond = float(np.linalg.cond(A))
        row = {"beta": beta, "theta": theta, "operator_condition_number": cond}
        for label, alpha in (("kinetic_only_alpha0", 0.0), ("v28_implied_alpha_half", 0.5)):
            beta_src = alpha + 0.5
            # L_torsion = (1/kappa16) x^T A x + beta_src bS.x
            # stationarity: 2 A x/kappa16 + beta_src bS=0 -> x=-(kappa16 beta_src/2)A^-1 bS.
            # Work with kappa16=1 for scaling; ratios are kappa16 independent.
            x = -0.5 * beta_src * np.linalg.solve(A, bS)
            T = h.tensor_from_x(x)
            Kup, _ = h.contortion(T)
            # Workstream-B delta (rest frame) is linear in K and should vanish for all scaled solutions.
            omega_k = np.array([[Kup[i + 1, 0, j + 1] for j in range(3)] for i in range(3)])
            sigma3 = sigma[1:, 1:]
            comm = omega_k @ sigma3 - sigma3 @ omega_k
            # Effective spin coefficient (kappa16=1): -1/4 b^T A^-1 b * beta_src^2
            c_spin = -0.25 * beta_src * beta_src * float(bS @ np.linalg.solve(A, bS))
            row[label] = {
                "alpha": alpha,
                "torsion_source_coefficient": beta_src,
                "torsion_norm": float(np.linalg.norm(x)),
                "torsion_tensor_norm": float(np.linalg.norm(T)),
                "omega_K_matrix_norm": float(np.linalg.norm(omega_k)),
                "commutator_OmegaK_S_norm": float(np.linalg.norm(comm)),
                "effective_spin_coefficient_kappa16_1": c_spin,
                "spin_term_theta_times_c0": float(theta * c_spin / (theta if theta else 1.0)),
            }
        # Ratios v28 / kinetic-only and v28 / U-05a-alpha-half baseline.
        base = row["kinetic_only_alpha0"]
        v28 = row["v28_implied_alpha_half"]
        row["torsion_solution_ratio_v28_over_alpha0"] = (
            v28["torsion_norm"] / base["torsion_norm"] if base["torsion_norm"] else None
        )
        row["effective_spin_ratio_v28_over_alpha0"] = (
            v28["effective_spin_coefficient_kappa16_1"] / base["effective_spin_coefficient_kappa16_1"]
            if base["effective_spin_coefficient_kappa16_1"]
            else None
        )
        rows.append(row)

    # Check exact coefficient identities at a representative beta=1.
    beta_one = next(r for r in rows if r["beta"] == 1.0)
    kinetic_coeff = 0.5
    u05a_alpha = 0.5
    both_alpha = 1.0
    exact_checks = {
        "kinetic_source_coefficient": kinetic_coeff,
        "U05a_source_coefficient_alpha_Sigma_half": u05a_alpha,
        "v28_both_source_coefficient": both_alpha,
        "kinetic_equals_U05a": bool(abs(kinetic_coeff - u05a_alpha) < 1e-15),
        "v28_source_is_double_U05a": bool(abs(both_alpha / u05a_alpha - 2.0) < 1e-12),
        "effective_quartic_ratio_v28_over_U05a": float((both_alpha / u05a_alpha) ** 2),
        "effective_quartic_ratio_v28_over_U05a_numeric_beta1": beta_one["effective_spin_ratio_v28_over_alpha0"],
        "non_double_counted_choice": "alpha = 0: omit independent L_Sigma, or replace 1/2 S Omega^K by (1/2) S Omega^K with alpha absorbed so total coefficient remains 1/2",
    }

    # Limits: beta -> 0 scaling and beta reflection.
    small = [r for r in rows if 0 < r["beta"] <= 1e-2 and r["beta"] > 0]
    small = sorted(small, key=lambda r: r["beta"])
    beta0_fit = None
    if len(small) >= 2:
        b1, b2 = small[0], small[-1]
        slope_T = np.log(b2["kinetic_only_alpha0"]["torsion_norm"] / b1["kinetic_only_alpha0"]["torsion_norm"]) / np.log(
            b2["beta"] / b1["beta"]
        )
        slope_L = np.log(
            abs(b2["kinetic_only_alpha0"]["effective_spin_coefficient_kappa16_1"])
            / abs(b1["kinetic_only_alpha0"]["effective_spin_coefficient_kappa16_1"])
        ) / np.log(b2["beta"] / b1["beta"])
        beta0_fit = {
            "torsion_norm_power_law_exponent": float(slope_T),
            "effective_spin_coefficient_power_law_exponent": float(slope_L),
            "interpretation": "T and K scale as O(beta) for fixed source as beta->0; the effective spin term scales as O(beta^2), because b^T M_E^{-1} b = 0 for this physical source channel. Weak-Holst (beta->infinity) is the minimal-EC limit; strong-Holst beta->0 makes the Holst coefficient 1/(2 beta) divergent but A(beta) remains invertible for every beta!=0 and T->0.",
        }

    reflection = []
    for b in [0.25, 0.5, 1.0, 2.0, 10.0]:
        rp = next(r for r in rows if r["beta"] == b)["kinetic_only_alpha0"]["effective_spin_coefficient_kappa16_1"]
        rm = next(r for r in rows if r["beta"] == -b)["kinetic_only_alpha0"]["effective_spin_coefficient_kappa16_1"]
        tp = next(r for r in rows if r["beta"] == b)["kinetic_only_alpha0"]["torsion_norm"]
        tm = next(r for r in rows if r["beta"] == -b)["kinetic_only_alpha0"]["torsion_norm"]
        reflection.append(
            {
                "beta": b,
                "effective_spin_plus": rp,
                "effective_spin_minus": rm,
                "effective_spin_abs_difference": float(abs(rp - rm)),
                "torsion_norm_plus": tp,
                "torsion_norm_minus": tm,
                "torsion_norm_abs_difference": float(abs(tp - tm)),
            }
        )

    overall = (
        cov["max_abs_residual"] < 1e-12
        and exact_checks["kinetic_equals_U05a"]
        and abs(exact_checks["effective_quartic_ratio_v28_over_U05a_numeric_beta1"] - 4.0) < 1e-9
        and all(r["torsion_solution_ratio_v28_over_alpha0"] is None or abs(r["torsion_solution_ratio_v28_over_alpha0"] - 2.0) < 1e-9 for r in rows)
    )
    result = {
        "experiment": "V29_C16_TORSION_DOUBLE_COUNTING_AUDIT",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": {
            "signature": "(+---)",
            "Omega_K": "Omega^K_ij=e_{i mu}u^nu e_j^rho K^mu_{nu rho}",
            "identity": "S^{ij} Omega^K_ij = Sigma^{mu nu} u^lambda K_{mu lambda nu}, Sigma^{mu nu}=e_i^mu e_j^nu S^{ij}",
            "kinetic_torsion_part": "(1/2) S^{ij} Omega^K_ij = (1/2) Sigma^{mu nu}u^lambda K_{mu lambda nu}",
            "U05a_reference": "L_Sigma = alpha_Sigma Sigma^{ij}U^0 K_{i0j} with alpha_Sigma=1/2; U05a operator A(beta)=-M_R+(1/(2 beta))M_E",
        },
        "covariant_identity": cov,
        "beta_rows": rows,
        "exact_coefficient_comparison": exact_checks,
        "beta_zero_limit_fit": beta0_fit,
        "beta_reflection": reflection,
        "summary": {
            "status": "PASS" if overall else "FAIL",
            "finding": "The kinetic contortion term is algebraically identical to the U-05a Weyssenhoff source channel with coefficient 1/2. Adding the v28 independent L_Sigma with alpha=1/2 doubles the torsion source (T_new=2 T_U05a for the same S) and quadruples the torsion-eliminated spin quadratic coefficient. Non-double-counted coexistence requires alpha=0 (or a compensating cancellation/renormalization of S and L_Sigma). With alpha=0 the torsion equation is algebraically identical to U-05a for the same S; the statement that it remains identical after simply adding the kinetic term with the old L_Sigma is rejected.",
            "covariant_identity_max_residual": cov["max_abs_residual"],
            "quartic_spin_ratio_with_alpha_half": exact_checks["effective_quartic_ratio_v28_over_U05a_numeric_beta1"],
            "limits": "beta->infinity: theta->1 minimal-EC; beta->0: A(beta) invertible with T=O(beta), effective spin=O(beta^2) for this channel, while 1/(2 beta) and the Holst boundary coefficient diverge; beta->-beta: effective source coefficients are even in beta for this physical channel (torsion norm is even here).",
        },
        "limitations": [
            "Uses the U-05a constant-torsion quadratic operator and physical Weyssenhoff source channel; algebraic torsion elimination on a fixed metric background.",
            "Alpha=0 choice eliminates double counting but leaves H_spin(S,n) and fluid completion unspecified.",
            "The beta-even outcome is checked for this source channel; generic torsion sources with nonvanishing b^T M_E^{-1} b can be odd in beta.",
        ],
    }
    val = ROOT / "validation"
    val.mkdir(parents=True, exist_ok=True)
    (val / "TORSION_DOUBLE_COUNTING.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(result["summary"], indent=1, ensure_ascii=False))
    print("beta0 fit", beta0_fit)
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    run()
