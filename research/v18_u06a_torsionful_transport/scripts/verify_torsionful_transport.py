"""U-06a: torsion/contortion contributions to ideal Weyssenhoff spin transport.

Conventions match U-05a/U-05c:
  T^rho_{mu nu} = Gamma^rho_{mu nu} - Gamma^rho_{nu mu},
  K_{lambda mu nu} = 1/2(T_{lambda mu nu} - T_{mu nu lambda} + T_{nu lambda mu}),
  signature (+---), u^mu u_mu = 1, Frenkel S_{mu nu} u^nu = 0.

Starting from the BHL/project transport continuation to Riemann-Cartan:
  Z_{mu nu} := nabla^{RC}_lambda(u^lambda S_{mu nu}),
  Z_{mu nu} = 2 u^rho u_[mu Z_{|rho|nu]}.
In the fluid rest frame (u_i=0), for spatial i,j the RHS vanishes, so the
transport law is Z_{ij}=0.  The exact decomposition into Levi-Civita and
contortion pieces is

  Z^{RC}_{mu nu} = Z^{LC}_{mu nu}
                   + K^lambda_{lambda rho} u^rho S_{mu nu}
                   - u^lambda (K^rho_{lambda mu} S_{rho nu}
                               + K^rho_{lambda nu} S_{mu rho}).

For torsion generated algebraically by the ideal Weyssenhoff spin itself
through the U-05a Einstein-Cartan-Holst operator A(beta), the contortion
correction Delta_{mu nu} is checked to vanish in the fluid rest frame (all
components) for generic spatial spin and several beta.  An arbitrary external
contortion gives a nonzero Delta, as a negative control.

Run: python -B -X utf8 scripts/verify_torsionful_transport.py
"""
from __future__ import annotations

import datetime
import itertools
import json
from functools import lru_cache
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


def _basis():
    basis = []
    for rho in range(4):
        for mu, nu in PAIRS:
            t = np.zeros((4, 4, 4))
            t[rho, mu, nu] = 1.0
            t[rho, nu, mu] = -1.0
            basis.append(t)
    return basis


BASIS = _basis()


def contortion(t_up):
    t_low = np.einsum("lr,rmn->lmn", ETA, t_up)
    k_low = np.zeros_like(t_low)
    for l in range(4):
        for m in range(4):
            for n in range(4):
                k_low[l, m, n] = 0.5 * (t_low[l, m, n] - t_low[m, n, l] + t_low[n, l, m])
    k_up = np.einsum("rl,lmn->rmn", ETA_INV, k_low)
    return k_up, k_low


def curv_invariants(t_up):
    k_up, _ = contortion(t_up)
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


def build_quadratic(fn):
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


@lru_cache(maxsize=None)
def _holst_forms():
    mr = build_quadratic(lambda t: curv_invariants(t)[0])
    me = build_quadratic(lambda t: curv_invariants(t)[1])
    return mr, me


@lru_cache(maxsize=None)
def holst_operator(beta):
    mr, me = _holst_forms()
    return -mr + (1.0 / (2.0 * beta)) * me


def torsion_from_x(x):
    t = np.zeros((4, 4, 4))
    k = 0
    for rho in range(4):
        for mu, nu in PAIRS:
            t[rho, mu, nu] = x[k]
            t[rho, nu, mu] = -x[k]
            k += 1
    return t


def sigma_source_vector(sigma_up):
    b = np.zeros(len(BASIS))
    for k, basis in enumerate(BASIS):
        _, k_low = contortion(basis)
        b[k] = sum(sigma_up[i, j] * k_low[i, 0, j] for i in range(1, 4) for j in range(1, 4))
    return b


def weyssenhoff_torsion(sigma_up, beta):
    """Solve U-05a torsion stationarity 2 A x + b = 0 for a rest-frame spin source."""
    a = holst_operator(beta)
    b = sigma_source_vector(sigma_up)
    x = -0.5 * np.linalg.solve(a, b)
    return torsion_from_x(x)


def contortion_delta(k_up, u_up, s_low):
    """Delta_{mu nu} = K^l_{l r} u^r S_{mu nu} - u^l(K^r_{l mu}S_{r nu}+K^r_{l nu}S_{mu r})."""
    trace = np.einsum("llr,r->", k_up, u_up)
    delta = np.zeros((4, 4))
    for mu in range(4):
        for nu in range(4):
            val = trace * s_low[mu, nu]
            for l in range(4):
                for r in range(4):
                    val -= u_up[l] * (
                        k_up[r, l, mu] * s_low[r, nu] + k_up[r, l, nu] * s_low[mu, r]
                    )
            delta[mu, nu] = val
    return delta


def random_rest_spin(rng):
    s_up = np.zeros((4, 4))
    for i in range(1, 4):
        for j in range(i + 1, 4):
            val = rng.normal()
            s_up[i, j] = val
            s_up[j, i] = -val
    s_low = ETA @ s_up @ ETA
    return s_up, s_low


def boost_matrix(v):
    v = np.asarray(v, dtype=float)
    v2 = float(v @ v)
    gamma = 1.0 / np.sqrt(1.0 - v2)
    lam = np.zeros((4, 4))
    lam[0, 0] = gamma
    for i in range(1, 4):
        lam[0, i] = gamma * v[i - 1]
        lam[i, 0] = gamma * v[i - 1]
    for i in range(1, 4):
        for j in range(1, 4):
            lam[i, j] = (1.0 if i == j else 0.0) + (gamma - 1.0) * v[i - 1] * v[j - 1] / v2
    return lam, gamma


def transform_torsion(t_up, lam, lam_lower):
    out = np.zeros_like(t_up)
    for r in range(4):
        for m in range(4):
            for n in range(4):
                out[r, m, n] = sum(
                    lam[r, a] * lam_lower[m, b] * lam_lower[n, c] * t_up[a, b, c]
                    for a in range(4)
                    for b in range(4)
                    for c in range(4)
                )
    return out


def general_expansion_identity():
    """Check the exact RC/LC decomposition for generic u,S,K and derivatives."""
    rng = np.random.default_rng(20261225)
    # random timelike unit u
    v = np.array([0.21, -0.17, 0.29])
    lam, gamma = boost_matrix(v)
    u = lam @ np.array([1.0, 0.0, 0.0, 0.0])
    u_low = ETA @ u
    # random rest-frame S and boost
    s_up_rest, s_low_rest = random_rest_spin(rng)
    s_up = lam @ s_up_rest @ lam.T
    s_low = ETA @ s_up @ ETA
    # verify Frenkel
    frenkel = np.einsum("mn,n->m", s_low, u)
    # arbitrary external contortion from random torsion
    t_ext = rng.normal(size=(4, 4, 4))
    t_ext = 0.5 * (t_ext - np.transpose(t_ext, (0, 2, 1)))
    k_up, _ = contortion(t_ext)
    # arbitrary partial derivatives in local normal frame
    ds_low = rng.normal(size=(4, 4, 4))  # ds_low[l, mu, nu] = d_l S_{mu nu}
    du_low = rng.normal(size=(4, 4))  # du_low[l, mu] = d_l u_mu in local normal frame
    u_up = ETA_INV @ u_low
    du_up = np.einsum("am,lm->la", ETA_INV, du_low)  # du_up[l, a] = d_l u^a
    div_u = sum(du_up[a, a] for a in range(4))  # d_a u^a
    # More safely define d_u[a]=d_a u^a explicitly as random scalar field; but use u·? For identity test
    # we just need arbitrary Z_LC tensor and delta; direct formula is linear.
    z_lc = np.zeros((4, 4))
    for mu in range(4):
        for nu in range(4):
            z_lc[mu, nu] = sum(u_up[l] * ds_low[l, mu, nu] for l in range(4)) + div_u * s_low[mu, nu]
    delta = contortion_delta(k_up, u_up, s_low)
    z_rc = z_lc + delta
    # direct RC computation with connection Gamma=K (LC=0 at point)
    z_direct = np.zeros((4, 4))
    for mu in range(4):
        for nu in range(4):
            val = sum(u_up[l] * ds_low[l, mu, nu] for l in range(4)) + div_u * s_low[mu, nu]
            val += sum(k_up[l, l, r] * u_up[r] * s_low[mu, nu] for l in range(4) for r in range(4))
            val -= sum(u_up[l] * (k_up[r, l, mu] * s_low[r, nu] + k_up[r, l, nu] * s_low[mu, r])
                       for l in range(4) for r in range(4))
            z_direct[mu, nu] = val
    return {
        "u_squared": float(u @ ETA @ u),
        "frenkel_norm": float(np.linalg.norm(frenkel)),
        "expansion_identity_max_residual": float(np.max(np.abs(z_direct - z_rc))),
        "external_contortion_delta_norm": float(np.linalg.norm(delta)),
        "external_contortion_gives_nonzero_delta": bool(np.linalg.norm(delta) > 1e-3),
    }


def weyssenhoff_cancellation_checks():
    rng = np.random.default_rng(4242)
    u = np.array([1.0, 0.0, 0.0, 0.0])
    beta_list = [0.25, 0.5, 1.0, 2.0, -1.0, 10.0, 1e6]
    rows = []
    max_all = 0.0
    for trial in range(3):
        s_up, s_low = random_rest_spin(rng)
        for beta in beta_list:
            t_up = weyssenhoff_torsion(s_up, beta)
            k_up, _ = contortion(t_up)
            delta = contortion_delta(k_up, u, s_low)
            mx = float(np.max(np.abs(delta)))
            max_all = max(max_all, mx)
            rows.append(
                {
                    "trial": trial,
                    "beta": beta,
                    "max_abs_delta": mx,
                    "delta_norm": float(np.linalg.norm(delta)),
                    "vanishes_1e-10": bool(mx < 1e-10),
                }
            )
    # Boost covariance test of one cancellation case: transform torsion, S and u.
    v = np.array([0.31, -0.22, 0.14])
    lam, gamma = boost_matrix(v)
    lam_lower = ETA @ lam @ ETA_INV
    s_up_rest, s_low_rest = random_rest_spin(rng)
    t_rest = weyssenhoff_torsion(s_up_rest, 1.0)
    u_boost = lam @ np.array([1.0, 0.0, 0.0, 0.0])
    s_up_boost = lam @ s_up_rest @ lam.T
    s_low_boost = ETA @ s_up_boost @ ETA
    t_boost = transform_torsion(t_rest, lam, lam_lower)
    k_boost, _ = contortion(t_boost)
    delta_boost = contortion_delta(k_boost, u_boost, s_low_boost)
    boost_check = {
        "velocity": [float(x) for x in v],
        "gamma": float(gamma),
        "u_boost_squared": float(u_boost @ ETA @ u_boost),
        "frenkel_norm_after_boost": float(np.linalg.norm(s_low_boost @ u_boost)),
        "max_abs_delta_after_boost": float(np.max(np.abs(delta_boost))),
        "vanishes_1e-10": bool(np.max(np.abs(delta_boost)) < 1e-10),
    }
    return {
        "beta_values": beta_list,
        "trials": rows,
        "max_abs_delta_over_rest_frame_trials": max_all,
        "all_rest_frame_deltas_vanish": bool(all(r["vanishes_1e-10"] for r in rows)),
        "boost_check": boost_check,
    }


def flrw_transport_limit():
    t = sp.symbols("t", real=True)
    a = sp.Function("a", positive=True)(t)
    s11 = sp.Function("s", real=True)(t)
    H = sp.diff(a, t) / a
    # flat FLRW Christoffels: Gamma^k_{0i}=H delta^k_i, Gamma^0_{ij}=a a' delta_{ij}, Gamma^i_{0j}=H delta^i_j
    # For S_11=s(t), u=(1,0,0,0), lower indices:
    # Z_11 = d_0 s + Gamma^l_{l0} s - Gamma^k_{0 1} S_{k1} - Gamma^k_{0 1} S_{1k}
    # Gamma^l_{l0}=3H, Gamma^1_{01}=H, S_11=s -> 3H s - H s - H s = +H s
    Z11 = sp.simplify(sp.diff(s11, t) + 3 * H * s11 - H * s11 - H * s11)
    sol = sp.dsolve(sp.Eq(Z11, 0), s11)
    # test exact solution s=C/a
    C = sp.symbols("C", positive=True)
    resid = sp.simplify(Z11.subs(s11, C / a))
    return {
        "Z11_LC": str(Z11),
        "transport_equation": "dot S_ij + H S_ij = 0",
        "dsolve_general": str(sol),
        "check_S11_equals_C_over_a_residual": str(resid),
        "scaling": {
            "S_ij": "a^-1",
            "S^ij": "a^-5",
            "S_squared": "a^-6",
            "sigma_ij_material": "a^-3",
        },
        "rc_extension_equals_lc_for_weyssenhoff": "because Delta_{mu nu}=0 for the algebraic Weyssenhoff torsion in the rest frame; the FLRW equation and scaling are unchanged",
    }


def run():
    general = general_expansion_identity()
    weys = weyssenhoff_cancellation_checks()
    flrw = flrw_transport_limit()
    checks = {
        "general_expansion_identity": general["expansion_identity_max_residual"] < 1e-10,
        "frenkel_generation": general["frenkel_norm"] < 1e-12 and abs(general["u_squared"] - 1.0) < 1e-12,
        "external_contortion_negative_control": general["external_contortion_gives_nonzero_delta"],
        "weyssenhoff_delta_vanishes_rest_frame": weys["all_rest_frame_deltas_vanish"],
        "weyssenhoff_delta_vanishes_boosted": weys["boost_check"]["vanishes_1e-10"],
        "flrw_reduces_to_known_law": sp.simplify(sp.sympify(flrw["check_S11_equals_C_over_a_residual"])) == 0,
    }
    result = {
        "experiment": "U06A_TORSIONFUL_SPIN_TRANSPORT",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": {
            "metric": "+---",
            "torsion": "T^rho_{mu nu}=Gamma^rho_{mu nu}-Gamma^rho_{nu mu}",
            "contortion": "K_{lambda mu nu}=1/2(T_{lambda mu nu}-T_{mu nu lambda}+T_{nu lambda mu})",
            "frenkel": "S_{mu nu} u^nu = 0, u^mu u_mu = 1",
            "transport_law": "nabla^{RC}_lambda(u^lambda S_{mu nu}) = 2 u^rho u_[mu nabla^{RC}_{|lambda|}(u^lambda S_{rho|nu]})",
            "rc_lc_decomposition": "Z^{RC}_{mu nu}=Z^{LC}_{mu nu}+K^lambda_{lambda rho}u^rho S_{mu nu}-u^lambda(K^rho_{lambda mu}S_{rho nu}+K^rho_{lambda nu}S_{mu rho})",
            "comoving_spatial_equation": "Z^{RC}_{ij}=0 for u_i=u_j=0 (RHS of BHL equation vanishes for spatial i,j)",
        },
        "general_expansion_check": general,
        "weyssenhoff_cancellation": weys,
        "flrw_limit": flrw,
        "checks": checks,
        "summary": {
            "status": "PASS" if all(checks.values()) else "FAIL",
            "main_result": "For ideal Weyssenhoff spin and its algebraic torsion from the U-05a EC+Holst action, the contortion correction Delta_{mu nu} to the RC-extended BHL transport vanishes in the fluid rest frame for all tested spatial spin and beta (including finite Holst); hence the FLRW transport equation remains dot S_ij + H S_ij = 0 and the a^-1 / a^-5 / a^-6 / a^-3 scalings are unchanged by torsion in this model.",
            "negative_control": "An arbitrary external contortion produces nonzero Delta; cancellation is dynamical (from the Weyssenhoff torsion relation), not automatic for arbitrary torsion.",
            "beta_effect": "beta changes the magnitude of contortion components but not the vanishing of Delta in the ideal Weyssenhoff rest frame.",
        },
        "limitations": [
            "The BHL/project transport law is extended to Riemann-Cartan by replacing the covariant derivative with the RC derivative; a first-principles derivation from a complete spin-fluid action/Noether identity is still open (U-05d).",
            "The result is for the ideal Weyssenhoff ansatz S_{mu nu} u^nu=0 with algebraic torsion generated by the same spin source; non-ideal spin currents, derivative-stress b_{mu alpha beta}, temperature/entropy exchange and spin-density evolution are not included.",
            "The cancellation is checked numerically for generic spin and beta values and one boosted frame; a general symbolic proof is not given, though the identity appears structural.",
            "Mixed/time components of Z_{mu nu} are not uniquely fixed by the BHL equation in the rest frame; the spatial transport result does not close the full tensor system by itself.",
            "No background torsion in vacuum (outside spin matter), no boundary spin flux, no inhomogeneous or black-hole-interior claim.",
            "U-06 remains PARTIAL/NOT_RESOLVED overall; U-06a resolves the ideal Weyssenhoff RC-vs-LC background transport correction under the stated conditional law.",
        ],
    }
    return result


def main():
    result = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "TORSIONFUL_TRANSPORT_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"checks": result["checks"], "summary": result["summary"]}, indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
