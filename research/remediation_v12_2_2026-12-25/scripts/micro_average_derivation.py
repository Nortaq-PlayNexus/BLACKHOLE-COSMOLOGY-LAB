"""v12.2 resolution of the spin micro-average factor (formerly Class D).

Derives the spin-density invariant for a spin-1/2 particle from an explicit
Dirac spinor in the rest frame (Dirac representation), compares it with the
Popławski (s_ij) and OK/PBO (S_mu_nu with 1/2) normalizations, shows what
random orientation averaging does and does not change, and records the
Hehl-von der Heyde-Kerlick-Nester (1976) statement that the random-spin
squared-density scaling is an assumption.

Writes validation/micro_average_results.json.
"""
from __future__ import annotations
import datetime
import json
import os
import sympy as sp
import numpy as np

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(WORK, 'validation', 'micro_average_results.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
R = {'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'artifact': 'v12_2_micro_average_resolution'}

# ---------------------------------------------------------------------------
# 1. Explicit Dirac spinor calculation (Dirac representation)
# ---------------------------------------------------------------------------
I2 = sp.eye(2)
Z2 = sp.zeros(2, 2)
sigma = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])]
gamma0 = sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]]))
gamma = [sp.Matrix(sp.BlockMatrix([[Z2, sigma[i]], [-sigma[i], Z2]])) for i in range(3)]
gamma5 = sp.I * gamma0 * gamma[0] * gamma[1] * gamma[2]
assert sp.simplify(gamma5 * gamma5 - sp.eye(4)) == sp.zeros(4, 4)


def spinor_rest(spin: str):
    if spin == 'up':
        return sp.Matrix([1, 0, 1, 0])
    if spin == 'down':
        return sp.Matrix([0, 1, 0, -1])
    if spin == 'x+':
        r = 1 / sp.sqrt(2)
        return sp.Matrix([r, r, r, r])
    if spin == 'y+':
        return sp.Matrix([1 / sp.sqrt(2), sp.I / sp.sqrt(2), 1 / sp.sqrt(2), sp.I / sp.sqrt(2)])
    raise ValueError(spin)


def axial_spin_vector(u):
    """s^i = (1/2) psi_bar gamma^i gamma^5 psi, with psi_bar = u^dagger gamma^0."""
    ubar = u.conjugate().T * gamma0
    dens = sp.simplify((ubar * gamma0 * u)[0])  # n = psi_bar gamma^0 psi = u^dagger u
    s = [sp.simplify(sp.Rational(1, 2) * (ubar * gamma[i] * gamma5 * u)[0]) for i in range(3)]
    return sp.simplify(dens), [sp.simplify(x) for x in s]


dirac = {}
for label in ['up', 'down', 'x+', 'y+']:
    n, s = axial_spin_vector(spinor_rest(label))
    svec_sq = sp.simplify(sum(x ** 2 for x in s))
    dirac[label] = {'n': str(n), 'spin_vector_density': [str(x) for x in s],
                    's_vec_sq_over_n_sq': str(sp.simplify(svec_sq / n ** 2))}
R['dirac_spinor'] = {
    'representation': 'Dirac representation, rest frame, (+---) metric, u^0=1, u_i=(1,0,0,0)',
    'normalization': 'u^dagger u = n = 2 for the explicit rest spinors; ratios are per-particle',
    'states': dirac,
    'conclusion': 'For any pure spin-1/2 rest spinor, |s_vec| = n/2, so s_vec^2/n^2 = 1/4 (hbar=c=1).'
}

# ---------------------------------------------------------------------------
# 2. Poplawski normalization: s^2 = (1/2) s_ij s^ij = |s_vec|^2
# ---------------------------------------------------------------------------
# For spin along z: s^12 = +s_z (or sign), s^21 = -s^12; (1/2) s_ij s^ij = (s^12)^2.
n_sym, hbar = sp.symbols('n hbar', positive=True)
s12_fixed = hbar * n_sym / 2
s2_pop_fixed = sp.simplify(sp.Rational(1, 2) * (2 * s12_fixed ** 2))
s2_pop_printed = hbar ** 2 * n_sym ** 2 / 8
s2_pop_quantum = sp.Rational(3, 4) * hbar ** 2 * n_sym ** 2

# OK/PBO normalization: S_ij = (1/2) rho mu_ij -> S^2 = (1/8) rho^2 mu_ij mu^ij.
# For spin vector magnitude hbar/2: mu_ij mu^ij = 2 (hbar/2)^2 = hbar^2/2.
mu_sq_fixed = sp.Rational(1, 2) * hbar ** 2
S2_ok_fixed = sp.simplify(sp.Rational(1, 8) * n_sym ** 2 * mu_sq_fixed)
S2_ok_printed = hbar ** 2 * n_sym ** 2 / 8
S2_ok_pop_converted = sp.simplify(s2_pop_printed / 4)

R['normalizations'] = {
    'poplawski_fixed_magnitude_spin_half': {
        's_vec_magnitude_per_particle': 'hbar/2',
        's2_pop': str(s2_pop_fixed),
        'ratio_to_pop_printed_1_8': '2',
        'required_per_particle_magnitude_for_1_8': 'hbar/(2*sqrt(2))',
    },
    'pbo_ok_fixed_magnitude_spin_half': {
        'specific_spin_mu_ij_mu^ij': str(mu_sq_fixed),
        'S2_ok': str(S2_ok_fixed),
        'ratio_to_pbo_printed_1_8': '1/2',
        'note': 'PBO printed S^2 = hbar^2 rho^2/8 is twice the value implied by PBO Eq. (4.6) and |spin| = hbar/2; it requires mu_ij mu^ij = hbar^2 (|mu| = hbar/sqrt(2)).',
    },
    'poplawski_printed_1_8': {'s2_pop_printed': str(s2_pop_printed), 'status': 'literature convention/assumption (half the fixed-magnitude value)'},
    'pbo_printed_1_8_for_S': {'S2_ok_printed': str(S2_ok_printed), 'status': 'twice the fixed-magnitude spin-1/2 value in OK/PBO normalization; four times the Poplawski-converted value'},
    'poplawski_converted_to_ok': {'S2_ok_converted': str(S2_ok_pop_converted), 'ratio_pbo_printed_over_converted': '4'},
    'unpolarized_quantum_spin_half_casimir': {
        's2_pop_quantum': str(s2_pop_quantum),
        'S2_ok_quantum': str(sp.simplify(s2_pop_quantum / 4)),
        'ratio_to_pop_printed_1_8': '6',
        'note': 'Quantum spin-1/2 Casimir S_x^2+S_y^2+S_z^2 = 3 hbar^2/4 per particle; not equal to the square of a mean spin density and not implied by random orientation of a fixed-length classical vector.',
    },
    'ratios': {'pop_printed_1_8': 1, 'fixed_magnitude_pop': 2, 'pbo_printed_for_S': 4, 'unpolarized_quantum': 6},
}

# ---------------------------------------------------------------------------
# 3. What random orientation averaging does (explicit numerical check)
# ---------------------------------------------------------------------------
rng = np.random.default_rng(20261225)
dirs = rng.normal(size=(200000, 3))
dirs = dirs / np.linalg.norm(dirs, axis=1, keepdims=True)
mean_vec = dirs.mean(axis=0)
mean_sq = np.mean(np.sum(dirs ** 2, axis=1))
R['orientation_averaging'] = {
    'samples': int(dirs.shape[0]),
    'max_abs_mean_component': float(np.max(np.abs(mean_vec))),
    'mean_squared_length': float(mean_sq),
    'conclusion': 'Random orientations make <s_i> = 0 but preserve <|s|^2> = |s|^2; orientation averaging cannot turn s^2=(hbar n)^2/4 into (hbar n)^2/8.',
    'pass': bool(np.max(np.abs(mean_vec)) < 0.01 and abs(mean_sq - 1.0) < 1e-12),
}

# ---------------------------------------------------------------------------
# 4. Hehl et al. 1976 source statement (assumption, not derivation)
# ---------------------------------------------------------------------------
R['source_statement'] = {
    'reference': 'F. W. Hehl, P. von der Heyde, G. D. Kerlick, J. M. Nester, Rev. Mod. Phys. 48, 393 (1976), p. 409',
    'source_file_sha256': 'a5aa872c97e88f2a5e72554974166e3c51c5b078889bcf8e531afda4b958bcb9',
    'quote': ('Certainly, the density of spin-squared for a completely polarized fluid scales as the inverse square of the volume. '
              'It is consistent with our view of spinning matter as a continuum to assume such a scaling for randomly oriented particles as well. '
              'Of course, such an assumption must be justified physically.'),
    'conclusion': 'The 1/8 random-spin factor is a literature assumption/convention for the squared spin density of randomly oriented particles, not a first-principles theorem.',
}

R['resolution'] = {
    'former_class': 'D (unresolved micro-average 1/8 vs 1/4 vs 3/4)',
    'resolved_classification': 'RESOLVED_AS_SOURCE_CONVENTION_ASSUMPTION',
    'physical_derived_values': {
        'fixed_magnitude_spin_half_pop': 'hbar^2 n^2/4 (alpha=kappa/16)',
        'fixed_magnitude_spin_half_ok_pbo': 'hbar^2 n^2/16',
        'unpolarized_quantum_spin_half_pop': '3 hbar^2 n^2/4 (alpha=3 kappa/16)',
    },
    'literature_values': {
        'poplawski_2016_1_8': 'hbar^2 n^2/8 (alpha=kappa/32): an assumption/convention, half the fixed-magnitude value, not derived',
        'pbo_2017_printed_S_1_8': 'hbar^2 n^2/8 in OK normalization: twice the fixed-magnitude spin-1/2 value in that normalization and four times the Poplawski-converted value; unstated convention/possible source error',
        'hehl1976_review': 'states explicitly that the random-spin inverse-volume scaling is assumed, not derived',
    },
    'project_decision': ('Retain Poplawski/Cubero alpha=kappa(hbar c)^2/32 (s_P^2=(hbar c n_f)^2/8) as the source-convention baseline; '
                         'the physically derived fixed-magnitude value is s_P^2=(hbar c n_f)^2/4 (alpha=kappa/16), and the unpolarized quantum value is 3/4 (alpha=3kappa/16). '
                         'No derivation ambiguity remains: the 1/8 factor is an explicitly assumed convention; numerical results remain convention-dependent.'),
}

ok = (dirac['up']['s_vec_sq_over_n_sq'] == '1/4' and dirac['down']['s_vec_sq_over_n_sq'] == '1/4'
      and sp.simplify(s2_pop_fixed - hbar ** 2 * n_sym ** 2 / 4) == 0
      and sp.simplify(S2_ok_fixed - hbar ** 2 * n_sym ** 2 / 16) == 0
      and sp.simplify(S2_ok_pop_converted - hbar ** 2 * n_sym ** 2 / 32) == 0
      and R['orientation_averaging']['pass'])
R['pass'] = bool(ok)
with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(R, fh, indent=1, ensure_ascii=False)
print('written', OUT)
print('pass', R['pass'])
print(json.dumps(dirac, indent=1)[:400])
print('s2_pop_fixed', s2_pop_fixed, 'S2_ok_fixed', S2_ok_fixed, 'S2_ok_converted', S2_ok_pop_converted)
print('orientation', R['orientation_averaging'])
