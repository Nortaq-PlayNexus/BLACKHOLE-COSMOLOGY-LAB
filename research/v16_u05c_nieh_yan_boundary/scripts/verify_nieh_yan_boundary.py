"""U-05c: Nieh-Yan boundary decomposition of the Holst term.

Conventions match U-05a:
  T^rho_{mu nu} = Gamma^rho_{mu nu} - Gamma^rho_{nu mu}
  K_{lambda mu nu} = 1/2 (T_{lambda mu nu} - T_{mu nu lambda} + T_{nu lambda mu})
  R^rho_{sigma mu nu} = d_mu Gamma^rho_{nu sigma} - d_nu Gamma^rho_{mu sigma}
                        + Gamma^rho_{mu lambda} Gamma^lambda_{nu sigma}
                        - Gamma^rho_{nu lambda} Gamma^lambda_{mu sigma}
  eps^{0123} = +1, eps_{0123} = -1

On a flat background with coordinate-dependent torsion, direct component
expansion gives the exact identity

  eps^{a b c d} R_{a b c d}(Gamma)
    = -(1/2) eps^{a b c d} T^e_{a c} T_{e b d}
      - d_c S^c,
  S^c := eps^{c a b d} T_{a b d}.

This script verifies the identity symbolically differentiated and evaluated
at generic points for a generic polynomial torsion field, and reproduces the
constant-torsion reduction used in U-05a.  Run:
  python -B -X utf8 scripts/verify_nieh_yan_boundary.py
"""
from __future__ import annotations

import datetime
import itertools
import json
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
        inversions = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
        eps[p] = -1.0 if inversions else 1.0
    return eps


EPS_UP = _epsilon_up()
EPS_DN = np.einsum("aa,bb,cc,dd,abcd->abcd", ETA, ETA, ETA, ETA, EPS_UP)


def make_polynomial_torsion(seed=20261225, degree=2):
    """Return 24 sympy polynomial components T^rho_{mu nu} and their first derivatives."""
    rng = np.random.default_rng(seed)
    xs = sp.symbols("x0 x1 x2 x3", real=True)
    monomials = [sp.Integer(1)]
    monomials += list(xs)
    for i in range(4):
        for j in range(i, 4):
            monomials.append(xs[i] * xs[j])
    if degree < 2:
        monomials = monomials[:1 + 4]
    comps = []
    for rho in range(4):
        for mu, nu in PAIRS:
            expr = sp.Integer(0)
            for mono in monomials:
                c = int(rng.integers(-2, 3))
                if c:
                    expr += c * mono
            # ensure at least one nonzero coefficient per independent component
            if expr == 0:
                expr = sp.Integer(1)
            comps.append(expr)
    derivs = [[sp.diff(c, x) for x in xs] for c in comps]
    return xs, comps, derivs


def evaluate_field(xs, comps, derivs, point):
    comps_fn = sp.lambdify(xs, comps, modules="numpy")
    derivs_fn = sp.lambdify(xs, derivs, modules="numpy")
    vals = np.asarray(comps_fn(*point), dtype=float).reshape(-1)
    dvals = np.asarray(derivs_fn(*point), dtype=float)
    return vals, dvals


def tensors_from_components(vals, dvals=None):
    t_up = np.zeros((4, 4, 4))
    t_low = np.zeros((4, 4, 4))
    dt_up = np.zeros((4, 4, 4, 4))
    dt_low = np.zeros((4, 4, 4, 4))
    k = 0
    for rho in range(4):
        for mu, nu in PAIRS:
            t_up[rho, mu, nu] = vals[k]
            t_up[rho, nu, mu] = -vals[k]
            t_low[rho, mu, nu] = ETA[rho, rho] * vals[k]
            t_low[rho, nu, mu] = -ETA[rho, rho] * vals[k]
            if dvals is not None:
                for d in range(4):
                    dt_up[d, rho, mu, nu] = dvals[k][d]
                    dt_up[d, rho, nu, mu] = -dvals[k][d]
                    dt_low[d, rho, mu, nu] = ETA[rho, rho] * dvals[k][d]
                    dt_low[d, rho, nu, mu] = -ETA[rho, rho] * dvals[k][d]
            k += 1
    return t_up, t_low, dt_up, dt_low


def contortion_and_derivative(t_up, t_low, dt_up, dt_low):
    def make_k(tl):
        kl = np.zeros_like(tl)
        for l in range(4):
            for m in range(4):
                for n in range(4):
                    kl[l, m, n] = 0.5 * (tl[l, m, n] - tl[m, n, l] + tl[n, l, m])
        ku = np.einsum("rl,lmn->rmn", ETA_INV, kl)
        return ku, kl

    k_up, k_low = make_k(t_low)
    dk_up = np.zeros_like(dt_up)
    dk_low = np.zeros_like(dt_low)
    for d in range(4):
        ku_d, kl_d = make_k(dt_low[d])
        dk_up[d] = ku_d
        dk_low[d] = kl_d
    return k_up, k_low, dk_up, dk_low


def curvature_invariants_varying(t_up, t_low, dt_up, dt_low):
    k_up, k_low, dk_up, dk_low = contortion_and_derivative(t_up, t_low, dt_up, dt_low)
    r_up = np.zeros((4, 4, 4, 4))
    for r in range(4):
        for s in range(4):
            for m in range(4):
                for n in range(4):
                    r_up[r, s, m, n] = (
                        dk_up[m, r, n, s]
                        - dk_up[n, r, m, s]
                        + sum(
                            k_up[r, m, l] * k_up[l, n, s]
                            - k_up[r, n, l] * k_up[l, m, s]
                            for l in range(4)
                        )
                    )
    r_low = np.einsum("lr,rsmn->lsmn", ETA, r_up)
    eps_r = float(np.einsum("lsmn,lsmn->", EPS_UP, r_low))
    ric = np.zeros((4, 4))
    for s in range(4):
        for n in range(4):
            ric[s, n] = sum(r_up[r, s, r, n] for r in range(4))
    r_scalar = float(np.einsum("sn,sn->", ETA_INV, ric))
    return r_scalar, eps_r, k_up, k_low


def quadratic_piece_and_divergence(t_up, t_low, dt_low):
    qt = -0.5 * float(np.einsum("abcd,eac,ebd->", EPS_UP, t_up, t_low))
    # S^a = eps^{a b c d} T_{b c d}; div S = eps^{a b c d} d_a T_{b c d}
    s_up = np.einsum("abcd,bcd->a", EPS_UP, t_low)
    div_s = float(np.einsum("abcd,abcd->", EPS_UP, dt_low))
    return qt, s_up, div_s


def verify_point(xs, comps, derivs, point):
    vals, dvals = evaluate_field(xs, comps, derivs, point)
    t_up, t_low, dt_up, dt_low = tensors_from_components(vals, dvals)
    r_scalar, eps_r, k_up, k_low = curvature_invariants_varying(t_up, t_low, dt_up, dt_low)
    qt, s_up, div_s = quadratic_piece_and_divergence(t_up, t_low, dt_low)
    residual = eps_r - (qt - div_s)
    # Constant-torsion reduction at the same point (drop dK terms)
    zero_dt_up = np.zeros_like(dt_up)
    zero_dt_low = np.zeros_like(dt_low)
    _, eps_r_const, _, _ = curvature_invariants_varying(t_up, t_low, zero_dt_up, zero_dt_low)
    const_residual = eps_r_const - qt
    return {
        "point": [float(x) for x in point],
        "R_scalar": r_scalar,
        "eps_R": eps_r,
        "quadratic_QT": qt,
        "S_up": [float(v) for v in s_up],
        "div_S": div_s,
        "identity_residual": residual,
        "constant_torsion_eps_R": eps_r_const,
        "constant_torsion_residual": const_residual,
        "identity_holds_1e-10": bool(abs(residual) < 1e-9 * max(1.0, abs(eps_r), abs(qt), abs(div_s))),
        "constant_reduction_holds_1e-10": bool(abs(const_residual) < 1e-9 * max(1.0, abs(qt))),
    }


def run():
    xs, comps, derivs = make_polynomial_torsion()
    points = [
        (0.23, -0.41, 0.17, 0.09),
        (-0.31, 0.27, -0.13, 0.37),
        (0.07, 0.19, -0.29, -0.11),
    ]
    point_results = [verify_point(xs, comps, derivs, p) for p in points]
    all_identity = all(r["identity_holds_1e-10"] for r in point_results)
    all_const = all(r["constant_reduction_holds_1e-10"] for r in point_results)

    # Holst density decomposition for several beta values at the first point.
    vals, dvals = evaluate_field(xs, comps, derivs, points[0])
    t_up, t_low, dt_up, dt_low = tensors_from_components(vals, dvals)
    _, eps_r, _, _ = curvature_invariants_varying(t_up, t_low, dt_up, dt_low)
    qt, s_up, div_s = quadratic_piece_and_divergence(t_up, t_low, dt_low)
    beta_checks = []
    for beta in [0.25, 1.0, 2.0, -1.0, 10.0]:
        lhs = eps_r / (2.0 * beta)
        rhs = qt / (2.0 * beta) - div_s / (2.0 * beta)
        beta_checks.append(
            {
                "beta": beta,
                "holst_lhs": lhs,
                "quadratic_rhs": qt / (2.0 * beta),
                "boundary_rhs": -div_s / (2.0 * beta),
                "total_rhs": rhs,
                "residual": lhs - rhs,
                "matches_1e-10": bool(abs(lhs - rhs) < 1e-9 * max(1.0, abs(lhs))),
            }
        )

    result = {
        "experiment": "U05C_NIEH_YAN_BOUNDARY",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": {
            "metric": "+---",
            "epsilon_upper_0123": 1,
            "epsilon_lower_0123": -1,
            "identity": "eps^{abcd} R_{abcd}(Gamma) = -(1/2) eps^{abcd} T^e_{ac} T_{ebd} - d_c S^c",
            "S_c": "S^c = eps^{c a b d} T_{a b d}",
            "holst_density": "eps^{abcd} R_{abcd}(Gamma)/(2 beta) = QT/(2 beta) - d_c S^c/(2 beta)",
            "scope": "local identity verified on a flat background with coordinate-dependent polynomial torsion; equivalent local form on curved backgrounds after density factors",
        },
        "polynomial_field": {
            "degree": 2,
            "independent_torsion_components": 24,
            "coordinate_variables": ["x0", "x1", "x2", "x3"],
            "symbolic_derivatives_computed": True,
        },
        "point_checks": point_results,
        "beta_checks": beta_checks,
        "boundary_analysis": {
            "bulk_effect": "No change to the U-05a bulk torsion-eliminated theta(beta) result; the Holst quadratic part still scales as theta.",
            "surface_term": "-(1/(2 beta kappa16)) integral_{boundary} dSigma_c S^c on a region with boundary, for the Holst part.",
            "variation_on_boundary": "delta S_boundary = -(1/(2 beta kappa16)) integral_boundary dSigma_c delta S^c; free torsion variation requires delta S^c|boundary=0 or a compensating boundary counterterm.",
            "counterterm": "+(1/(2 beta kappa16)) integral_boundary dSigma_c S^c cancels the on-shell Holst boundary term for a manifold with boundary (up to the chosen orientation/convention).",
            "closed_or_falloff": "The boundary term vanishes on a closed manifold or with sufficiently rapid torsion falloff/periodic identification; bulk physics is unchanged.",
            "beta_to_zero": "As beta -> 0, the boundary coefficient 1/beta diverges; the boundary prescription/counterterm becomes essential in the strong-Holst limit, while the bulk theta(beta) -> 0 suppression of quadratic source terms remains.",
            "sign_orientation_note": "Overall orientation sign follows eps^{0123}=+1; the identity and boundary coefficient are verified numerically in this convention.",
        },
        "summary": {
            "status": "PASS" if all_identity and all_const and all(b["matches_1e-10"] for b in beta_checks) else "FAIL",
            "all_identity_checks": bool(all_identity),
            "all_constant_reduction_checks": bool(all_const),
            "all_beta_checks": bool(all(b["matches_1e-10"] for b in beta_checks)),
        },
        "limitations": [
            "The component check uses a flat background with coordinate-dependent polynomial torsion; global curved-boundary terms and densitized epsilon factors require the standard covariant exterior-form treatment and are stated, not independently simulated on a curved 4-manifold.",
            "No boundary counterterm is added to the action in U-05a/U-05b; those bulk analyses correspond to closed/no-boundary or fixed-torsion boundary conditions.",
            "No black-hole entropy, torsion charge, junction condition or quantum-gravity claim is made.",
            "U-05 remains PARTIAL/NOT_RESOLVED overall; this resolves the local Nieh-Yan/boundary decomposition of the Holst action (U-05c).",
        ],
    }
    return result


def main():
    result = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "NIEH_YAN_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result["summary"], indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
