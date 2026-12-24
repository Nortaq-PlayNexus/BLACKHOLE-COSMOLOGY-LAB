"""U-05b: cosmological scaling of the Holst/Immirzi suppression factor theta.

Applies the U-05a result q(beta)=theta(beta) q_min with
theta(beta)=beta^2/(1+beta^2) to:
  1. the project's effective homogeneous spin-fluid models M1-M4;
  2. the Poplawski-type Dirac branch temperature-law closure;
  3. the flat-radiation bounce time quadrature (closed form).

All calculations are homogeneous effective/truncated models, not complete
torsionful Einstein-Cartan spacetime solutions.  Run:
  python -B -X utf8 scripts/holst_cosmology_scaling.py
"""
from __future__ import annotations

import datetime
import json
import math
from pathlib import Path

import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"

KAPPA = 8.0 * math.pi
RHO_R0 = 1.0
N0_SQ = 0.04 / (KAPPA / 32.0)
ZETA3 = float(mp.zeta(3))

MODEL_SPECS = [
    ("M1_Poplawski_Cubero_baseline_1_32", 1.0 / 32.0, "alpha=kappa(hbar c)^2/32; s_P^2=(hbar c n)^2/8"),
    ("M2_fixed_magnitude_spin_half_1_16", 1.0 / 16.0, "fixed-magnitude random spin-1/2; s_P^2=(hbar c n)^2/4"),
    ("M3_PBO_printed_average_1_8", 1.0 / 8.0, "PBO printed average; q=4 alpha_baseline n^2"),
    ("M4_quantum_Casimir_3_16", 3.0 / 16.0, "unpolarized quantum spin-1/2 Casimir; 3/4 per particle"),
]
BETA_GRID = [0.5, 1.0, 2.0, 10.0, 1e6]
BASELINE_V12_1 = {
    "M1_Poplawski_Cubero_baseline_1_32": {"a_b": 0.2, "t_b": 0.18509730966224558, "a_ddot": 1047.1975511965973, "R": -31415.92653589792, "NEC": -416.6666666666664, "SEC": -1249.9999999999998},
    "M2_fixed_magnitude_spin_half_1_16": {"a_b": 0.282842712474619, "t_b": 0.19243971829383122, "a_ddot": 370.24024484653063, "R": -7853.981633974484, "NEC": -104.16666666666671, "SEC": -312.5},
    "M3_PBO_printed_average_1_8": {"a_b": 0.4, "t_b": 0.20163090679325524, "a_ddot": 130.89969389957466, "R": -1963.49540849362, "NEC": -26.04166666666665, "SEC": -78.125},
    "M4_quantum_Casimir_3_16": {"a_b": 0.48989794855663565, "t_b": 0.20617143777777547, "a_ddot": 71.25276834232577, "R": -872.6646259971645, "NEC": -11.574074074074073, "SEC": -34.722222222222214},
}
DIRAC_V12_2 = {"T_cr": 0.7847606893, "a_cr_over_A": 2.1009223490, "v_over_A": 2.5558561876, "T_st": 0.9611316295}


def theta_of_beta(beta: float) -> float:
    return beta * beta / (beta * beta + 1.0)


def flat_radiation_time_integral(X: float) -> float:
    """F(X) = integral_1^X x^2 / sqrt(x^2-1) dx, X>1."""
    return 0.5 * (X * math.sqrt(X * X - 1.0) + math.acosh(X))


def t_bounce_flat(a_b: float, kappa: float = KAPPA) -> float:
    """Exact quadrature for flat radiation + spin correction: H^2=(kappa/3)(a^-4-q0 a^-6)."""
    X = 1.0 / a_b
    return math.sqrt(3.0 / kappa) * a_b * a_b * flat_radiation_time_integral(X)


def spin_model_at_beta(c: float, beta: float):
    q0_min = c * KAPPA * N0_SQ
    theta = theta_of_beta(beta)
    q0 = theta * q0_min
    a_b = math.sqrt(q0 / RHO_R0)
    t_b = t_bounce_flat(a_b)
    rho_b = RHO_R0 * a_b ** -4
    q_b = q0 * a_b ** -6
    p_b = rho_b / 3.0
    rho_eff = rho_b - q_b
    p_eff = p_b - q_b
    B = -KAPPA * (rho_eff + 3.0 * p_eff) / 6.0
    a_ddot = B * a_b
    NEC = rho_eff + p_eff
    SEC = rho_eff + 3.0 * p_eff
    R_scalar = -6.0 * B
    Ric2 = 12.0 * B ** 2
    Kret = 12.0 * B ** 2
    return {
        "beta": beta,
        "theta": theta,
        "q0_min": q0_min,
        "q0_effective": q0,
        "a_b": a_b,
        "t_b": t_b,
        "rho_b": rho_b,
        "q_b": q_b,
        "p_b": p_b,
        "rho_eff": rho_eff,
        "p_eff": p_eff,
        "q_minus_rho": q_b - rho_b,
        "B_a_ddot_over_a": B,
        "a_ddot": a_ddot,
        "Ricci_scalar": R_scalar,
        "Ricci_squared": Ric2,
        "Kretschmann": Kret,
        "NEC_rho_eff_plus_p_eff": NEC,
        "SEC_rho_eff_plus_3p_eff": SEC,
        "WEC_holds": bool(rho_eff >= 0.0 and NEC >= 0.0),
        "NEC_holds": bool(NEC >= 0.0),
        "SEC_holds": bool(SEC >= 0.0),
        "DEC_holds": bool(rho_eff >= abs(p_eff)),
        "bounce_condition_4q_gt_rho_plus_3p": bool(4.0 * q_b > rho_b + 3.0 * p_b),
    }


def spin_symbolic_checks():
    theta, kap, rho0, q0 = sp.symbols("theta kappa rho0 q0", positive=True)
    a_b = sp.sqrt(theta * q0 / rho0)
    rho_b = sp.simplify(rho0 * a_b ** -4)
    q_b = sp.simplify(theta * q0 * a_b ** -6)
    B = sp.simplify(kap * (4 * q_b - (rho_b + 3 * rho_b / 3)) / 6)
    a_ddot = sp.simplify(B * a_b)
    ab_ratio = sp.simplify(a_b / sp.sqrt(q0 / rho0))
    rho_ratio = sp.simplify(rho_b / (rho0 * (q0 / rho0) ** -2))
    B_ratio = sp.simplify(B / (kap * rho0 ** 3 / (3 * q0 ** 2)))
    addot_ratio = sp.simplify(a_ddot / (kap * rho0 ** sp.Rational(5, 2) / (3 * q0 ** sp.Rational(3, 2))))
    R = sp.simplify(-6 * B)
    R_ratio = sp.simplify(R / (-2 * kap * rho0 ** 3 / q0 ** 2))
    q_eq_rho = sp.simplify(q_b - rho_b)
    return {
        "a_b": "sqrt(theta*q0/rho0)",
        "rho_b": str(rho_b),
        "q_b": str(q_b),
        "q_b_equals_rho_b": bool(q_eq_rho == 0),
        "a_b_over_minimal": str(ab_ratio),
        "rho_b_over_minimal": str(rho_ratio),
        "B_over_minimal": str(B_ratio),
        "a_ddot_over_minimal": str(addot_ratio),
        "R_over_minimal": str(R_ratio),
        "all_scaling_expected": bool(
            sp.simplify(ab_ratio - sp.sqrt(theta)) == 0
            and sp.simplify(rho_ratio - theta ** -2) == 0
            and sp.simplify(B_ratio - theta ** -2) == 0
            and sp.simplify(addot_ratio - theta ** sp.Rational(-3, 2)) == 0
            and sp.simplify(R_ratio - theta ** -2) == 0
        ),
    }


def dirac_symbolic_checks():
    T, hstar, hn, alpha, kap, A = sp.symbols("T hstar hn alpha kappa A", positive=True)
    eps = hstar * T ** 4
    p = eps / 3
    n = hn * T ** 3
    rho_eff = eps - alpha * n ** 2
    p_eff = p + alpha * n ** 2
    C = sp.Rational(3, 4) * alpha * hn ** 2 / hstar
    a_of_T = A / T * sp.exp(C * T ** 2)
    dln_a = sp.diff(sp.log(a_of_T), T)
    T_cr = sp.sqrt(2 * hstar / (3 * alpha * hn ** 2))
    T_st = sp.sqrt(hstar / (alpha * hn ** 2))
    a_cr = sp.simplify(a_of_T.subs(T, T_cr))
    cont = sp.simplify(sp.diff(rho_eff, T) + 3 * (rho_eff + p_eff) * dln_a)
    v_sq = sp.simplify((kap / 3) * (hstar * T_cr ** 4 - alpha * hn ** 2 * T_cr ** 6) * a_cr ** 2)
    v_sq_general = sp.simplify(2 * kap * sp.E / (27 * alpha) * (hstar / hn) ** 2 * A ** 2)
    v_sq_dirac = sp.simplify(v_sq.subs(alpha, sp.Rational(9, 16) * kap))
    v_sq_eq24 = sp.simplify(sp.Rational(32, 243) * sp.E * (hstar / hn) ** 2 * A ** 2)
    rho_cr = sp.simplify(rho_eff.subs(T, T_cr))
    p_cr = sp.simplify(p_eff.subs(T, T_cr))
    NEC = sp.simplify((rho_eff + p_eff).subs(T, T_cr))
    SEC = sp.simplify((rho_eff + 3 * p_eff).subs(T, T_cr))
    theta = sp.symbols("theta", positive=True)
    return {
        "a_of_T": str(a_of_T),
        "continuity_coefficient": str(cont),
        "continuity_holds_identically": bool(cont == 0),
        "T_cr": str(T_cr),
        "T_st": str(T_st),
        "T_cr_over_T_st": str(sp.simplify(T_cr / T_st)),
        "a_cr": str(a_cr),
        "T_cr_times_a_cr_over_A": str(sp.simplify(T_cr * a_cr / A)),
        "v_sq_general_alpha": str(v_sq),
        "v_sq_general_equals_closed_form": bool(sp.simplify(v_sq - v_sq_general) == 0),
        "v_sq_dirac_equals_eq24": bool(sp.simplify(v_sq_dirac - v_sq_eq24) == 0),
        "rho_eff_at_cr": str(rho_cr),
        "p_eff_at_cr": str(p_cr),
        "p_eff_over_rho_eff_at_cr": str(sp.simplify(p_cr / rho_cr)),
        "NEC_at_cr": str(NEC),
        "SEC_at_cr": str(SEC),
        "T_cr_scaling_with_theta": str(sp.simplify(T_cr.subs(alpha, theta * sp.Symbol("alpha0", positive=True)) / T_cr.subs(alpha, sp.Symbol("alpha0", positive=True)))),
        "a_cr_scaling_with_theta": str(sp.simplify(a_cr.subs(alpha, theta * sp.Symbol("alpha0", positive=True)) / a_cr.subs(alpha, sp.Symbol("alpha0", positive=True)))),
    }


def dirac_numeric_at_theta(theta: float):
    kap = 1.0
    alpha0 = 9.0 * kap / 16.0
    g_b, g_f = 28.0, 90.0
    g_star = g_b + 7.0 / 8.0 * g_f
    g_n = 0.75 * g_f
    hstar = math.pi ** 2 / 30.0 * g_star
    hn = ZETA3 / math.pi ** 2 * g_n
    alpha = theta * alpha0
    T_cr = math.sqrt(2.0 * hstar / (3.0 * alpha * hn * hn))
    T_st = math.sqrt(hstar / (alpha * hn * hn))
    a_cr = math.sqrt(3.0 * math.e * alpha * hn * hn / (2.0 * hstar))
    v = math.sqrt((kap / 3.0) * (hstar * T_cr ** 4 - alpha * hn * hn * T_cr ** 6)) * a_cr
    rho_eff = hstar * T_cr ** 4 - alpha * hn * hn * T_cr ** 6
    p_eff = hstar * T_cr ** 4 / 3.0 + alpha * hn * hn * T_cr ** 6
    NEC = rho_eff + p_eff
    SEC = rho_eff + 3.0 * p_eff
    return {
        "theta": theta,
        "alpha_D": alpha,
        "T_cr": T_cr,
        "T_st": T_st,
        "a_cr_over_A": a_cr,
        "v_over_A": v,
        "T_cr_a_cr_over_A": T_cr * a_cr,
        "rho_eff_at_cr": rho_eff,
        "p_eff_at_cr": p_eff,
        "p_over_rho_at_cr": p_eff / rho_eff,
        "NEC_at_cr": NEC,
        "SEC_at_cr": SEC,
        "WEC_holds": bool(rho_eff >= 0.0 and NEC >= 0.0),
        "NEC_holds": bool(NEC >= 0.0),
        "SEC_holds": bool(SEC >= 0.0),
        "DEC_holds": bool(rho_eff >= abs(p_eff)),
        "cusp_remains": True,
    }


def run():
    sym_spin = spin_symbolic_checks()
    sym_dirac = dirac_symbolic_checks()

    models = []
    for name, c, desc in MODEL_SPECS:
        rows = []
        for beta in BETA_GRID:
            rows.append(spin_model_at_beta(c, beta))
        theta_one = spin_model_at_beta(c, 1e12)  # minimal EC theta = 1
        base = BASELINE_V12_1[name]
        baseline_check = {
            "a_b_rel_error": abs(theta_one["a_b"] - base["a_b"]) / base["a_b"],
            "t_b_rel_error": abs(theta_one["t_b"] - base["t_b"]) / base["t_b"],
            "a_ddot_rel_error": abs(theta_one["a_ddot"] - base["a_ddot"]) / base["a_ddot"],
            "R_rel_error": abs(theta_one["Ricci_scalar"] - base["R"]) / abs(base["R"]),
            "NEC_rel_error": abs(theta_one["NEC_rho_eff_plus_p_eff"] - base["NEC"]) / abs(base["NEC"]),
            "SEC_rel_error": abs(theta_one["SEC_rho_eff_plus_3p_eff"] - base["SEC"]) / abs(base["SEC"]),
            "within_1e-10": bool(
                abs(theta_one["a_b"] - base["a_b"]) / base["a_b"] < 1e-10
                and abs(theta_one["t_b"] - base["t_b"]) / base["t_b"] < 1e-10
                and abs(theta_one["a_ddot"] - base["a_ddot"]) / base["a_ddot"] < 1e-10
                and abs(theta_one["Ricci_scalar"] - base["R"]) / abs(base["R"]) < 1e-10
                and abs(theta_one["NEC_rho_eff_plus_p_eff"] - base["NEC"]) / abs(base["NEC"]) < 1e-10
            ),
        }
        # Compact per-beta table for the report: a_b, t_b, rho_b, a_ddot, R, NEC.
        compact = [
            {
                "beta": r["beta"],
                "theta": r["theta"],
                "a_b": r["a_b"],
                "t_b": r["t_b"],
                "rho_b": r["rho_b"],
                "a_ddot": r["a_ddot"],
                "Ricci_scalar": r["Ricci_scalar"],
                "NEC": r["NEC_rho_eff_plus_p_eff"],
                "SEC": r["SEC_rho_eff_plus_3p_eff"],
            }
            for r in rows
        ]
        models.append(
            {
                "model": name,
                "coefficient_c": c,
                "description": desc,
                "q0_minimal": c * KAPPA * N0_SQ,
                "baseline_theta_one": theta_one,
                "baseline_v12_1_comparison": baseline_check,
                "rows": rows,
                "compact": compact,
            }
        )

    # theta -> 0 limit: bounce scale -> 0, density/curvature diverge, t_b -> big-bang time.
    big_bang_time = 0.5 * math.sqrt(3.0 / KAPPA)
    spin_limit = {
        "a_b_limit": 0.0,
        "rho_b_limit": "infinity",
        "a_ddot_limit": "infinity",
        "t_b_limit": big_bang_time,
        "t_b_limit_formula": "0.5*sqrt(3/kappa) (flat radiation big-bang time from a=0 to a=1)",
        "interpretation": "theta -> 0 removes the torsion-mediated bounce; a_b -> 0 and the singular big-bang limit is recovered.",
    }

    dirac_rows = []
    for beta in BETA_GRID:
        theta = theta_of_beta(beta)
        dirac_rows.append({"beta": beta, **dirac_numeric_at_theta(theta)})
    dirac_limit_zero = {
        "T_cr_limit": "infinity",
        "a_cr_over_A_limit": 0.0,
        "v_over_A_limit": "infinity",
        "p_over_rho": 3.0,
        "interpretation": "alpha_D = theta*alpha0 -> 0 removes torsion; critical temperature diverges, a_cr -> 0 and the cusp bounce tends to the singular hot-big-bang limit.",
    }
    dirac_baseline = dirac_numeric_at_theta(1.0)
    dirac_baseline_check = {
        "T_cr_rel_error": abs(dirac_baseline["T_cr"] - DIRAC_V12_2["T_cr"]) / dirac_baseline["T_cr"],
        "a_cr_rel_error": abs(dirac_baseline["a_cr_over_A"] - DIRAC_V12_2["a_cr_over_A"]) / dirac_baseline["a_cr_over_A"],
        "v_rel_error": abs(dirac_baseline["v_over_A"] - DIRAC_V12_2["v_over_A"]) / dirac_baseline["v_over_A"],
        "within_1e-9": bool(
            abs(dirac_baseline["T_cr"] - DIRAC_V12_2["T_cr"]) / dirac_baseline["T_cr"] < 1e-9
            and abs(dirac_baseline["a_cr_over_A"] - DIRAC_V12_2["a_cr_over_A"]) / dirac_baseline["a_cr_over_A"] < 1e-9
            and abs(dirac_baseline["v_over_A"] - DIRAC_V12_2["v_over_A"]) / dirac_baseline["v_over_A"] < 1e-9
        ),
    }

    # Cross-scaling checks
    scaling_checks = {"spin": sym_spin["all_scaling_expected"]}
    # Verify all model rows satisfy the expected theta scaling ratios.
    all_spin_scaling = True
    for m in models:
        for r in m["rows"]:
            th = r["theta"]
            b = m["baseline_theta_one"]
            all_spin_scaling = all_spin_scaling and abs(r["a_b"] / (b["a_b"] * math.sqrt(th)) - 1.0) < 1e-12
            all_spin_scaling = all_spin_scaling and abs(r["rho_b"] / (b["rho_b"] / th ** 2) - 1.0) < 1e-10
            all_spin_scaling = all_spin_scaling and abs(r["a_ddot"] / (b["a_ddot"] / th ** 1.5) - 1.0) < 1e-10
            all_spin_scaling = all_spin_scaling and abs(r["Ricci_scalar"] / (b["Ricci_scalar"] / th ** 2) - 1.0) < 1e-10
    scaling_checks["all_spin_model_rows_satisfy_theta_scaling"] = bool(all_spin_scaling)
    all_dirac_scaling = True
    for r in dirac_rows:
        th = r["theta"]
        all_dirac_scaling = all_dirac_scaling and abs(r["T_cr"] / (dirac_baseline["T_cr"] / math.sqrt(th)) - 1.0) < 1e-12
        all_dirac_scaling = all_dirac_scaling and abs(r["a_cr_over_A"] / (dirac_baseline["a_cr_over_A"] * math.sqrt(th)) - 1.0) < 1e-12
        all_dirac_scaling = all_dirac_scaling and abs(r["v_over_A"] / (dirac_baseline["v_over_A"] / math.sqrt(th)) - 1.0) < 1e-10
        all_dirac_scaling = all_dirac_scaling and abs(r["rho_eff_at_cr"] / (dirac_baseline["rho_eff_at_cr"] / th ** 2) - 1.0) < 1e-10
        all_dirac_scaling = all_dirac_scaling and abs(r["p_over_rho_at_cr"] - 3.0) < 1e-12
    scaling_checks["all_dirac_rows_satisfy_theta_scaling"] = bool(all_dirac_scaling)
    scaling_checks["all_baselines_match_prior_v12_1_v12_2"] = bool(
        all(m["baseline_v12_1_comparison"]["within_1e-10"] for m in models) and dirac_baseline_check["within_1e-9"]
    )
    scaling_checks["all_spin_bounce_conditions_hold"] = bool(
        all(
            r["bounce_condition_4q_gt_rho_plus_3p"]
            and abs(r["q_minus_rho"]) <= 1e-9 * max(1.0, abs(r["rho_b"]))
            for m in models
            for r in m["rows"]
        )
    )
    scaling_checks["all_spin_energy_condition_pattern_unchanged"] = bool(
        all((not r["WEC_holds"]) and (not r["NEC_holds"]) and (not r["SEC_holds"]) and (not r["DEC_holds"]) for m in models for r in m["rows"])
    )
    scaling_checks["all_dirac_energy_condition_pattern_unchanged"] = bool(
        all(r["WEC_holds"] and r["NEC_holds"] and r["SEC_holds"] and (not r["DEC_holds"]) for r in dirac_rows)
    )

    result = {
        "experiment": "U05B_HOLST_COSMOLOGY_SCALING",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "input_from_u05a": {
            "theta": "beta^2/(1+beta^2)",
            "q_spin_beta": "theta * q_min",
            "alpha_spin_beta": "theta * alpha0",
            "q_D_beta": "theta * q_D(infinity) under project source normalization",
        },
        "parameters": {
            "kappa": KAPPA,
            "rho_r0": RHO_R0,
            "n0_squared": N0_SQ,
            "beta_grid": BETA_GRID,
            "dirac_units": "Planck units G=c=hbar=k_B=1; kappa=1; A=a_r*T_r=1; g_b=28, g_f=90",
            "zeta3": ZETA3,
        },
        "symbolic_spin_fluid": sym_spin,
        "symbolic_dirac": sym_dirac,
        "spin_fluid_models": models,
        "spin_fluid_theta_zero_limit": spin_limit,
        "dirac_branch_baseline": dirac_baseline,
        "dirac_branch_baseline_check": dirac_baseline_check,
        "dirac_branch_rows": dirac_rows,
        "dirac_theta_zero_limit": dirac_limit_zero,
        "scaling_checks": scaling_checks,
        "summary": {
            "status": "PASS" if all(scaling_checks.values()) and sym_dirac["continuity_holds_identically"] and sym_dirac["v_sq_general_equals_closed_form"] and sym_dirac["v_sq_dirac_equals_eq24"] and sym_spin["q_b_equals_rho_b"] and sym_spin["all_scaling_expected"] else "FAIL",
            "scope": "Effective homogeneous spin-fluid FLRW models M1-M4 and Poplawski-type Dirac temperature-law closure; not full torsionful PDE or regular bounce claim.",
        },
        "limitations": [
            "Holst suppression theta is applied to the project's effective homogeneous fluid model; this is not a full torsionful Einstein-Cartan cosmological solution.",
            "The Dirac branch remains a cusp with distributional curvature; finite beta changes its scales but does not make it smooth.",
            "The spin-fluid bounce still violates NEC/SEC/WEC/DEC for every theta>0; finite beta changes magnitudes, not the violation pattern.",
            "No determination of beta or the spin micro-average is made; alpha0 and beta are treated as independent parameters.",
            "No inhomogeneous perturbations, stability, horizon or black-hole interior claim is made.",
        ],
    }
    return result


def main():
    result = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "HOLST_COSMOLOGY_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result["scaling_checks"], indent=1))
    print(json.dumps(result["summary"], indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
