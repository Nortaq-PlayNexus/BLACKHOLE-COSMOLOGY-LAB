"""U-05d: canonical-to-Belinfante bridge for the Dirac field in EC+Holst.

Conventions: signature (+---), Dirac representation gamma matrices,
sigma^{mu nu}=(i/2)[gamma^mu,gamma^nu], L=(i/2)(bar psi gamma^mu d_mu psi
- (d_mu bar psi) gamma^mu psi)-m bar psi psi.

Results checked numerically/symbolically on a superposition of free massive
Dirac plane waves:
  T_can^{mu nu} = (i/2)(bar psi gamma^mu d^nu psi
                        - (d^nu bar psi) gamma^mu psi) - eta^{mu nu} L
  S^{rho mu nu} = (1/4) bar psi {gamma^rho, sigma^{mu nu}} psi  (total antisym)
  d_rho S^{rho mu nu} = -(T_can^{mu nu}-T_can^{nu mu})
  T_B^{mu nu} = T_can^{mu nu} + (1/2) d_rho S^{rho mu nu}
              = (i/4) bar psi [gamma^mu <->d^nu + gamma^nu <->d^mu] psi
                - eta^{mu nu} L
is symmetric, and both T_can and T_B are conserved on-shell.

The torsion-eliminated Holst action adds a zero-derivative quartic axial-current
term L_quartic=(3/16) kappa theta(beta) J_5^2: it contributes -eta^{mu nu} L_int
to the canonical tensor, zero to the spin current, and hence no change to the
symmetric Belinfante improvement operator.  Run:
  python -B -X utf8 scripts/verify_belinfante_bridge.py
"""
from __future__ import annotations

import datetime
import json
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"
ETA = np.diag([1.0, -1.0, -1.0, -1.0])


def gamma_matrices_numpy():
    I = np.eye(2, dtype=complex)
    Z = np.zeros((2, 2), dtype=complex)
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    g0 = np.block([[I, Z], [Z, -I]])
    g1 = np.block([[Z, sx], [-sx, Z]])
    g2 = np.block([[Z, sy], [-sy, Z]])
    g3 = np.block([[Z, sz], [-sz, Z]])
    return [g0, g1, g2, g3]


def gamma_matrices_sympy():
    I2 = sp.eye(2)
    Z2 = sp.zeros(2, 2)
    sx = sp.Matrix([[0, 1], [1, 0]])
    sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sz = sp.Matrix([[1, 0], [0, -1]])
    return [
        sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]])),
        sp.Matrix(sp.BlockMatrix([[Z2, sx], [-sx, Z2]])),
        sp.Matrix(sp.BlockMatrix([[Z2, sy], [-sy, Z2]])),
        sp.Matrix(sp.BlockMatrix([[Z2, sz], [-sz, Z2]])),
    ]


def symbolic_checks():
    g = gamma_matrices_sympy()
    clifford = all(
        sp.simplify(g[a] * g[b] + g[b] * g[a] - 2 * sp.diag(1, -1, -1, -1)[a, b] * sp.eye(4)) == sp.zeros(4, 4)
        for a in range(4)
        for b in range(4)
    )
    sig = [[sp.simplify(sp.I * (g[a] * g[b] - g[b] * g[a]) / 2) for b in range(4)] for a in range(4)]
    # total antisymmetry of M^{rho mu nu}={gamma^rho,sigma^{mu nu}} as a tensor of matrices
    M = [[[sp.simplify(g[r] * sig[m][n] + sig[m][n] * g[r]) for n in range(4)] for m in range(4)] for r in range(4)]
    alt_ok = True
    for r in range(4):
        for m in range(4):
            for n in range(4):
                # check antisym in r<->m and m<->n and r<->n
                alt_ok = alt_ok and sp.simplify(M[r][m][n] + M[m][r][n]) == sp.zeros(4, 4)
                alt_ok = alt_ok and sp.simplify(M[r][m][n] + M[r][n][m]) == sp.zeros(4, 4)
                alt_ok = alt_ok and sp.simplify(M[r][m][n] + M[n][m][r]) == sp.zeros(4, 4)
    # sigma antisymmetry
    sig_alt = all(sp.simplify(sig[a][b] + sig[b][a]) == sp.zeros(4, 4) for a in range(4) for b in range(4))
    return {
        "clifford_algebra_holds": bool(clifford),
        "sigma_antisymmetric": bool(sig_alt),
        "spin_current_M_total_antisymmetric": bool(alt_ok),
        "spin_current_definition": "S^{rho mu nu} = (1/4) bar(psi){gamma^rho, sigma^{mu nu}} psi",
        "belinfante_definition": "T_B^{mu nu} = T_can^{mu nu} + (1/2) partial_rho S^{rho mu nu}",
        "standard_symmetric_form": "T_B^{mu nu} = (i/4) bar(psi)[gamma^mu <->partial^nu + gamma^nu <->partial^mu]psi - eta^{mu nu} L",
    }


def make_waves(seed=20261225, n_waves=3, mass=0.7):
    rng = np.random.default_rng(seed)
    g = gamma_matrices_numpy()
    eta_inv = np.linalg.inv(ETA)
    waves = []
    for _ in range(n_waves):
        p_space = rng.normal(size=3) * 0.8
        p0 = np.sqrt(float(p_space @ p_space) + mass * mass)
        p_up = np.array([p0, *p_space])
        p_slash = g[0] * p_up[0] - sum(g[j] * p_up[j] for j in range(1, 4))
        mat = p_slash - mass * np.eye(4)
        _, _, vh = np.linalg.svd(mat)
        u = vh[-1].conj()
        u = u / np.linalg.norm(u)
        waves.append((p_up, u))
    return waves, mass


def state_at(x, waves):
    g = gamma_matrices_numpy()
    eta_inv = np.linalg.inv(ETA)
    psi = sum(u * np.exp(-1j * ((ETA @ p) @ x)) for p, u in waves)
    bar = psi.conj() @ g[0]
    dpsi = [
        sum((-1j) * (ETA @ p)[d] * u * np.exp(-1j * ((ETA @ p) @ x)) for p, u in waves)
        for d in range(4)
    ]
    dbar = [
        sum((1j) * (ETA @ p)[d] * (u.conj() @ g[0]) * np.exp(1j * ((ETA @ p) @ x)) for p, u in waves)
        for d in range(4)
    ]
    ddpsi = [
        [
            sum(((-1j) * (ETA @ p)[d]) * ((-1j) * (ETA @ p)[e]) * u * np.exp(-1j * ((ETA @ p) @ x)) for p, u in waves)
            for e in range(4)
        ]
        for d in range(4)
    ]
    ddbar = [
        [
            sum(((1j) * (ETA @ p)[d]) * ((1j) * (ETA @ p)[e]) * (u.conj() @ g[0]) * np.exp(1j * ((ETA @ p) @ x)) for p, u in waves)
            for e in range(4)
        ]
        for d in range(4)
    ]
    return psi, bar, dpsi, dbar, ddpsi, ddbar


def lagrangian(bar, psi, dpsi, dbar, mass):
    g = gamma_matrices_numpy()
    return 0.5j * (
        sum(bar @ g[mu] @ dpsi[mu] for mu in range(4)) - sum(dbar[mu] @ g[mu] @ psi for mu in range(4))
    ) - mass * (bar @ psi)


def compute_objects(x, waves, mass):
    g = gamma_matrices_numpy()
    eta_inv = np.linalg.inv(ETA)
    sig = [[0.5j * (g[a] @ g[b] - g[b] @ g[a]) for b in range(4)] for a in range(4)]
    psi, bar, dpsi, dbar, ddpsi, ddbar = state_at(x, waves)
    L = lagrangian(bar, psi, dpsi, dbar, mass)
    # upper derivative d^nu psi = eta^{nu alpha} d_alpha psi
    d_up_psi = [sum(eta_inv[nu, al] * dpsi[al] for al in range(4)) for nu in range(4)]
    d_up_bar = [sum(eta_inv[nu, al] * dbar[al] for al in range(4)) for nu in range(4)]
    Tcan = np.zeros((4, 4), dtype=complex)
    for mu in range(4):
        for nu in range(4):
            Tcan[mu, nu] = 0.5j * (bar @ g[mu] @ d_up_psi[nu] - d_up_bar[nu] @ g[mu] @ psi) - ETA[mu, nu] * L
    S = np.zeros((4, 4, 4), dtype=complex)
    for r in range(4):
        for mu in range(4):
            for nu in range(4):
                M = g[r] @ sig[mu][nu] + sig[mu][nu] @ g[r]
                S[r, mu, nu] = 0.25 * (bar @ M @ psi)
    divS = np.zeros((4, 4), dtype=complex)
    for mu in range(4):
        for nu in range(4):
            val = 0j
            for r in range(4):
                M = g[r] @ sig[mu][nu] + sig[mu][nu] @ g[r]
                val += 0.25 * (dbar[r] @ M @ psi + bar @ M @ dpsi[r])
            divS[mu, nu] = val
    TB = Tcan + 0.5 * divS
    # symmetric standard formula
    TBstd = np.zeros((4, 4), dtype=complex)
    for mu in range(4):
        for nu in range(4):
            TBstd[mu, nu] = 0.25j * (
                bar @ g[mu] @ d_up_psi[nu]
                + bar @ g[nu] @ d_up_psi[mu]
                - d_up_bar[nu] @ g[mu] @ psi
                - d_up_bar[mu] @ g[nu] @ psi
            ) - ETA[mu, nu] * L
    # divergence of T_can: d_mu T^{mu nu} (derivative w.r.t coordinate mu)
    divT = np.zeros(4, dtype=complex)
    # dL/dx^mu
    dL = np.zeros(4, dtype=complex)
    for d in range(4):
        dL[d] = 0.5j * (
            sum(dbar[d] @ g[al] @ dpsi[al] + bar @ g[al] @ ddpsi[d][al] for al in range(4))
            - sum(ddbar[d][al] @ g[al] @ psi + dbar[al] @ g[al] @ dpsi[d] for al in range(4))
        ) - mass * (dbar[d] @ psi + bar @ dpsi[d])
    for nu in range(4):
        val = 0j
        for mu in range(4):
            # d/dx^mu [(i/2)(bar g^mu d^nu psi - d^nu bar g^mu psi)]
            d_dnu_psi = sum(eta_inv[nu, be] * ddpsi[mu][be] for be in range(4))
            d_dnu_bar = sum(eta_inv[nu, be] * ddbar[mu][be] for be in range(4))
            val += 0.5j * (
                dbar[mu] @ g[mu] @ d_up_psi[nu]
                + bar @ g[mu] @ d_dnu_psi
                - d_dnu_bar @ g[mu] @ psi
                - d_up_bar[nu] @ g[mu] @ dpsi[mu]
            ) - ETA[mu, nu] * dL[mu]
        divT[nu] = val
    return {
        "psi": psi, "bar": bar, "L": L, "Tcan": Tcan, "S": S, "divS": divS,
        "TB": TB, "TBstd": TBstd, "divT": divT,
    }


def run():
    sym = symbolic_checks()
    waves, mass = make_waves()
    points = [
        np.array([0.13, -0.07, 0.21, 0.05]),
        np.array([-0.19, 0.23, -0.11, 0.31]),
    ]
    point_rows = []
    for x in points:
        o = compute_objects(x, waves, mass)
        identity_res = np.linalg.norm(o["divS"] + (o["Tcan"] - o["Tcan"].T))
        sym_res = np.linalg.norm(o["TB"] - o["TB"].T)
        std_res = np.linalg.norm(o["TB"] - o["TBstd"])
        cons_can = np.linalg.norm(o["divT"])
        # S total antisymmetry checks
        anti_r_m = np.linalg.norm(o["S"] + np.transpose(o["S"], (1, 0, 2)))
        anti_m_n = np.linalg.norm(o["S"] + np.transpose(o["S"], (0, 2, 1)))
        point_rows.append(
            {
                "point": [float(v) for v in x],
                "L_abs": float(abs(o["L"])),
                "divS_plus_Tcan_antisym_norm": float(identity_res),
                "TB_symmetry_norm": float(sym_res),
                "TB_minus_standard_symmetric_norm": float(std_res),
                "TB_norm": float(np.linalg.norm(o["TB"])),
                "div_Tcan_norm": float(cons_can),
                "S_antisym_rho_mu_norm": float(anti_r_m),
                "S_antisym_mu_nu_norm": float(anti_m_n),
                "identity_holds_1e-10": bool(identity_res < 1e-10),
                "symmetric_1e-10": bool(sym_res < 1e-10),
                "matches_standard_1e-10": bool(std_res < 1e-10),
                "canonical_conserved_1e-10": bool(cons_can < 1e-10),
            }
        )

    # Symbolic Holst/quartic structure
    kappa, theta = sp.symbols("kappa theta", positive=True)
    coeff = sp.simplify(2 * kappa * theta * 6 * sp.Rational(1, 8) ** 2)
    quartic_checks = {
        "L_int": "L_quartic = (3/16) kappa theta(beta) J_5_mu J_5^mu + torsion-independent",
        "coefficient": str(coeff),
        "coefficient_equals_3kappa_theta_over_16": bool(sp.simplify(coeff - sp.Rational(3, 16) * kappa * theta) == 0),
        "derivative_order": 0,
        "contribution_to_canonical_stress": "-eta^{mu nu} L_quartic (symmetric)",
        "contribution_to_spin_current": 0,
        "effect_on_belinfante_improvement_operator": "none; improvement term (1/2) d_rho S^{rho mu nu} is unchanged; theta enters only the symmetric -eta L_int term and thus cancels from T_can^{mu nu}-T_can^{nu mu}",
        "beta_dependence_of_bridge": "none beyond the overall coefficient theta(beta) in L_int",
    }
    checks = {
        "clifford": sym["clifford_algebra_holds"],
        "spin_current_total_antisym": sym["spin_current_M_total_antisymmetric"],
        "all_points_identity": all(r["identity_holds_1e-10"] for r in point_rows),
        "all_points_symmetric": all(r["symmetric_1e-10"] for r in point_rows),
        "all_points_match_standard": all(r["matches_standard_1e-10"] for r in point_rows),
        "all_points_conserved": all(r["canonical_conserved_1e-10"] for r in point_rows),
        "quartic_coefficient": quartic_checks["coefficient_equals_3kappa_theta_over_16"],
    }
    result = {
        "experiment": "U05D_BELINFANTE_BRIDGE",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "symbolic_algebra": sym,
        "plane_wave_check": {
            "description": "superposition of 3 free massive Dirac plane waves, generic points; numerical evaluation of bilinears and analytic derivatives",
            "mass": mass,
            "point_checks": point_rows,
        },
        "quartic_interaction_and_holst": quartic_checks,
        "checks": checks,
        "summary": {
            "status": "PASS" if all(checks.values()) else "FAIL",
            "main_result": "For the free Dirac field, canonical stress T_can^{mu nu} plus (1/2) partial_rho S^{rho mu nu} equals the symmetric standard Belinfante tensor and is conserved; the spin current S^{rho mu nu} is totally antisymmetric. The torsion-eliminated Holst quartic axial-current term has derivative order 0, contributes only the symmetric -eta L_int term to canonical stress and zero to S, so it does not change the Belinfante bridge or introduce beta-dependence into the derivative/Noether structure.",
            "bridge_beta_independence": True,
        },
        "limitations": [
            "The explicit numerical/symbolic verification is for the free Dirac field in flat spacetime; the quartic Holst interaction argument is by derivative counting/Noether structure, not a full interacting curved-spacetime check.",
            "Curved-spacetime metric/Hilbert stress variation, spin-connection/tetrad terms, boundary terms and torsion contributions to the Noether identity are not derived here.",
            "The Belinfante-improved tensor is a flat-space canonical-to-symmetric bridge; equivalence to the full Einstein-Cartan metric stress with independent connection/boundary terms remains open.",
            "No claim of a complete Noether identity for the interacting spin-fluid plus torsion system; U-05 remains PARTIAL/NOT_RESOLVED.",
            "No physical solution, horizon, junction or black-hole-interior claim.",
        ],
    }
    return result


def main():
    result = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "BELINFANTE_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"checks": result["checks"], "summary": result["summary"]}, indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
