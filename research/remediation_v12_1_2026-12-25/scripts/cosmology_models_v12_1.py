"""v12.1 recalculation of homogeneous effective cosmology for each defensible
spin-normalization convention. Effective homogeneous fluid truncation only.
Writes validation/cosmology_models_results.json.
"""
from __future__ import annotations
import os, json, math, datetime
import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp, quad

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(WORK, 'validation', 'cosmology_models_results.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

R = {'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'artifact': 'v12_1_cosmology_models_results'}

# ---------------------------------------------------------------------------
# Symbolic general formulas (c=1, G=1; kappa=8*pi*G keeps symbolic)
# ---------------------------------------------------------------------------
t, a, k, Lam, kap, alpha, n0, rm, rr, rv = sp.symbols('t a k Lambda kappa alpha n0 rho_m0 rho_r0 rho_vac', real=True)
au = sp.Function('a', positive=True)(t)
H = sp.diff(au, t) / au
rho = rm * au**-3 + rr * au**-4 + rv
p = rr / 3 * au**-4 - rv
q = alpha * n0**2 * au**-6
rho_eff = rho - q
p_eff = p - q
H2 = sp.simplify(kap * rho_eff / 3 - k / au**2 + Lam / 3)
acc_over_a = sp.simplify(-kap * (rho_eff + 3 * p_eff) / 6 + Lam / 3)
cont = sp.simplify(sp.diff(rho_eff, t) + 3 * H * (rho_eff + p_eff))
# At a turning point H=0 and Lambda=0: acceleration condition
acc_at_H0 = sp.simplify(-kap * (rho + 3 * p - 4 * q) / 6)
cond_4q = sp.simplify(4 * q - (rho + 3 * p))
R['symbolic'] = {
    'rho_eff': str(sp.simplify(rho_eff)), 'p_eff': str(sp.simplify(p_eff)),
    'q': str(q), 'Friedmann_H2': str(H2), 'acceleration_over_a': str(acc_over_a),
    'continuity_residual_zero': bool(cont == 0), 'continuity_expression': str(cont),
    'bounce_condition_Lambda0_at_H0': 'a_ddot/a = -kappa*(rho_tot+3*p_tot-4q)/6 > 0  <=>  4q > rho_tot+3*p_tot',
    'condition_expression_proportional': str(sp.factor(sp.simplify(-kap * cond_4q / 6 - acc_at_H0))),
    'with_Lambda': 'at H=0: a_ddot/a = -kappa*(rho_tot+3*p_tot-4q)/6 + Lambda/3 > 0; constraint kappa*(rho_tot-q)/3 - k/a^2 + Lambda/3 = 0',
    'small_a_limit_a6_H2': str(sp.limit((kap * (rm * a**-3 + rr * a**-4 + rv - alpha * n0**2 * a**-6) / 3 - k / a**2 + Lam / 3) * a**6, a, 0)),
    'model_classification': 'Effective homogeneous fluid truncation (B within homogeneous effective model); not a complete torsionful Einstein-Cartan spacetime solution.',
}

# ---------------------------------------------------------------------------
# Numerical benchmark models (flat radiation-dominated, Lambda=0, rho_r0=1)
# ---------------------------------------------------------------------------
kapn = 8.0 * math.pi
alpha_base = kapn / 32.0
q0_base = 0.04
n0_sq = q0_base / alpha_base   # hold n0 fixed across conventions
models_spec = [
    ('M1_Poplawski_Cubero_baseline_1_32', 1/32, 'Popławski 2016 / Cubero-Popławski 2020: alpha=kappa(hbar c)^2/32; s_P^2=(hbar c n_f)^2/8; S_OK^2=(hbar c n_f)^2/32; q=alpha n_f^2'),
    ('M2_fixed_magnitude_spin_half_1_16', 1/16, 'Fixed-magnitude random spin-1/2: s_P^2=(hbar c n_f)^2/4 (2x Pop); q=2 alpha n_f^2'),
    ('M3_PBO_printed_average_1_8', 1/8, 'PBO 2017 Eq.(4.43) printed S_OK^2=hbar^2 n_f^2/8 with q=kappa S_OK^2; q=4 alpha n_f^2'),
    ('M4_quantum_Casimir_3_16', 3/16, 'Unpolarized quantum spin-1/2 sum_i<S_i^2>=3 hbar^2/4: q=6 alpha n_f^2'),
]
def q0_for(c):
    return c * kapn * n0_sq

def rho_r(a_, rr0=1.0): return rr0 * a_ ** -4
def p_r(a_, rr0=1.0): return rho_r(a_, rr0) / 3.0

results = []
for name, c, desc in models_spec:
    q0 = q0_for(c)
    ab = math.sqrt(q0)  # exact for k=0 Lambda=0 radiation-only
    def H2f(a_): return kapn * (rho_r(a_) - q0 * a_ ** -6) / 3.0
    def Hmag(a_): return math.sqrt(H2f(a_))
    t_b, terr = quad(lambda x: 1.0 / (x * Hmag(x)), ab, 1.0, epsabs=1e-13, epsrel=1e-13)
    H0 = -math.sqrt(kapn * (1.0 - q0) / 3.0)
    def rhs(t_, y):
        a_, H_ = y
        rho_ = rho_r(a_); p_ = p_r(a_); q_ = q0 * a_ ** -6
        return [a_ * H_, -kapn * ((rho_ - q_) + (p_ - q_)) / 2.0]
    def ev(t_, y): return y[1]
    ev.terminal = True; ev.direction = 1
    sol = solve_ivp(rhs, (0.0, 2.0), (1.0, H0), events=ev, rtol=1e-12, atol=1e-14, dense_output=True, max_step=1e-3)
    tb_ode = float(sol.t_events[0][0]) if len(sol.t_events[0]) else None
    ab_ode = float(sol.y_events[0][0][0]) if len(sol.y_events[0]) else None
    # constrain residual
    ts = np.linspace(0, tb_ode, 300); ys = sol.sol(ts)
    resid = [float(ys[1, i] ** 2 - H2f(ys[0, i])) for i in range(len(ts))]
    # bounce values
    qb = q0 * ab ** -6; rhob = rho_r(ab); pb = p_r(ab); rhoeb = rhob - qb; peb = pb - qb
    B = -kapn * (rhoeb + 3 * peb) / 6.0   # a_ddot/a at bounce
    addot = B * ab
    R_scalar = -2 * kapn * qb              # -6 B
    Ric2 = 12 * B ** 2
    K_kretschmann = 12 * B ** 2
    NEC_b = rhoeb + peb
    SEC_b = rhoeb + 3 * peb
    # along contraction from a=1 to ab
    alphas_sample = np.geomspace(ab, 1.0, 200)
    necs = []; secs = []; rho_effs = []
    for x in alphas_sample:
        qx = q0 * x ** -6; rx = rho_r(x); px = p_r(x)
        rho_effs.append(rx - qx); necs.append((rx - qx) + (px - qx)); secs.append((rx - qx) + 3 * (px - qx))
    results.append({
        'model': name, 'coefficient_c_q_over_kappa_hbarc2_n2': c, 'alpha': c * kapn,
        'alpha_over_baseline': c / (1/32), 'description': desc,
        'benchmark_parameters': {'kappa': kapn, 'rho_r0': 1.0, 'n0_squared': n0_sq, 'q0': q0, 'k': 0, 'Lambda': 0, 'a0': 1.0, 'H0': H0},
        'torsion_contribution': {'q_at_a0': q0, 'q_at_bounce': qb, 'rho_at_bounce': rhob, 'q_over_rho_at_bounce': qb / rhob,
                                 'q_over_rho_at_a0': q0 / rho_r(1.0)},
        'bounce_values': {'a_bounce': ab, 'H_bounce': 0.0, 'rho': rhob, 'p': pb, 'q': qb,
                          'rho_eff': rhoeb, 'p_eff': peb, 'a_ddot_over_a': B, 'a_ddot': addot},
        'minimum_scale_factor': ab,
        'q_over_rho_at_bounce': 1.0,
        'bounce_condition_4q_gt_rho_plus_3p_at_bounce': True,
        'a_bounce_analytic': ab, 'a_bounce_ode': ab_ode, 't_bounce_quadrature': t_b, 't_bounce_ode': tb_ode,
        'acceleration_over_a_at_bounce': B, 'a_ddot_at_bounce': addot,
        'curvature_invariants_at_bounce': {'Ricci_scalar': R_scalar, 'Ricci_squared': Ric2, 'Kretschmann': K_kretschmann, 'Weyl_squared': 0.0},
        'energy_conditions_at_bounce': {'NEC_rho_eff_plus_p_eff': NEC_b, 'SEC_rho_eff_plus_3p_eff': SEC_b,
                                        'WEC_holds': bool(rhoeb >= 0 and NEC_b >= 0), 'NEC_holds': bool(NEC_b >= 0),
                                        'SEC_holds': bool(SEC_b >= 0), 'DEC_holds': bool(rhoeb >= abs(peb)),
                                        'violations': 'NEC, SEC, WEC, DEC violated at bounce (NEC value negative)' if NEC_b < 0 else 'see values'},
        'along_contraction': {'min_rho_eff': float(min(rho_effs)), 'max_rho_eff': float(max(rho_effs)),
                              'min_NEC': float(min(necs)), 'max_NEC': float(max(necs)),
                              'min_SEC': float(min(secs)), 'max_SEC': float(max(secs))},
        'constraint_preservation': {'ode_max_abs_constraint_residual': float(max(abs(v) for v in resid)),
                                    'continuity_residual_analytic': 0.0},
        'regularity': 'a_b>0, H=0, finite a_ddot and finite curvature invariants: regular within the effective homogeneous ODE; not a full EC spacetime regularity proof.',
    })

R['models'] = results

# Dirac-spinor branch continuity obstruction (raw scaling, no Cubero-Poplawski thermodynamics)
a_s, t_s, kap_s, n0_s = sp.symbols('a t kappa n0', positive=True)
qD0 = sp.Rational(9, 16) * kap_s * n0_s ** 2
qD = qD0 * a_s ** -6
rho_r = a_s ** -4
p_r_sym = rho_r / 3
a_f = sp.Function('a', positive=True)(t_s)
H_s = sp.diff(a_f, t_s) / a_f
qe = qD0 * a_f ** -6; re = a_f ** -4; pe = a_f ** -4 / 3
resid_D = sp.simplify(sp.diff(re - qe, t_s) + 3 * H_s * ((re - qe) + (pe + qe)))
R['dirac_branch'] = {
    'q_D': str(sp.Rational(9, 16) * kap_s * n0_s ** 2 * a_s ** -6),
    'rho_eff': 'rho - q_D', 'p_eff': 'p + q_D',
    'continuity_residual': str(resid_D),
    'residual_equals_6H_qD': bool(sp.simplify(resid_D - 6 * H_s * qe) == 0),
    'verdict': 'Separate Dirac-spinor matter action; raw radiation scaling with p_eff=p+q_D is not continuous: residual 6H q_D. Requires the Cubero-Poplawski temperature/first-law closure; no bounce numbers are claimed here.',
}

R['comparison'] = {
    'a_bounce_formula_k0_Lambda0_radiation': 'a_b = sqrt(q0/rho_r0); q0 = c*kappa*(hbar c)^2*n0^2',
    'a_bounce_scaling_with_c': 'a_b proportional to sqrt(c) at fixed n0,rho_r0 (i.e. c^0.5; equivalent to sqrt(q0/rho_r0))',
    'parameter_choice': 'n0_squared = 0.04/(kappa/32) is held fixed across M1-M4, so q0 = 0.04 * (c/(1/32)) = 0.04, 0.08, 0.16, 0.24; a_b is computed, not assumed.',
    'scope': 'Effective homogeneous fluid truncation (perfect fluid + algebraic spin-spin correction q=alpha n_f^2 with n_f ~ a^-3); flat k=0, Lambda=0, radiation only for the numerical table. This is NOT a complete torsionful Einstein-Cartan spacetime solution.',
    'quantitative': [{'model': m['model'], 'c': m['coefficient_c_q_over_kappa_hbarc2_n2'], 'q0': m['benchmark_parameters']['q0'],
                      'a_bounce': m['a_bounce_analytic'], 't_bounce': m['t_bounce_quadrature'], 'a_ddot_bounce': m['a_ddot_at_bounce'],
                      'Ricci_scalar': m['curvature_invariants_at_bounce']['Ricci_scalar']} for m in results],
}
with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump(R, fh, indent=1)
print('written', OUT)
for m in results:
    print(m['model'], 'c=', m['coefficient_c_q_over_kappa_hbarc2_n2'], 'q0=', round(m['benchmark_parameters']['q0'], 3),
          'a_b=', round(m['a_bounce_analytic'], 6), 't_b=', round(m['t_bounce_quadrature'], 6), 'addot_b=', round(m['a_ddot_at_bounce'], 4),
          'NEC_b=', round(m['energy_conditions_at_bounce']['NEC_rho_eff_plus_p_eff'], 3))
print('continuity residual Dirac:', R['dirac_branch']['continuity_residual'], 'equals6HqD', R['dirac_branch']['residual_equals_6H_qD'])
