"""U-08a: linear scalar perturbations of the effective spin-fluid bounce.

Model: flat radiation + effective spin correction with q=alpha n^2, n~a^-3,
rho~a^-4, Holst-suppressed q(beta)=theta q_min and bounce scale
a_b(beta)=sqrt(theta) a_b(infinity).  Define x=a/a_b >= 1 and u=q/rho=1/x^2.
The effective perfect-fluid perturbation closure (adiabatic, barotropic,
no anisotropic stress) gives

  c_s^2(x) = (w(1+w)-2u)/((1+w)-2u),  w=1/3
           = (4/9 - 2/x^2)/(4/3 - 2/x^2),

which equals the Phase 11/14C reduced acoustic speed.

In conformal Newtonian gauge (no anisotropic stress, Phi=Psi), the scalar
potential satisfies

  Phi'' + 3 Hcal (1+c_s^2) Phi'
        + [2 Hcal' + (1+3 c_s^2) Hcal^2 + c_s^2 k^2] Phi = 0.

Results: near the bounce c_s^2=7/3>1 (superluminal); c_s^2 has a pole at
x=sqrt(3/2) (u=2/3), is negative on sqrt(3/2)<x<sqrt(9/2) (gradient
instability), and returns to 0<c_s^2<1/3 only for x>sqrt(9/2).  A WKB
estimate across the negative band gives amplification exponent 2.3824*k*a_b.

Run: python -B -X utf8 scripts/scalar_perturbations_u08a.py
"""
from __future__ import annotations

import datetime
import json
import math
from pathlib import Path

import sympy as sp
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "validation"


def symbolic_closure_and_cs2():
    w = sp.Rational(1, 3)
    rho, n, alpha, x = sp.symbols("rho n alpha x", positive=True)
    delta_rho = sp.symbols("delta_rho", positive=True)
    q = alpha * n ** 2
    # radiation background rho ~ n^(4/3) -> delta n/n = (3/4) delta rho/rho
    delta_n_over_n = sp.Rational(3, 4) * delta_rho / rho
    delta_q = 2 * q * delta_n_over_n
    delta_rho_eff = delta_rho - delta_q
    delta_p = delta_rho / 3
    delta_p_eff = delta_p - delta_q
    cs2_closure = sp.simplify(delta_p_eff / delta_rho_eff)
    q_over_rho = sp.symbols("x_q", positive=True)
    cs2_phase11 = sp.simplify((w * (1 + w) - 2 * q_over_rho) / ((1 + w) - 2 * q_over_rho))
    # substitute q/rho = u; closure expression already contains q/rho
    u = sp.symbols("u", positive=True)
    closure_u = sp.simplify(cs2_closure.subs(q, u * rho))
    phase_u = sp.simplify(cs2_phase11.subs(q_over_rho, u))
    # x = a/a_b, u=1/x^2
    cs2_x = sp.simplify(phase_u.subs(u, 1 / x ** 2))
    zeros_num = sp.solve(sp.Eq(sp.numer(sp.together(cs2_x)), 0), x)
    poles_den = sp.solve(sp.Eq(sp.denom(sp.together(cs2_x)), 0), x)
    return {
        "closure_derivation": {
            "delta_q_over_q": "2 delta n/n",
            "radiation_relation": "delta n/n = (3/4) delta rho/rho",
            "delta_rho_eff_over_delta_rho": str(sp.simplify(delta_rho_eff / delta_rho)),
            "delta_p_eff_over_delta_rho": str(sp.simplify(delta_p_eff / delta_rho)),
            "cs2_from_closure": str(cs2_closure),
        },
        "cs2_u_formula": str(phase_u),
        "cs2_x_formula": str(cs2_x),
        "matches_phase11_acoustic_speed": bool(sp.simplify(closure_u - phase_u) == 0),
        "positive_real_x_zeros_of_numerator": [str(z) for z in zeros_num if z.is_real and z > 0],
        "positive_real_x_poles_of_denominator": [str(p) for p in poles_den if p.is_real and p > 0],
        "cs2_at_bounce_x_eq_1": str(sp.simplify(cs2_x.subs(x, 1))),
        "cs2_as_x_to_infinity": str(sp.limit(cs2_x, x, sp.oo)),
    }


def symbolic_potential_equation_validation():
    eta, k = sp.symbols("eta k", positive=True)
    phi = sp.Function("Phi")(eta)
    # Radiation test: a ~ eta, Hcal=1/eta, Hcal'=-1/eta^2, cs2=1/3
    def eq(cs2, Hcal, Hcal_prime):
        return (
            sp.diff(phi, eta, 2)
            + 3 * Hcal * (1 + cs2) * sp.diff(phi, eta)
            + (2 * Hcal_prime + (1 + 3 * cs2) * Hcal ** 2 + cs2 * k ** 2) * phi
        )
    rad_eq = sp.simplify(eq(sp.Rational(1, 3), 1 / eta, -1 / eta ** 2))
    x = k * eta / sp.sqrt(3)
    phi_rad = (sp.sin(x) - x * sp.cos(x)) / x ** 3
    rad_res = sp.simplify(rad_eq.subs(phi, phi_rad).doit())
    # Matter test: a ~ eta^2, Hcal=2/eta, Hcal'=-2/eta^2, cs2=0
    mat_eq = sp.simplify(eq(0, 2 / eta, -2 / eta ** 2))
    phi_mat = sp.symbols("C1") + sp.symbols("C2") / eta ** 5
    mat_res = sp.simplify(mat_eq.subs(phi, phi_mat).doit())
    # Verify the matter equation itself is Phi'' + 6/eta Phi'=0
    matter_expected = sp.simplify(sp.diff(phi, eta, 2) + 6 / eta * sp.diff(phi, eta))
    return {
        "potential_equation": "Phi'' + 3 Hcal(1+c_s^2) Phi' + [2 Hcal' + (1+3c_s^2)Hcal^2 + c_s^2 k^2] Phi = 0",
        "radiation_equation": str(rad_eq),
        "radiation_test_solution": "Phi ~ (sin x - x cos x)/x^3, x=k eta/sqrt(3)",
        "radiation_residual": str(rad_res),
        "radiation_solution_passes": bool(rad_res == 0),
        "matter_equation": str(mat_eq),
        "matter_expected_equation": str(matter_expected),
        "matter_equation_matches": bool(sp.simplify(mat_eq - matter_expected) == 0),
        "matter_solution": "Phi = C1 + C2/eta^5",
        "matter_residual": str(mat_res),
        "matter_solution_passes": bool(mat_res == 0),
    }


def cs2_of_x(x: float) -> float:
    return (4.0 / 9.0 - 2.0 / (x * x)) / (4.0 / 3.0 - 2.0 / (x * x))


def wkb_amplification():
    x1 = math.sqrt(1.5)  # u=2/3 pole
    x2 = math.sqrt(4.5)  # u=2/9 zero
    def integrand(x):
        val = -cs2_of_x(x)
        if val <= 0:
            return 0.0
        return math.sqrt(val) * x / math.sqrt(x * x - 1.0)
    # substitution x=x1+(x2-x1)t^2 removes the integrable endpoint singularity
    def f(t):
        x = x1 + (x2 - x1) * t * t
        return integrand(x) * 2.0 * (x2 - x1) * t
    val, err = quad(f, 0.0, 1.0, epsabs=1e-11, epsrel=1e-11, limit=300)
    coeff = math.sqrt(3.0) * val
    rows = []
    for K in [1.0, 10.0, 100.0, 1000.0]:
        G = coeff * K
        rows.append(
            {
                "K_equals_k_a_b": K,
                "wkb_exponent_G": G,
                "amplification_exp_G": math.exp(G) if G < 700 else ">1e304",
            }
        )
    return {
        "instability_band_x": [x1, x2],
        "instability_band_u": [1.0 / (x2 * x2), 1.0 / (x1 * x1)],
        "integral_formula": "G(K) = sqrt(3)*K * integral_{x1}^{x2} x sqrt(-c_s^2(x))/sqrt(x^2-1) dx, K=k*a_b",
        "dimensionless_integral": val,
        "quadrature_error": err,
        "coefficient_G_over_K": coeff,
        "rows_by_K": rows,
        "note": "WKB estimate across the negative-c_s^2 band; the exact mode equation is singular at the endpoint c_s^2 pole x=sqrt(3/2), so this is an instability diagnostic rather than a rigorous transfer matrix.",
    }


def sample_table():
    rows = []
    for x in [1.0, 1.1, math.sqrt(1.5) * 1.001, 1.5, 2.0, math.sqrt(4.5) * 0.999, 2.5, 3.0, 5.0]:
        rows.append(
            {
                "x_a_over_a_b": x,
                "u_q_over_rho": 1.0 / (x * x),
                "cs2": cs2_of_x(x),
                "regime": (
                    "superluminal >1" if 1.0 <= x < math.sqrt(1.5)
                    else "pole/undefined" if abs(x - math.sqrt(1.5)) < 1e-9
                    else "gradient instability cs2<0" if math.sqrt(1.5) < x < math.sqrt(4.5)
                    else "cs2=0 boundary" if abs(x - math.sqrt(4.5)) < 2e-3
                    else "subluminal 0<cs2<=1/3"
                ),
            }
        )
    return rows


def run():
    closure = symbolic_closure_and_cs2()
    eq = symbolic_potential_equation_validation()
    wkb = wkb_amplification()
    table = sample_table()
    checks = {
        "closure_matches_phase11": closure["matches_phase11_acoustic_speed"],
        "bounce_cs2_equals_7_over_3": closure["cs2_at_bounce_x_eq_1"] == "7/3",
        "pole_is_sqrt_3_over_2": any("sqrt(6)/2" in z or "sqrt(3/2)" in z or "sqrt(6)/2" in z for z in closure["positive_real_x_poles_of_denominator"]),
        "zero_is_3_over_sqrt_2": any("3*sqrt(2)/2" in z or "3/sqrt(2)" in z or "3*sqrt(2)/2" in z for z in closure["positive_real_x_zeros_of_numerator"]),
        "radiation_potential_solution": eq["radiation_solution_passes"],
        "matter_potential_solution": eq["matter_solution_passes"],
        "wkb_coefficient_positive": wkb["coefficient_G_over_K"] > 2.0,
    }
    result = {
        "experiment": "U08A_SCALAR_PERTURBATIONS",
        "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "model_and_assumptions": [
            "Effective homogeneous spin-fluid FLRW background after torsion elimination (flat radiation + q=alpha n^2, n~a^-3, rho~a^-4).",
            "Holst/Immirzi parameter enters only through q(beta)=theta q_min and a_b(beta)=sqrt(theta) a_b(infinity).",
            "Adiabatic barotropic perturbation closure: delta q/q = 2 delta n/n = (3/2) delta rho/rho, giving c_s^2=(4/9-2u)/(4/3-2u), u=q/rho=1/x^2.",
            "Conformal Newtonian gauge, perfect fluid, no anisotropic stress (Phi=Psi), single scalar potential equation; no entropy, vorticity, vector/tensor or spin-perturbation modes.",
            "Dimensionless variable x=a/a_b; physical wavenumber enters as K=k a_b.",
        ],
        "closure_and_cs2": closure,
        "potential_equation_validation": eq,
        "sample_regimes": table,
        "wkb_growth": wkb,
        "checks": checks,
        "summary": {
            "status": "PASS" if all(checks.values()) else "FAIL",
            "main_result": "The effective spin-fluid bounce fails linear scalar-perturbation health: c_s^2=7/3>1 at the bounce (superluminal), has a pole at x=sqrt(3/2) (u=2/3), is negative (gradient instability) for sqrt(3/2)<x<sqrt(9/2), and only becomes a healthy 0<c_s^2<=1/3 for x>sqrt(9/2). A WKB estimate across the unstable band gives an amplification exponent G≈2.3824 k a_b.",
            "holst_effect": "Holst theta rescales a_b (and thus K=k a_b) but does not remove the dimensionless pathologies; for any finite theta>0 high-k modes remain in the unstable band.",
        },
        "limitations": [
            "This is a linear scalar perturbation analysis of the effective homogeneous spin-fluid fluid model, not a full inhomogeneous Einstein-Cartan solution.",
            "The barotropic adiabatic closure and absence of anisotropic stress are model assumptions; spin perturbations, entropy perturbations, anisotropic covariance and torsion perturbations are not included.",
            "The scalar potential equation has a singular coefficient at c_s^2 pole x=sqrt(3/2); the WKB growth estimate is indicative and not a rigorous mode-matching result.",
            "No vector/tensor perturbations, no horizon/junction conditions, no black-hole interior or baby-universe claim.",
            "U-08 remains PARTIAL/NOT_RESOLVED overall; U-08a establishes an instability/no-go diagnostic for linear scalar perturbations of the effective bounce model.",
        ],
    }
    return result


def main():
    result = run()
    VAL.mkdir(parents=True, exist_ok=True)
    out = VAL / "SCALAR_PERTURBATION_RESULTS.json"
    out.write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"checks": result["checks"], "summary": result["summary"]}, indent=1))
    print("written", out.relative_to(ROOT).as_posix())
    raise SystemExit(0 if result["summary"]["status"] == "PASS" else 1)


if __name__ == "__main__":
    main()
