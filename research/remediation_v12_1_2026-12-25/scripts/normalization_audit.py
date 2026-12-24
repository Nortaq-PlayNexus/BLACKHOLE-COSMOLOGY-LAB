"""v12.1 spin-normalization audit: primary-source conversion checks.

Reads no external files; symbolic checks + recorded source evidence.
Writes validation/normalization_results.json.
"""
from __future__ import annotations
import os, json, datetime
import sympy as sp

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(WORK, 'validation', 'normalization_results.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)

R = {'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'artifact': 'v12_1_spin_normalization_results'}

# ---------------------------------------------------------------------------
# 1. Torsion-equation comparison: Poplawski (s) vs BHL/OK/PBO (S)
# ---------------------------------------------------------------------------
kappa, c = sp.symbols('kappa c', positive=True)
# Poplawski 2012 Eq (1) / 2016 Eq (1), Frenkel trace S_i=0, spin fluid s_{ijk}=s_{ij}u_k:
#   T^{j}_{ik} = -(kappa/2) u^j s_{ik}
# BHL 2007 Eq (21) / PBO 2017 p.61:
#   Q^{j}_{ik} = kappa c u^j S_{ik}
# Equate same torsion T=Q (both authors define torsion as the 1/2-antisymmetrized connection:
#   Poplawski 2012: S^k_{ij}=Gamma^k_{[ij]}; BHL Eq(1): Q^lambda_{mu nu}=Gamma^lambda_{[mu nu]};
#   PBO Eq(1.3): Q^lambda_{mu nu}=Gamma^lambda_{[mu nu]}):
s_ik, S_ik, uj = sp.symbols('s_ik S_ik u_j')
eq = sp.Eq(-kappa / 2 * uj * s_ik, kappa * c * uj * S_ik)
sol = sp.solve(eq, s_ik)[0]
R['torsion_conversion'] = {
    'poplawski_torsion_source': '-(kappa/2) u^j s_ik (Frenkel trace zero)',
    'bhl_pbo_torsion_source': 'kappa c u^j S_ik',
    'relation_s_in_terms_of_S': str(sp.simplify(sol)),
    'with_c_equals_1': str(sp.simplify(sol.subs(c, 1))),
    'conclusion': 's_P = -2 S_OK/BHL/PBO (sign is index-order convention; magnitude factor 2). Hence s_P^2 = 4 S^2 (quadratic invariants).',
}

# ---------------------------------------------------------------------------
# 2. Invariants and effective corrections
# ---------------------------------------------------------------------------
S2 = sp.symbols('S2', positive=True)   # 1/2 S_ij S^ij for OK/BHL/PBO-normalized S
s2 = 4 * S2                             # 1/2 s_ij s^ij for Poplawski-normalized s=2S
q_pop = sp.Rational(1, 4) * kappa * s2
q_bhl = kappa * S2
R['effective_corrections'] = {
    'S2_ok_bhl_pbo': str(S2),
    's2_poplawski': str(s2),
    'q_poplawski_kappa_over_4_s2': str(sp.simplify(q_pop)),
    'q_bhl_pbo_kappa_S2': str(sp.simplify(q_bhl)),
    'equal': bool(sp.simplify(q_pop - q_bhl) == 0),
    'conclusion': 'The factor-4 difference between q=kappa*s^2/4 (Poplawski s-tensor) and q=kappa*S^2 (OK/BHL/PBO S-tensor) is a normalization conversion B; it is not a mathematical error. It becomes an error only if s^2 (Poplawski scalar) is substituted for S^2 (OK/BHL/PBO scalar) without the factor 4 (as v12.0.0 GAP-7 did).',
}

# ---------------------------------------------------------------------------
# 3. Tetrad/tensor definitions and project mapping
# ---------------------------------------------------------------------------
rho, a, mu12, sig12 = sp.symbols('rho a mu12 sig12', real=True)
# OK Eq (3.23)/PBO Eq (4.6): S^{ij} = -(1/2) rho mu^{ij} b b  (sign of OK absorbed into sigma)
# project: S^{ij} = (1/2) sigma^{ij} b b
# => S_proj = S_OK/BHL/PBO when sigma = -rho mu.
R['tensor_definitions'] = {
    'OK1987_Eq3.23': 'S^{alpha beta} = -(1/2) rho b_i^alpha b_j^beta mu^{ij}  (explicit factor 1/2; rho-weighted)',
    'PBO2017_Eq4.6_page61': 'S^{mu nu} = (1/2) rho mu^{ij} b_i^mu b_j^nu  (visually verified, printed p.61)',
    'BHL2007_Eq18_21': 'S_{mu nu}=-S_{nu mu}; S^lambda_{mu nu}=u^lambda S_{mu nu}; Q^lambda_{mu nu}=kappa u^lambda S_{mu nu}',
    'project': 'S^{mu nu} = (1/2) sigma^{ij} b_i^mu b_j^nu',
    'mapping_phase64': 'sigma^{ij} = -rho mu^{ij}  => S_proj = S_OK = S_BHL = S_PBO',
    'Poplawski_s_tensor': 's_{ij} = rho mu^{ij} b b = 2 S_proj (magnitude; sign/index convention differs)',
    'invariant_relations': {'S2': 'S_proj^2 = (1/2) S_{mu nu}S^{mu nu} = sigma_A^2/8', 's2': 's_P^2 = (1/2)s_ij s^ij = 4 S2 = sigma_A^2/2'},
}

# ---------------------------------------------------------------------------
# 4. Micro averages and model coefficients (units hbar=c=1; kappa=8*pi*G)
# ---------------------------------------------------------------------------
hbarc, nf = sp.symbols('hbar_c n_f', positive=True)
# Poplawski 2016 Eq (7)-(8): s_P^2 = (1/2)s_ij s^ij = (1/8)(hbar c n_f)^2
s2_pop = (hbarc * nf) ** 2 / 8
S2_pop_converted = sp.simplify(s2_pop / 4)
sigmaA2_pop = sp.simplify(8 * S2_pop_converted)
alpha_pop = sp.simplify(kappa * S2_pop_converted / nf**2)   # q=kappa S2 = alpha nf^2
q_pop_n = sp.simplify(kappa * S2_pop_converted)
assert sp.simplify(alpha_pop - kappa * hbarc**2 / 32) == 0
# PBO 2017 Eq (4.43) printed: S_OK^2 = hbar^2 rho^2 / 8
S2_pbo = (hbarc * nf) ** 2 / 8
q_pbo_n = sp.simplify(kappa * S2_pbo)
alpha_pbo = sp.simplify(q_pbo_n / nf**2)
# Fixed-magnitude classical spin-1/2 vector s_vec^2=(hbar/2)^2 n^2 -> s_P^2 = (hbar n)^2/4
s2_fixed = (hbarc * nf) ** 2 / 4
S2_fixed = sp.simplify(s2_fixed / 4)
q_fixed = sp.simplify(kappa * S2_fixed)
alpha_fixed = sp.simplify(q_fixed / nf**2)
# Unpolarized quantum spin-1/2 Casimir: sum_i <S_i^2> = 3 hbar^2 n^2/4 -> s_P^2 = 3(hbar c n)^2/4
s2_quant = sp.Rational(3, 4) * (hbarc * nf) ** 2
S2_quant = sp.simplify(s2_quant / 4)
q_quant = sp.simplify(kappa * S2_quant)
alpha_quant = sp.simplify(q_quant / nf**2)
# Dirac branch (Poplawski 2012 Eq 10; Cubero-Poplawski 2020 Eq 4-5): q_D = 9*kappa*(hbar c)^2*n^2/16, p_eff=p+q_D
q_dirac = sp.Rational(9, 16) * kappa * (hbarc * nf) ** 2
alpha_dirac = sp.simplify(q_dirac / nf**2)

def ratio_to_baseline(alpha):
    return str(sp.simplify(alpha / (kappa * hbarc**2 / 32)))

R['micro_conventions'] = {
    'poplawski_2016_spin_fluid': {
        's2_P': str(s2_pop), 'S2_OK_converted': str(S2_pop_converted), 'sigma_A_squared': str(sigmaA2_pop),
        'q': str(q_pop_n), 'alpha': str(alpha_pop), 'alpha_over_baseline': ratio_to_baseline(alpha_pop),
        'source': 'Poplawski 2016 arXiv:1410.3881v2 Eqs. (7)-(9); Cubero-Poplawski 2020 arXiv:1906.11824v1 (alpha=kappa(hbar c)^2/32)',
    },
    'pbo_2017_printed_fermion_average': {
        'S2_OK_printed': str(S2_pbo), 's2_P_equivalent': str(sp.simplify(4 * S2_pbo)),
        'q': str(q_pbo_n), 'alpha': str(alpha_pbo), 'alpha_over_baseline': ratio_to_baseline(alpha_pbo),
        'source': 'PBO 2017 book p.75 Eq. (4.43) (S^2=1/2 S_mu_nu S^mu_nu = hbar^2 rho^2/8); p.61 Eq. (4.6)-(4.7)',
        'note': 'With PBO/OK-normalized S tensor and coefficient q=kappa S^2, this gives 4x the Poplawski/Cubero alpha.',
    },
    'fixed_magnitude_spin_half_classical': {
        's2_P': str(s2_fixed), 'S2_OK_converted': str(S2_fixed), 'q': str(q_fixed), 'alpha': str(alpha_fixed),
        'alpha_over_baseline': ratio_to_baseline(alpha_fixed),
        'note': 's_vec^2=(hbar/2)^2 n^2; random orientation averaging preserves <|s|^2>; gives 2x baseline alpha.',
    },
    'unpolarized_quantum_spin_half_casimir': {
        's2_P': str(s2_quant), 'S2_OK_converted': str(S2_quant), 'q': str(q_quant), 'alpha': str(alpha_quant),
        'alpha_over_baseline': ratio_to_baseline(alpha_quant),
        'note': 'sum_i <S_i^2> = 3 hbar^2/4 per particle; gives 6x baseline alpha.',
    },
    'dirac_spinor_branch_cubero_poplawski': {
        'q_D': str(q_dirac), 'alpha_D': str(alpha_dirac), 'alpha_over_baseline': ratio_to_baseline(alpha_dirac),
        'pressure_sign': 'p_eff = p + q_D (positive spin pressure correction, unlike random-spin branch p_eff=p-q)',
        'source': 'Poplawski 2012 arXiv:1111.4595v2 Eq (10); Cubero-Poplawski 2020 arXiv:1906.11824v1 Eqs (4)-(5)',
        'caveat': 'Different matter action/thermodynamics; raw radiation scaling violates continuity by 6 H q_D; requires the Cubero-Poplawski temperature law.',
    },
}

R['micro_discrepancy'] = {
    'quotient_pbo_printed_S2_over_poplawski_converted_S2': '4',
    'explanation': ('After converting the Poplawski s-tensor to the OK/BHL/PBO S-tensor (s_P=2S), Poplawski 2016 Eq.(8) implies S^2=(hbar c n_f)^2/32, '
                    'whereas PBO 2017 Eq.(4.43) prints S^2=hbar^2 rho^2/8 (4x larger). Both cannot hold for the same spin-1/2 micro average and tensor normalization. '
                    'Standard fixed-magnitude spin-1/2 gives s_P^2=hbar^2 n^2/4 (2x Poplawski); unpolarized quantum Casimir gives 3hbar^2 n^2/4 (6x Poplawski). '
                    'Random orientation averaging does not change <|s|^2> and cannot explain a 1/8 factor.'),
    'classification': 'D (unresolved source/microscopic ambiguity for the 1/8 value; PBO-printed vs Poplawski-converted factor 4 is not resolved by tensor conversion alone)',
    'consequence': 'Keep Poplawski/Cubero alpha=kappa(hbar c)^2/32 as the project baseline convention, and treat PBO-printed (4x), fixed-magnitude 1/4 (2x), quantum 3/4 (6x), and Dirac branch separately as conditional models.',
}

R['classification_factor4'] = {
    'answer': 'B - normalization conversion between Poplawski s-tensor and OK/BHL/PBO S-tensor (s=2S, s^2=4S^2, kappa s^2/4 = kappa S^2)',
    'plus': 'v12.0.0 GAP-7 mixed the two scalars and mislabeled S_proj^2 as (hbar c n)^2/8; the correct Poplawski-converted value for the OK-normalized project tensor is (hbar c n)^2/32 (sigma_A^2=(hbar c n)^2/4), yielding q=alpha n^2 with alpha=kappa(hbar c)^2/32.',
    'plus2': 'The microscopic 1/8 vs 1/4/3-4 factor is classified D (unresolved); results using it are conditional.',
}

R['conversion_table'] = [
    {'quantity': 'spin density tensor', 'OK1987': 'S^{ab}=-(1/2) rho mu^{ij} b b (Eq 3.23)', 'BHL2007': 'S_{mu nu}, Frenkel S_{mu nu}u^nu=0 (Eq 18-20)', 'PBO2017': 'S^{mu nu}=(1/2) rho mu^{ij} b b (Eq 4.6, p.61)', 'Poplawski': 's_{ij} (density), s_{ijk}=s_{ij}u_k (2012 Eq?; 2016 Eq 5)', 'project': 'S^{mu nu}=(1/2) sigma^{ij} b b; sigma=-rho mu (Phase 64)', 'relation': 's_P = 2 S_OK (magnitude); S_proj=S_OK'},
    {'quantity': 'torsion-spin coupling', 'OK1987': 'variational Weyssenhoff fluid (torsion algebraic)', 'BHL2007': 'Q^lambda_{mu nu}=kappa u^lambda S_{mu nu} (Eq 21); Q=1/2-antisym (Eq 1)', 'PBO2017': 'Q^lambda_{mu nu}=kappa c u^lambda S_{mu nu}, Q=1/2-antisym (Eq 1.3)', 'Poplawski': 'S^j_{ik}=-(kappa/2) s^j_{ik} (Eq 1, Frenkel trace 0)', 'project': 'not independently derived in engine', 'relation': 'same torsion -> s_P=2S_OK'},
    {'quantity': 'spin scalar invariant', 'OK1987': 'S^2=1/2 S_{mu nu}S^{mu nu}', 'BHL2007': 'S^2=1/2 S_{mu nu}S^{mu nu}>=0 (Eq 22)', 'PBO2017': 'S^2:=1/2 S_{mu nu}S^{mu nu} (p.61)', 'Poplawski': 's^2=1/2 s_{ij}s^{ij} (2016 Eq 7)', 'project': 'S^2=1/2 S_{mu nu}S^{mu nu}=sigma_A^2/8=tilde_sigma^2/4', 'relation': 's_P^2=4 S_OK^2; S_proj^2=sigma_A^2/8'},
    {'quantity': 'effective correction', 'OK1987': 'T^{mu nu} eq (3.26); effective spin fluid', 'BHL2007': 'rho_s=rho-kappa S^2, p_s=p-kappa S^2 (Eq 27)', 'PBO2017': 'eps_eff=eps-kappa c^2 S^2, p_eff=p-kappa c^2 S^2 (Eq 4.7)', 'Poplawski': 'eps-(kappa/4)s^2, p-(kappa/4)s^2 (2016 Eq 6, 9)', 'project': 'rho_eff=rho-q, p_eff=p-q, q=kappa s_Plike^2/4=alpha n_f^2, alpha=kappa(hbar c)^2/32', 'relation': 'kappa s_P^2/4 = kappa S_OK^2 = q'},
    {'quantity': 'fermion micro average', 'OK1987': 'general equation of state (no hbar^2 n^2/8 formula in inspected text)', 'BHL2007': 'no explicit hbar^2 n^2/8 formula in arXiv v1', 'PBO2017': 'S^2=1/2 S S = hbar^2 rho^2/8 (p.75 Eq 4.43)', 'Poplawski': 's^2=(1/8)(hbar c n_f)^2 (2016 Eq 8); s^2=n^2/8 (2012)', 'project': 'uses s^2=(hbar c n_f)^2/8 with alpha=kappa(hbar c)^2/32 (matches Poplawski/Cubero alpha)', 'relation': 'source-discrepancy factor 4 between PBO S_OK^2 and Pop-converted S_OK^2=s_P^2/4'},
    {'quantity': 'PBO/OK-normalized S^2 from micro average', 'OK1987': '-', 'BHL2007': '-', 'PBO2017': 'S_OK^2=hbar^2 n_f^2/8 => q=kappa hbar^2 n_f^2/8 = 4 alpha n_f^2', 'Poplawski': 's_P^2=(hbar c n_f)^2/8 => S_OK^2=s_P^2/4=(hbar c n_f)^2/32 => q=alpha n_f^2', 'project': 'numerical q uses Pop/Cubero alpha (1/32); tensor S_proj is OK-normalized', 'relation': 'factor 4 unresolved micro discrepancy (D)'},
]

with open(OUT, 'w', encoding='utf-8') as fh:
    json.dump(R, fh, indent=1)
print('written', OUT)
print('torsion relation', R['torsion_conversion']['relation_s_in_terms_of_S'])
print('factor4 classification', R['classification_factor4']['answer'])
print('micro q ratios', {k: v.get('alpha_over_baseline') for k, v in R['micro_conventions'].items()})
