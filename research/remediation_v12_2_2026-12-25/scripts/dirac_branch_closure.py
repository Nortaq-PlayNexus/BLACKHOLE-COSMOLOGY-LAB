"""v12.2 closure of the Dirac-spinor branch (Popławski 2012 Eqs. 11-26).

Verifies the temperature-law closure of continuity, consistency of the
Friedmann relation with the parametric solution, the critical temperature and
minimum scale factor, the velocity jump at the cusp-like bounce (Eq. 24),
energy conditions, and a numerical Standard-Model-like example.
Writes validation/dirac_branch_results.json.
"""
from __future__ import annotations
import datetime
import json
import math
import os
import sympy as sp

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(WORK, 'validation', 'dirac_branch_results.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
R = {'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'artifact': 'v12_2_dirac_branch_closure'}

T, hstar, hn, alpha, kappa, A = sp.symbols('T h_star h_n alpha kappa A', positive=True)
eps = hstar * T ** 4
p = eps / 3
n = hn * T ** 3
rho_eff = sp.simplify(eps - alpha * n ** 2)
p_eff = sp.simplify(p + alpha * n ** 2)

C = sp.Rational(3, 4) * alpha * hn ** 2 / hstar
a_of_T = A / T * sp.exp(C * T ** 2)
dln_a = sp.simplify(sp.diff(sp.log(a_of_T), T))
T_cr = sp.sqrt(2 * hstar / (3 * alpha * hn ** 2))
T_st = sp.sqrt(hstar / (alpha * hn ** 2))
T_cr_over_T_st = sp.simplify(T_cr / T_st)
a_cr = sp.simplify(a_of_T.subs(T, T_cr))

# Continuity: d(rho_eff)/dt + 3 H (rho_eff + p_eff) = [d rho_eff/dT + 3 (rho_eff + p_eff) dln a/dT] dT/dt
cont_coeff = sp.simplify(sp.diff(rho_eff, T) + 3 * (rho_eff + p_eff) * dln_a)

# Verify the parametric solution with Eq (19) satisfies Friedmann.
beta, beta_cr = sp.symbols('beta beta_cr', positive=True)
beta_dot_sq = (kappa * hstar / 3) * (beta ** 2 - sp.Rational(2, 3) * beta_cr ** 2) / (beta ** 2 - beta_cr ** 2) ** 2
H_sq = sp.simplify(((beta ** 2 - beta_cr ** 2) / beta ** 3) ** 2 * beta_dot_sq)
expected_H_sq = sp.simplify((kappa / 3) * (hstar / beta ** 4 - alpha * hn ** 2 / beta ** 6))
eq19_friedmann = sp.simplify((H_sq - expected_H_sq).subs(beta_cr ** 2, 3 * alpha * hn ** 2 / (2 * hstar))) == 0

# Velocity at the bounce from Friedmann; compare with Eq (24) for alpha = 9 kappa/16.
v_sq_friedmann = sp.simplify((kappa / 3) * (hstar * T_cr ** 4 - alpha * hn ** 2 * T_cr ** 6) * a_cr ** 2)
v_sq_friedmann_dirac = sp.simplify(v_sq_friedmann.subs(alpha, sp.Rational(9, 16) * kappa))
v_sq_eq24 = sp.simplify(sp.Rational(32, 243) * sp.E * (hstar / hn) ** 2 * A ** 2)
eq24_check = sp.simplify(v_sq_friedmann_dirac - v_sq_eq24) == 0

# Energy conditions (symbolic)
NEC = sp.simplify(rho_eff + p_eff)
SEC = sp.simplify(rho_eff + 3 * p_eff)
at_cr = {T: T_cr}
R['symbolic'] = {
    'epsilon': str(eps), 'p': str(p), 'n': str(n),
    'rho_eff': str(rho_eff), 'p_eff': str(p_eff),
    'a_of_T': str(a_of_T),
    'T_cr': str(T_cr), 'T_st': str(T_st), 'T_cr_over_T_st': str(T_cr_over_T_st),
    'a_cr': str(a_cr),
    'continuity_coefficient': str(cont_coeff),
    'continuity_holds_identically': bool(cont_coeff == 0),
    'eq19_H2_matches_friedmann': bool(eq19_friedmann),
    'velocity_sq_friedmann_dirac': str(v_sq_friedmann_dirac),
    'velocity_sq_eq24': str(v_sq_eq24),
    'eq24_velocity_check': bool(eq24_check),
    'NEC': str(NEC), 'SEC': str(SEC),
    'NEC_at_cr': str(sp.simplify(NEC.subs(at_cr))),
    'SEC_at_cr': str(sp.simplify(SEC.subs(at_cr))),
    'rho_eff_at_cr': str(sp.simplify(rho_eff.subs(at_cr))),
    'p_eff_at_cr': str(sp.simplify(p_eff.subs(at_cr))),
    'rho_eff_over_p_eff_at_cr': str(sp.simplify((rho_eff / p_eff).subs(at_cr))),
}

# Cusp expansion: t(eta) and a(eta) around eta_cr (Eqs. 20-22)
eta, eta_cr, t0 = sp.symbols('eta eta_cr t0', real=True)
eta_cr_expr = sp.log((sp.sqrt(3) + 1) / sp.sqrt(2))  # exact acosh(sqrt(3/2))
beta_eta = sp.sqrt(sp.Rational(2, 3)) * beta_cr * sp.cosh(eta)
t_eta = t0 * (sp.sinh(2 * eta) / 6 - 2 * eta / 3 - sp.sqrt(3) / 6 + 2 * eta_cr_expr / 3)
a_eta = a_cr * (beta_eta / (sp.sqrt(sp.E) * beta_cr)) * sp.exp(beta_cr ** 2 / (2 * beta_eta ** 2))
h = sp.symbols('h', positive=True)
t_series = sp.expand(sp.series(t_eta.subs(eta, eta_cr_expr + h), h, 0, 4).removeO())
a_series = sp.expand(sp.series(a_eta.subs(eta, eta_cr_expr + h), h, 0, 4).removeO())
t_coeff2 = sp.simplify(sp.expand(t_series).coeff(h, 2).rewrite(sp.exp))
t_coeff1 = sp.simplify(sp.expand(t_series).coeff(h, 1).rewrite(sp.exp))
a_coeff2 = sp.simplify(sp.expand(a_series).coeff(h, 2).rewrite(sp.exp))
a_coeff1 = sp.simplify(sp.expand(a_series).coeff(h, 1).rewrite(sp.exp))
R['cusp'] = {
    't_minus_tb_leading': str(sp.simplify(t_coeff2 * h ** 2)),
    'a_minus_acr_leading': str(sp.simplify(a_coeff2 * h ** 2)),
    't_linear_coefficient_at_eta_cr': str(t_coeff1),
    'a_linear_coefficient_at_eta_cr': str(a_coeff1),
    'slope_ratio_leading': str(sp.simplify(a_coeff2 / t_coeff2)),
}

# Numerical example: Standard Model high-T degrees of freedom, kappa=1 (Planck units), A=1.
kappa_n = 1.0
alpha_n = 9.0 * kappa_n / 16.0
g_b, g_f = 28.0, 90.0
g_star = g_b + 7.0 / 8.0 * g_f
g_n = 3.0 / 4.0 * g_f
hstar_n = math.pi ** 2 / 30.0 * g_star
hn_n = (1.2020569031595942 / math.pi ** 2) * g_n
T_cr_n = math.sqrt(2 * hstar_n / (3 * alpha_n * hn_n ** 2))
T_st_n = math.sqrt(hstar_n / (alpha_n * hn_n ** 2))
a_cr_n = math.sqrt(3 * math.e * alpha_n * hn_n ** 2 / (2 * hstar_n))
v_n = math.sqrt((kappa_n / 3) * (hstar_n * T_cr_n ** 4 - alpha_n * hn_n ** 2 * T_cr_n ** 6)) * a_cr_n
v_eq24 = math.sqrt(32 * math.e / 243) * (hstar_n / hn_n)
rho_cr = hstar_n * T_cr_n ** 4 - alpha_n * hn_n ** 2 * T_cr_n ** 6
p_cr = hstar_n * T_cr_n ** 4 / 3 + alpha_n * hn_n ** 2 * T_cr_n ** 6
# Cusp slope from the parametric series numerically:
# a - a_cr ~ a_coeff2 h^2, t - tb ~ t_coeff2 h^2, so (a-a_cr)/|t-tb| -> |a_coeff2/t_coeff2|;
# note h = eta - eta_cr, and t_coeff2, a_coeff2 include t0, a_cr; slope = sqrt((a_coeff2/t_coeff2)?) dimensional: both ~h^2, ratio = v (not v^2).
beta_cr_n = 1.0 / T_cr_n
t0_n = beta_cr_n ** 2 * math.sqrt(3.0 / (kappa_n * hstar_n))
ratio_n = float(sp.N((a_coeff2 / t_coeff2).subs({alpha: alpha_n, kappa: kappa_n, hstar: hstar_n, hn: hn_n,
                                                  A: 1, beta_cr: beta_cr_n, t0: t0_n})))
R['numeric_example'] = {
    'parameters': {'kappa': 1.0, 'units': 'Planck units (G=h=c=k_B=1)', 'g_b': g_b, 'g_f': g_f,
                   'g_star': g_star, 'g_n': g_n, 'alpha_D': alpha_n, 'A=a_r*T_r': 1.0},
    'h_star': hstar_n, 'h_n': hn_n,
    'T_cr': T_cr_n, 'T_st': T_st_n, 'T_cr_over_T_st': T_cr_n / T_st_n,
    'a_cr_over_A': a_cr_n, 'T_cr_times_a_cr_over_A': T_cr_n * a_cr_n,
    'v_from_friedmann_over_A': v_n, 'v_from_eq24_over_A': v_eq24,
    'v_match_rel_error': abs(v_n - v_eq24) / v_eq24,
    'rho_eff_at_cr': rho_cr, 'p_eff_at_cr': p_cr, 'p_eff_over_rho_eff_at_cr': p_cr / rho_cr,
    'NEC_at_cr': rho_cr + p_cr, 'SEC_at_cr': rho_cr + 3 * p_cr,
    'cusp_slope_from_series': ratio_n, 'cusp_slope_v': v_n,
    'cusp_slope_rel_error': abs(ratio_n - v_n) / v_n if v_n else None,
}

R['resolution'] = {
    'former_status': 'C: Dirac branch raw radiation scaling violates continuity by 6 H q_D; no bounce numbers claimed',
    'resolved_status': 'RESOLVED_WITHIN_SOURCE_MODEL: Poplawski 2012 temperature-law closure (Eqs. 11-26) makes continuity exact and gives a closed-form cusp-like bounce',
    'key_results': [
        'epsilon=h_* T^4, p=epsilon/3, n=h_n T^3, rho_eff=epsilon-alpha n^2, p_eff=p+alpha n^2 with alpha=9 kappa/16',
        'Continuity is satisfied identically by a(T)=(a_r T_r/T) exp(3 alpha h_n^2 T^2/(4 h_*))',
        'T_cr=sqrt(2 h_*/(3 alpha h_n^2)), T_st=sqrt(h_*/alpha h_n^2), T_cr/T_st=sqrt(2/3)',
        'a_cr=(a_r T_r) sqrt(3 e alpha h_n^2/(2 h_*)) > 0; minimum scale factor finite',
        'Friedmann + temperature law give the velocity jump v at the cusp: v=sqrt(32e/243)(h_*/h_n) a_r T_r (Eq. 24) verified symbolically and numerically',
        'Metric is continuous but a(t) ~ a_cr + v|t| has a cusp: da/dt jumps from -v to +v, d^2a/dt^2 contains 2v delta(t); classical FLRW curvature is distributional/undefined at the bounce. Not a smooth C^2 regular bounce.',
        'Effective Dirac branch energy conditions: NEC=rho_eff+p_eff=epsilon+p>0 and SEC=rho_eff+3p_eff=epsilon+3p+2 alpha n^2>0 hold (strong energy condition enhanced, attractive), while at the bounce p_eff>rho_eff (DEC violated).',
    ],
    'non_claims': 'Source-model algebraic/thermodynamic closure only; no complete PDE, stability, or viable black-hole interior claim. The cusp is not a smooth regular bounce.',
}
R['pass'] = bool(
    R['symbolic']['continuity_holds_identically']
    and R['symbolic']['eq19_H2_matches_friedmann']
    and R['symbolic']['eq24_velocity_check']
    and R['numeric_example']['v_match_rel_error'] < 1e-12
    and R['numeric_example']['cusp_slope_rel_error'] < 1e-9
)
with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(R, fh, indent=1, ensure_ascii=False)
print('written', OUT)
print('pass', R['pass'])
print(json.dumps(R['symbolic'], indent=1))
print(json.dumps(R['cusp'], indent=1))
print(json.dumps(R['numeric_example'], indent=1))
