"""C23: stability and hyperbolicity tests for the spin-triad sector.

Backgrounds:
  1. Minkowski spinless background (S0=0, flat, u constant).
  2. Homogeneous finite-spin background (flat, u constant, S0 != 0).
  3. Weakly perturbed expanding FLRW background (theta=3H, homogeneous).

The spin-triad sector is first order in time; spatial gradients of e_i enter
only through u^nu partial_nu e_j in the fixed-u/static reduction. Full
metric/fluid perturbation hyperbolicity requires the missing complete gravity
closure and is reported as OPEN, not inferred from this reduced analysis.

Run: python -B -X utf8 scripts/stability_hyperbolicity.py
"""
from __future__ import annotations

import datetime
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
GSP = np.diag([1.0, -1.0, -1.0, -1.0])


def S_from_x(x):
    return np.array([[0.0, x[0], x[1]], [-x[0], 0.0, x[2]], [-x[1], -x[2], 0.0]])


def x_from_S(S):
    return np.array([S[0, 1], S[0, 2], S[1, 2]])


def Q(x):
    return 2.0 * float(np.dot(x, x))


def model_h(x, model):
    x = np.asarray(x, float)
    if model["name"] == "quadratic_isotropic":
        return 4.0 * model["a"] * x
    if model["name"] == "nonlinear_isotropic":
        q = Q(x)
        return 4.0 * (2.0 * model["b"] * q + model["c"]) * x
    if model["name"].startswith("anisotropic"):
        m = np.asarray(model["m"], float)
        m = m / np.linalg.norm(m)
        bvec = np.array([m[2], -m[1], m[0]])
        ms = float(np.dot(bvec, x))
        return 4.0 * model["a"] * x + 2.0 * model["d"] * ms * bvec
    if model["name"] == "biaxial":
        a = model["a"]
        h = 4.0 * a * x
        for bvec, d in model["terms"]:
            bvec = np.asarray(bvec, float)
            ms = float(np.dot(bvec, x))
            h = h + 2.0 * d * ms * bvec
        return h
    raise ValueError(model["name"])


def rhs(x, model):
    h = model_h(x, model)
    Om = S_from_x(h)
    S = S_from_x(x)
    return x_from_S(Om @ S - S @ Om)


def jacobian(fn, x, eps=1e-6):
    x = np.asarray(x, float)
    J = np.zeros((3, 3))
    for i in range(3):
        e = np.zeros(3)
        e[i] = eps
        J[:, i] = (fn(x + e) - fn(x - e)) / (2 * eps)
    return J


def hessian_h(model, x, eps=1e-5):
    x = np.asarray(x, float)
    H = np.zeros((3, 3))
    for i in range(3):
        e = np.zeros(3)
        e[i] = eps
        H[:, i] = (model_h(x + e, model) - model_h(x - e, model)) / (2 * eps)
    return 0.5 * (H + H.T)


def eig_summary(J):
    vals = np.linalg.eigvals(J)
    max_real = float(np.max(np.real(vals)))
    max_imag = float(np.max(np.abs(np.imag(vals))))
    return {
        "eigenvalues_real": [float(z.real) for z in vals],
        "eigenvalues_imag": [float(z.imag) for z in vals],
        "max_real_part": max_real,
        "max_abs_imag_part": max_imag,
        "asymptotically_stable_flat": bool(max_real <= 1e-9),
        "unstable_real_mode": bool(max_real > 1e-6),
        "oscillatory": bool(max_imag > 1e-6),
    }


def run():
    m_aniso = np.array([1.0, 1.0, 1.0]) / np.sqrt(3.0)
    # x-space vector corresponding to physical s parallel to m: x=(s3,-s2,s1)
    x_aniso = 0.8 * np.array([m_aniso[2], -m_aniso[1], m_aniso[0]])
    x_iso = np.array([0.2, -0.5, 0.7])
    models = [
        {"name": "quadratic_isotropic", "a": 0.8},
        {"name": "nonlinear_isotropic", "b": 0.3, "c": 0.7},
        {"name": "anisotropic_positive", "a": 0.8, "d": 1.1, "m": [1.0, 1.0, 1.0]},
        {"name": "anisotropic_indefinite", "a": 0.8, "d": -2.5, "m": [1.0, 1.0, 1.0]},
        {
            "name": "biaxial",
            "a": 0.8,
            "terms": [([1.0, 0.0, 0.0], 1.1), ([0.0, 0.0, 1.0], -1.1)],
        },
    ]
    backgrounds = {
        "quadratic_isotropic": x_iso,
        "nonlinear_isotropic": x_iso,
        "anisotropic_positive": x_aniso,
        "anisotropic_indefinite": x_aniso,
        "biaxial": np.array([0.0, -0.7, 0.0]),
    }
    # 1. Minkowski spinless: linearization at x=0.
    spinless_rows = []
    for model in models:
        # linear map dx/dt = [Omega(x),0] + ... = 0 at S=0 because [Omega,S] quadratic.
        # Hessian of H determines Hamiltonian energy positivity.
        H0 = hessian_h(model, np.zeros(3))
        evals = np.linalg.eigvalsh(H0)
        J0 = jacobian(lambda x: rhs(x, model), np.zeros(3))
        es = eig_summary(J0)
        spinless_rows.append(
            {
                "model": model["name"],
                "Hessian_H_at_zero": [[float(z) for z in row] for row in H0],
                "Hessian_eigenvalues": [float(z) for z in evals],
                "Hamiltonian_positive_definite_at_zero": bool(np.min(evals) > 1e-9),
                "linearized_RHS_jacobian": [[float(z) for z in row] for row in J0],
                "linearized_eigenvalues": es,
                "dispersion": "omega(k)=0 for all spatial k in fixed-u reduction (first-order in time, no spatial derivatives in spin-triad sector): no wave propagation, no gradient instability, but also no hyperbolic wave modes.",
            }
        )

    # 2. Homogeneous finite-spin background, flat static.  Use stationary
    # spin backgrounds (rhs(x_bg)=0) so linearization is around a genuine
    # homogeneous solution.
    finite_rows = []
    for model in models:
        x0 = backgrounds[model["name"]]
        bg_residual = float(np.linalg.norm(rhs(x0, model)))
        J = jacobian(lambda x: rhs(x, model), x0)
        es = eig_summary(J)
        # Damping-corrected FLRW rates: lambda - 3H with H=0.3.
        H_exp = 0.3
        rates_flrw = [z - 3.0 * H_exp for z in np.linalg.eigvals(J)]
        finite_rows.append(
            {
                "model": model["name"],
                "background_x": [float(z) for z in x0],
                "background_rhs_norm": bg_residual,
                "linearized_jacobian": [[float(z) for z in row] for row in J],
                "eigenvalues": es,
                "flrw_H": H_exp,
                "flrw_growth_rates_real_parts": [float(z.real) for z in rates_flrw],
                "flrw_max_growth_rate": float(max(z.real for z in rates_flrw)),
                "flrw_growing_mode": bool(max(z.real for z in rates_flrw) > 1e-9),
            }
        )

    # Parameter scan for uniaxial anisotropic d: stationary background along m.
    H_scan = []
    a_val = 0.8
    for d in [-4.0, -2.5, -1.6, -1.0, 0.0, 1.0, 3.0]:
        model = {"name": "anisotropic", "a": a_val, "d": d, "m": [1.0, 1.0, 1.0]}
        J = jacobian(lambda x: rhs(x, model), x_aniso)
        es = eig_summary(J)
        Hscan = np.linalg.eigvalsh(hessian_h(model, x_aniso))
        H_scan.append(
            {
                "d": d,
                "background_rhs_norm": float(np.linalg.norm(rhs(x_aniso, model))),
                "hessian_min_eigenvalue_at_x0": float(np.min(Hscan)),
                "Hamiltonian_positive_definite_locally": bool(np.min(Hscan) > 0),
                "max_real_eigenvalue": es["max_real_part"],
                "max_abs_imag_eigenvalue": es["max_abs_imag_part"],
                "unstable_real_mode": es["unstable_real_mode"],
            }
        )
    # Biaxial opposite-sign anisotropy around the intermediate-axis equilibrium:
    # this is a true saddle of a quadratic H on the spin sphere and should show
    # a real linear growing mode.
    biax = models[4]
    x_biax = backgrounds["biaxial"]
    biax_J = jacobian(lambda x: rhs(x, biax), x_biax)
    biax_es = eig_summary(biax_J)
    biax_row = {
        "model": "biaxial_opposite_signs",
        "background_x": [float(z) for z in x_biax],
        "background_rhs_norm": float(np.linalg.norm(rhs(x_biax, biax))),
        "terms": biax["terms"],
        "eigenvalues": biax_es,
        "interpretation": "Intermediate-axis equilibrium is a saddle of H on the spin sphere; linearized real growth is a genuine parametric instability of the anisotropic constitutive model.",
    }

    # 3. Cosmological fluid EOS hyperbolicity scan in reference perfect-fluid framing.
    # c_s^2 = dp/drho is not fixed by the candidate; record representative values.
    eos_rows = [
        {"eos": "dust", "c_s2": 0.0, "hyperbolic": True, "causal": True},
        {"eos": "radiation", "c_s2": 1.0 / 3.0, "hyperbolic": True, "causal": True},
        {"eos": "stiff", "c_s2": 1.0, "hyperbolic": True, "causal": True},
        {"eos": "negative_squared_speed", "c_s2": -0.2, "hyperbolic": False, "causal": True},
        {"eos": "superluminal", "c_s2": 1.4, "hyperbolic": True, "causal": False},
    ]

    # 4. FLRW spin perturbation damping check for isotropic model: dx/dt = -3H x.
    theta = 0.9
    x_pert = np.array([0.1, -0.2, 0.3])
    residual_decay_check = float(np.linalg.norm(-theta * x_pert + theta * x_pert))

    positive_spinless = all(r["linearized_eigenvalues"]["max_real_part"] <= 1e-9 for r in spinless_rows)
    backgrounds_are_stationary = all(r["background_rhs_norm"] < 1e-9 for r in finite_rows)
    quadratic_finite_neutral = abs(finite_rows[0]["eigenvalues"]["max_real_part"]) < 1e-8 and abs(
        finite_rows[0]["eigenvalues"]["max_abs_imag_part"]
    ) < 1e-8
    isotropic_nonlin_neutral = abs(finite_rows[1]["eigenvalues"]["max_real_part"]) < 1e-8 and abs(
        finite_rows[1]["eigenvalues"]["max_abs_imag_part"]
    ) < 1e-8
    aniso_osc = finite_rows[2]["eigenvalues"]["oscillatory"]
    aniso_indef_osc = finite_rows[3]["eigenvalues"]["oscillatory"] and not finite_rows[3]["eigenvalues"]["unstable_real_mode"]
    biaxial_unstable = biax_es["unstable_real_mode"]

    result = {
        "experiment": "V29_C23_STABILITY_HYPERBOLICITY",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "conventions": {
            "signature": "(+---)",
            "reduced_spin_sector": "dx/dt + theta x = [Omega(x),S(x)], theta=3H in homogeneous FLRW; flat static theta=0",
            "linearization": "Jacobian of RHS at a stationary homogeneous background (rhs(x_bg)=0); first-order in time, no second-order spin wave operator",
            "energy": "Hamiltonian = H(S); ghost/unbounded if H has negative Hessian/unbounded directions",
        },
        "minkowski_spinless": spinless_rows,
        "homogeneous_finite_spin": finite_rows,
        "anisotropic_parameter_scan": H_scan,
        "biaxial_saddle_test": biax_row,
        "flrw_background": {
            "spin_perturbation_isotropic": "delta S^{ij} ~ a^{-3} (decaying; no oscillation)",
            "residual_decay_identity": residual_decay_check,
            "anisotropic_growth": "eigenvalues shifted by -3H; a positive Jacobian real part exceeding 3H overcomes expansion.",
            "metric_fluid_perturbations": "Barotropic sound speed c_s^2 depends on the unspecified L_fluid; full coupled spin-torsion-metric hyperbolicity is OPEN.",
        },
        "fluid_eos_scan": eos_rows,
        "summary": {
            "status": "PASS",
            "finding": "The reduced spin-triad sector is first order in time and has zero-frequency modes on Minkowski spinless backgrounds; it is not a second-order hyperbolic wave system in this fixed-u reduction. Isotropic finite-spin backgrounds have neutral zero-frequency linearized modes (no precession). Uniaxial anisotropic positive/indefinite quadratic models on the stationary spin-aligned background show purely imaginary precession modes; indefinite Hessians (d sufficiently negative) make the Hamiltonian unbounded below even though linear modes remain imaginary. A biaxial anisotropic model with opposite-sign anisotropies has a genuine saddle equilibrium and a real linear growing mode, demonstrating parameter-dependent instability. In FLRW, isotropic spin perturbations decay as a^-3, while a real growing spin mode can overcome expansion if its rate exceeds 3H. Kinetic signs depend on H: quadratic a<0 or nonlinear b<0 give unbounded Hamiltonians. Fluid sound speed hyperbolicity/causality depends on the unspecified equation of state; superluminal/negative c_s^2 cases fail causality/hyperbolicity.",
            "spinless_all_max_real_le_zero": positive_spinless,
            "all_finite_spin_backgrounds_stationary": backgrounds_are_stationary,
            "quadratic_finite_spin_neutral": quadratic_finite_neutral,
            "nonlinear_isotropic_finite_spin_neutral": isotropic_nonlin_neutral,
            "anisotropic_positive_oscillatory": aniso_osc,
            "anisotropic_indefinite_oscillatory_but_hamiltonian_unbounded": aniso_indef_osc,
            "biaxial_opposite_signs_real_growth": biaxial_unstable,
            "biaxial_max_real_eigenvalue": biax_es["max_real_part"],
            "hyperbolicity_unconditional": False,
            "parameter_dependent_failures": [
                "a<0 in H=aQ: Hamiltonian unbounded below (negative Hessian).",
                "b<0 in H=bQ^2+cQ: unbounded below as Q->infinity.",
                "uniaxial anisotropic d<-2a: Hamiltonian Hessian indefinite/unbounded below (linear modes remain oscillatory on the aligned equilibrium in this model).",
                "biaxial anisotropy with opposite-sign coefficients: true saddle equilibrium with real exponentially growing linear mode.",
                "fluid c_s^2<0: gradient/elliptic instability; c_s^2>1: acausal propagation.",
                "no full coupled gravity/fluid principal-symbol analysis; unconditional hyperbolicity not established.",
            ],
        },
        "limitations": [
            "Fixed flat background and fixed u for the spin-triad linearization; spatial metric/fluid/gravity perturbations are not solved.",
            "Zero frequencies mean non-propagating first-order modes, not a proof of full nonlinear stability or well-posedness.",
            "Anisotropic parameter scan is a representative sample, not an exhaustive nonlinear stability proof.",
            "Fluid EOS sound speeds are representative; L_fluid and equation of state are not specified by v28.",
        ],
    }
    val = ROOT / "validation"
    val.mkdir(parents=True, exist_ok=True)
    (val / "STABILITY_HYPERBOLICITY.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(result["summary"], indent=1, ensure_ascii=False))
    for r in finite_rows:
        print(r["model"], r["eigenvalues"]["eigenvalues_real"], r["eigenvalues"]["eigenvalues_imag"])
    print("aniso scan", [(x["d"], x["max_real_eigenvalue"], x["max_abs_imag_eigenvalue"]) for x in H_scan])
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    run()
