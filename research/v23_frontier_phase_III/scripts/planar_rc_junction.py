"""Phase III Workstream E: planar Riemann-Cartan thin-wall junction example.

Signature (-,+,+,+), Gaussian normal coordinate z across wall z=0:
  ds^2 = -f(z) dt^2 + dx^2 + dy^2 + dz^2,  f continuous, f'(0+)-f'(0-) = Delta p.
At the wall metric is diag(-1,1,1,1).  A finite jump of connection Gamma across
z=0 gives distributional curvature
  R^rho_{sigma mu nu}^{delta} = delta(z) (n_mu [Gamma^rho_{nu sigma}] - n_nu [Gamma^rho_{mu sigma}]),
with n_mu = delta_mu^z.  We compute delta Ricci/Einstein from this formula for:
  (1) torsion-free planar wall (metric derivative jump);
  (2) a wall with an additional finite contortion/torsion jump.
The example tests the finite-jump junction framework of Phase II; it does not
solve the nonlinear horizon/interior matching problem.

Run: python -B -X utf8 scripts/planar_rc_junction.py
"""
from __future__ import annotations
import datetime, json, itertools
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"
G = np.diag([-1.0, 1.0, 1.0, 1.0])
GINV = np.linalg.inv(G)


def delta_einstein(jump_gamma):
    """jump_gamma[rho,mu,nu]=[Gamma^rho_{mu nu}], n_mu=delta_mu^z."""
    n = np.array([0.0, 0.0, 0.0, 1.0])
    # R^rho_{sigma mu nu}^delta
    Rd = np.zeros((4, 4, 4, 4))
    for rho in range(4):
        for sigma in range(4):
            for mu in range(4):
                for nu in range(4):
                    Rd[rho, sigma, mu, nu] = n[mu] * jump_gamma[rho, nu, sigma] - n[nu] * jump_gamma[rho, mu, sigma]
    # Ricci R_{sigma nu} = R^rho_{sigma rho nu}
    Ric = np.zeros((4, 4))
    for sigma in range(4):
        for nu in range(4):
            Ric[sigma, nu] = sum(Rd[rho, sigma, rho, nu] for rho in range(4))
    Rsc = np.einsum("sn,sn->", GINV, Ric)
    # lower Ric_{mu nu}=G_{mu a}Ric^a_nu; compute mixed then lower: G_{mu nu}=R_{mu nu}-1/2 g_{mu nu}R
    # First lower R_{mu nu}=g_{mu a} Ric[a,nu]
    Ric_low = G @ Ric
    G_low = Ric_low - 0.5 * G * Rsc
    # mixed G^mu_nu = g^{mu a} G_{a nu}
    G_mix = GINV @ G_low
    return {"R_delta": Rd, "Ric_delta_low": Ric_low, "R_scalar_delta": float(Rsc), "G_delta_low": G_low, "G_delta_mixed": G_mix}


def contortion_lower_from_torsion_jump(tor_up):
    t_low = np.einsum("lr,rmn->lmn", G, tor_up)
    k_low = np.zeros_like(t_low)
    for l in range(4):
        for m in range(4):
            for n in range(4):
                k_low[l, m, n] = 0.5 * (t_low[l, m, n] - t_low[m, n, l] + t_low[n, l, m])
    k_up = np.einsum("rl,lmn->rmn", GINV, k_low)
    return k_up, k_low


def run():
    # torsion-free metric derivative jump: f'(+)-f'(-)=dp, f(0)=1
    dp = 1.0
    jg_lc = np.zeros((4, 4, 4))
    jg_lc[0, 0, 3] = dp / 2.0  # Gamma^t_{tz}
    jg_lc[0, 3, 0] = dp / 2.0
    jg_lc[3, 0, 0] = dp / 2.0  # Gamma^z_{tt}
    r_lc = delta_einstein(jg_lc)
    # Torsion jump example: totally spatial T^z_{xy} jump = tau (antisymmetric x,y)
    tau = 0.7
    jt = np.zeros((4, 4, 4))
    jt[3, 1, 2] = tau
    jt[3, 2, 1] = -tau
    jk_up, jk_low = contortion_lower_from_torsion_jump(jt)
    jg_tot = jg_lc + jk_up
    r_tot = delta_einstein(jg_tot)
    r_tor_only = delta_einstein(jk_up)
    # normal components should vanish in these symmetric examples
    normal_idx = [(3, 3), (0, 3), (3, 0), (1, 3), (3, 1), (2, 3), (3, 2)]
    normal_ok = all(abs(r_lc["G_delta_mixed"][a, b]) < 1e-12 for a, b in normal_idx)
    normal_ok_tot = all(abs(r_tot["G_delta_mixed"][a, b]) < 1e-12 for a, b in normal_idx)
    # Compare torsion contribution to G_delta_mixed
    diff = r_tot["G_delta_mixed"] - r_lc["G_delta_mixed"]
    result = {
        "experiment": "PHASE_III_PLANAR_RC_JUNCTION",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": "signature (-,+,+,+); Gaussian normal z; finite jump [Gamma^rho_{mu nu}]; delta curvature formula R^rho_{sigma mu nu}^delta=delta(z)(n_mu[Gamma^rho_{nu sigma}]-n_nu[Gamma^rho_{mu sigma}])",
        "torsion_free_wall": {
            "f_prime_jump_dp": dp,
            "jump_Gamma_nonzero": [[r, m, n, float(jg_lc[r, m, n])] for r in range(4) for m in range(4) for n in range(4) if jg_lc[r, m, n] != 0],
            "G_delta_mixed": [[float(v) for v in row] for row in r_lc["G_delta_mixed"]],
            "G_delta_low": [[float(v) for v in row] for row in r_lc["G_delta_low"]],
            "normal_components_vanish": bool(normal_ok),
            "surface_stress_pattern": f"G_delta_mixed diagonal = {np.diag(r_lc['G_delta_mixed']).round(12).tolist()} for dp={dp}; normal components zero",
        },
        "torsion_step_wall": {
            "torsion_jump_Tz_xy": tau,
            "contortion_jump_nonzero": [[r, m, n, float(jk_up[r, m, n])] for r in range(4) for m in range(4) for n in range(4) if jk_up[r, m, n] != 0],
            "G_delta_mixed_total": [[float(v) for v in row] for row in r_tot["G_delta_mixed"]],
            "G_delta_mixed_torsion_only": [[float(v) for v in row] for row in r_tor_only["G_delta_mixed"]],
            "torsion_contribution_to_G_delta_mixed": [[float(v) for v in row] for row in diff],
            "torsion_changes_surface_stress": bool(np.linalg.norm(diff) > 1e-6),
            "normal_components_vanish": bool(normal_ok_tot),
            "delta_square_obstruction": "Finite step torsion avoids delta^2; an actual delta surface spin would make K*K contain delta^2 and is not assigned a finite junction condition here.",
        },
        "formal_junction_conditions": [
            "[h_ab]=0 induced metric continuous",
            "finite [Gamma^rho_{mu nu}], finite generalized extrinsic curvature K_ab",
            "G^delta_{ab} defines the surface stress via Einstein equation; normal-normal and normal-tangential components must vanish for an isolated wall with no normal flux",
            "Cartan equation jump [T]=A(beta)^-1 [spin current] for finite jumps; no unregularized delta spin layer",
        ],
        "summary": {
            "status": "PASS" if normal_ok and normal_ok_tot and np.linalg.norm(diff) > 1e-6 else "FAIL",
            "provenance": "Planar finite-jump example only; not a full nonlinear horizon/interior/junction solution.",
        },
        "limitations": [
            "Planar static wall in Gaussian normal coordinates; no spherical/black-hole horizon solution.",
            "Surface stress inferred from delta Einstein tensor; full nonlinear constraint compatibility and exterior matching not solved.",
            "Torsion/contortion jump chosen as a simple test; uniqueness/regularization dependence of surface spin layers remains open.",
            "Signature (-,+,+,+) differs from the project's (+---) bulk conventions; tensor signs must be translated for comparison.",
        ],
    }
    return result


def main():
    r = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "PLANAR_RC_JUNCTION_RESULTS.json"
    out.write_text(json.dumps(r, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(r["summary"], indent=1))
    print("torsion-free G_mixed[:-]", np.array(r["torsion_free_wall"]["G_delta_mixed"]))
    print("diff torsion", np.array(r["torsion_step_wall"]["torsion_contribution_to_G_delta_mixed"]))
    raise SystemExit(0 if r["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
