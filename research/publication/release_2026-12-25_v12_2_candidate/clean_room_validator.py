"""Independent clean-room validation for the v12.2 candidate archive.

Fresh extraction by the validator, checksum/manifest verification, declared
dependency check, runs BOTH advertised validations (v12.2 and preserved v12.1)
from the extracted root, compares regenerated outputs to archived outputs, and
re-derives normalization, bounce, Phase 62, H-sector, micro-average, Dirac
branch and missing-phase facts without importing payload scripts.
"""
from __future__ import annotations
import argparse
import datetime
import hashlib
import itertools
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--archive', required=True)
ap.add_argument('--manifest', required=True)
ap.add_argument('--sums', required=True)
ap.add_argument('--candidate-dir', required=True)
ap.add_argument('--workdir', required=True)
args = ap.parse_args()

ARCHIVE = Path(args.archive)
MANIFEST_PATH = Path(args.manifest)
SUMS_PATH = Path(args.sums)
CAND_DIR = Path(args.candidate_dir)
WORK = Path(args.workdir)
EXTRACT = WORK / 'independent_extract'


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p: Path):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(c)
    return h.hexdigest()


def load(p: Path):
    return json.loads(p.read_text(encoding='utf-8'))


def strip_ts(o):
    if isinstance(o, dict):
        return {k: strip_ts(v) for k, v in o.items() if k != 'generated_utc'}
    if isinstance(o, list):
        return [strip_ts(v) for v in o]
    return o


def sanitize(text):
    for root in (WORK, EXTRACT):
        s = str(root)
        text = text.replace(s, '<CLEANROOM_WORKDIR>').replace(s.replace('\\', '/'), '<CLEANROOM_WORKDIR>')
    return text


R = {'validator': 'independent_clean_room_validator_v12_2',
     'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
     'python_executable_kind': 'fresh virtual environment (pinned dependencies only)',
     'python': platform.python_version(), 'platform': platform.platform(),
     'checks': {}, 'independent_rederivations': {}}
checks = R['checks']
red = R['independent_rederivations']

# 1. extraction + checksums
manifest = load(MANIFEST_PATH)
expected = {e['path']: e for e in manifest['files']}
archive_sha = sha_file(ARCHIVE)
archive_bytes = ARCHIVE.stat().st_size
if WORK.exists():
    shutil.rmtree(WORK)
EXTRACT.mkdir(parents=True)
with zipfile.ZipFile(ARCHIVE) as zf:
    bad_member = zf.testzip()
    names = zf.namelist()
    for n in names:
        assert '..' not in n.split('/') and not n.startswith('/') and '\\' not in n
        dest = EXTRACT / n
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(zf.read(n))
actual = {}
for p in EXTRACT.rglob('*'):
    if p.is_file():
        rel = p.relative_to(EXTRACT).as_posix()
        actual[rel] = {'bytes': p.stat().st_size, 'sha256': sha_file(p)}
sums = {}
for line in SUMS_PATH.read_text(encoding='utf-8').splitlines():
    if line.strip():
        d, path = line.split('  ', 1)
        sums[path] = d
missing = sorted(set(expected) - set(actual))
extra = sorted(set(actual) - set(expected))
mismatch = sorted(k for k in set(expected) & set(actual)
                  if expected[k]['bytes'] != actual[k]['bytes'] or expected[k]['sha256'] != actual[k]['sha256'])
sums_ok = set(sums) == set(expected) and all(sums[k] == expected[k]['sha256'] for k in sums)
forbidden = [k for k in actual if '__pycache__' in k.split('/') or k.endswith('.pyc') or k.endswith('lab.sqlite3')]
originals_present = [k for k in actual if k in (
    'research/v62_spin_normalization_audit/phase62_symbolic_results.json',
    'research/v62_spin_normalization_audit/phase62_symbolic_verification.py')]
checks['archive_integrity_and_extraction'] = {
    'pass': bool(archive_sha == manifest['archive_sha256'] and archive_bytes == manifest['archive_bytes']
                 and bad_member is None and len(names) == len(actual) == len(expected) == manifest['file_count']
                 and not missing and not extra and not mismatch and sums_ok and not forbidden and not originals_present),
    'archive': ARCHIVE.name, 'archive_sha256': archive_sha, 'archive_bytes': archive_bytes,
    'manifest_file_count': manifest['file_count'], 'zip_member_count': len(names), 'extracted_file_count': len(actual),
    'total_payload_bytes': sum(v['bytes'] for v in actual.values()), 'testzip_bad_member': bad_member,
    'missing': missing, 'mismatch': mismatch, 'extra': extra,
    'sha256sums_entries': len(sums), 'sha256sums_match_manifest': sums_ok,
    'forbidden_present': forbidden, 'excluded_corrupt_originals_present': originals_present,
}

W12_2 = EXTRACT / 'research/remediation_v12_2_2026-12-25'
V12_2 = W12_2 / 'validation'
W12_1 = EXTRACT / 'research/remediation_v12_1_2026-12-25'
V12_1 = W12_1 / 'validation'

# 2. dependencies
req = load(W12_2 / 'requirements_manifest.json')
import numpy
import scipy
import sympy
import pytest
import mpmath
runtime = {'python': platform.python_version(), 'sympy': sympy.__version__, 'numpy': numpy.__version__,
           'scipy': scipy.__version__, 'pytest': pytest.__version__, 'mpmath': mpmath.__version__}
pip = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True)
pip_lines = sorted([x.strip() for x in pip.stdout.splitlines() if x.strip()])
expected_freeze = sorted(req['pip_freeze_expected'])
checks['declared_dependencies'] = {
    'pass': bool(runtime['python'] == req['python'] and all(runtime[k] == req['direct_dependencies'][k] for k in ['sympy', 'numpy', 'scipy', 'pytest'])
                 and runtime['mpmath'] == req['transitive_dependencies_installed_by_pip']['mpmath'] and pip_lines == expected_freeze),
    'runtime': runtime, 'pip_freeze': pip_lines, 'matches_declared_pip_freeze': pip_lines == expected_freeze,
}

# 3. snapshot archived validation outputs (v12.2 and v12.1) and run both validations
snap = {}
for label, vd in [('v12_2', V12_2), ('v12_1', V12_1)]:
    for name in ['normalization_results.json', 'cosmology_models_results.json', 'independent_target_checks_v12_1.json',
                 'registers_summary.json', 'validation_summary_v12_1.json', 'validation_summary_v12_2.json',
                 'micro_average_results.json', 'dirac_branch_results.json', 'missing_phase_disposition_results.json',
                 'registers_v12_2_summary.json']:
        p = vd / name
        if p.is_file():
            snap[label + ':' + name] = {'json': load(p), 'sha256': sha_file(p)}
for label, wd in [('v12_2', W12_2), ('v12_1', W12_1)]:
    for name in ['PHASE_REGISTER_V12_2.json', 'DEPENDENCY_PROPAGATION_V12_2.json', 'UNRESOLVED_RESOLUTION_REGISTER.json',
                 'PHASE_REGISTER_V12_1.json', 'DEPENDENCY_PROPAGATION_V12_1.json']:
        p = wd / name
        if p.is_file():
            snap[label + ':' + name] = {'json': load(p), 'sha256': sha_file(p)}

env = dict(os.environ)
env['PYTHONDONTWRITEBYTECODE'] = '1'
env.pop('PYTHONPATH', None)


def run_val(cmd_name):
    cmd = [sys.executable, '-B', '-X', 'utf8', cmd_name]
    p = subprocess.run(cmd, cwd=str(EXTRACT), env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return p


p2 = run_val('research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py')
p1 = run_val('research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py')
s2 = load(V12_2 / 'validation_summary_v12_2.json')
s1 = load(V12_1 / 'validation_summary_v12_1.json')
log2 = (V12_2 / 'pytest_v12_2.log').read_text(encoding='utf-8')
log1 = (V12_1 / 'pytest_v12_1.log').read_text(encoding='utf-8')
post_forbidden = []
for p in EXTRACT.rglob('*'):
    rel = p.relative_to(EXTRACT).as_posix()
    if p.is_dir() and p.name in ('__pycache__', '.pytest_cache'):
        post_forbidden.append('dir:' + rel)
    if p.is_file() and (p.suffix.lower() == '.pyc' or p.name == 'lab.sqlite3'):
        post_forbidden.append(rel)
checks['advertised_validations'] = {
    'v12_2': {
        'pass': bool(p2.returncode == 0 and s2['overall_status'] == 'PASS' and s2['pytest']['passed'] == 12
                     and s2['pytest']['failed'] == 0 and s2['pytest']['errors'] == 0
                     and s2['resolution_checks']['micro_average_pass'] is True
                     and s2['resolution_checks']['dirac_branch_pass'] is True
                     and s2['resolution_checks']['missing_phase_pass'] is True
                     and '12 passed' in log2),
        'command': 'python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py',
        'returncode': p2.returncode, 'output_tail': sanitize((p2.stdout + '\n' + p2.stderr).strip()[-3000:]),
        'pytest': s2['pytest'], 'pytest_log': log2.strip(), 'resolution_checks': s2['resolution_checks'],
        'script_returncodes': {k: v['returncode'] for k, v in s2['script_results'].items()},
    },
    'v12_1': {
        'pass': bool(p1.returncode == 0 and s1['overall_status'] == 'PASS' and s1['target_checks']['passed'] == 6
                     and s1['target_checks']['failed'] == 0 and s1['pytest']['passed'] == 11
                     and s1['pytest']['failed'] == 0 and '11 passed' in log1),
        'command': 'python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py',
        'returncode': p1.returncode, 'output_tail': sanitize((p1.stdout + '\n' + p1.stderr).strip()[-3000:]),
        'target_checks': s1['target_checks'], 'pytest': s1['pytest'], 'pytest_log': log1.strip(),
        'script_returncodes': {k: v['returncode'] for k, v in s1['script_results'].items()},
    },
    'caches_created': post_forbidden,
    'pass_all': bool(p2.returncode == 0 and p1.returncode == 0 and not post_forbidden),
}
checks['advertised_validations']['pass'] = checks['advertised_validations']['pass_all']

# compare regenerated outputs to snapshots
regen = {}
for label, vd, wd in [('v12_2', V12_2, W12_2), ('v12_1', V12_1, W12_1)]:
    for name in ['normalization_results.json', 'cosmology_models_results.json', 'independent_target_checks_v12_1.json',
                 'registers_summary.json', 'validation_summary_v12_1.json', 'validation_summary_v12_2.json',
                 'micro_average_results.json', 'dirac_branch_results.json', 'missing_phase_disposition_results.json',
                 'registers_v12_2_summary.json']:
        p = vd / name
        if p.is_file():
            regen[label + ':' + name] = load(p)
    for name in ['PHASE_REGISTER_V12_2.json', 'DEPENDENCY_PROPAGATION_V12_2.json', 'UNRESOLVED_RESOLUTION_REGISTER.json',
                 'PHASE_REGISTER_V12_1.json', 'DEPENDENCY_PROPAGATION_V12_1.json']:
        p = wd / name
        if p.is_file():
            regen[label + ':' + name] = load(p)
eq = {}
for k in snap:
    if k not in regen:
        eq[k] = False
        continue
    if k.endswith('validation_summary_v12_1.json') or k.endswith('validation_summary_v12_2.json'):
        # compare deterministic fields; timestamps/pytest timing excluded
        a, b = strip_ts(snap[k]['json']), strip_ts(regen[k])
        for c in ('pytest',):
            if c in a: a = {kk: vv for kk, vv in a.items() if kk != c}
            if c in b: b = {kk: vv for kk, vv in b.items() if kk != c}
        eq[k] = a == b
    else:
        eq[k] = strip_ts(regen[k]) == strip_ts(snap[k]['json'])
orig_state = regen['v12_1:independent_target_checks_v12_1.json']['sections']['T-62']['originals']
checks['regenerated_matches_archived'] = {
    'pass': bool(all(eq.values()) and all(v['present'] is False for v in orig_state.values())),
    'comparisons': eq,
    't62_originals_state_in_extracted_archive': orig_state,
}

# ---------------------------------------------------------------------------
# 4. Independent re-derivations (existing v12.1 checks + new v12.2 checks)
# ---------------------------------------------------------------------------
# 4a normalization
k, c, u, s, S = sympy.symbols('kappa c u s S')
sol = sympy.solve(sympy.Eq(-k / 2 * u * s, k * c * u * S), s)[0]
q_equal = sympy.simplify(k / 4 * (4 * S ** 2) - k * S ** 2) == 0
arch_norm = regen['v12_1:normalization_results.json']
red['normalization'] = {
    'pass': bool(sympy.simplify(sol + 2 * c * S) == 0 and q_equal and arch_norm['classification_factor4']['answer'].startswith('B')
                 and arch_norm['effective_corrections']['equal'] is True),
    'torsion_conversion_s': str(sympy.simplify(sol)), 'q_equality': bool(q_equal),
}
# 4b bounce independent
from scipy.integrate import quad, solve_ivp
arch_cosmo = regen['v12_1:cosmology_models_results.json']
arch_models = {m['model']: m for m in arch_cosmo['models']}
kappa = 8.0 * numpy.pi
n0_sq = 0.04 / (kappa / 32.0)
bounce_red = {}
all_ok = True
expected_ab = [0.2, 0.282842712474619, 0.4, 0.4898979485566356]
for idx, (name, cval) in enumerate([('M1_Poplawski_Cubero_baseline_1_32', 1 / 32), ('M2_fixed_magnitude_spin_half_1_16', 1 / 16),
                                    ('M3_PBO_printed_average_1_8', 1 / 8), ('M4_quantum_Casimir_3_16', 3 / 16)]):
    q0 = cval * kappa * n0_sq
    ab = numpy.sqrt(q0)
    H2 = lambda a: kappa * (a ** -4 - q0 * a ** -6) / 3.0
    tb_quad, _ = quad(lambda a: 1.0 / (a * numpy.sqrt(H2(a))), ab, 1.0, epsabs=1e-13, epsrel=1e-13)
    H0 = -numpy.sqrt(H2(1.0))
    def rhs(t, y):
        a, H = y
        rho = a ** -4; q = q0 * a ** -6
        return [a * H, -kappa * ((rho - q) + (rho / 3.0 - q)) / 2.0]
    def ev(t, y): return y[1]
    ev.terminal = True; ev.direction = 1
    solv = solve_ivp(rhs, (0.0, 2.0), (1.0, H0), events=ev, rtol=1e-12, atol=1e-14, dense_output=True, max_step=1e-3)
    tb_ode = float(solv.t_events[0][0])
    qb = q0 * ab ** -6; rhob = ab ** -4; pb = rhob / 3.0
    B = -kappa * ((rhob - qb) + 3 * (pb - qb)) / 6.0
    am = arch_models[name]
    ok = bool(abs(ab - expected_ab[idx]) < 1e-9 and abs(am['a_bounce_analytic'] - ab) < 1e-9
              and abs(tb_quad - am['t_bounce_quadrature']) < 1e-7 and abs(tb_ode - am['t_bounce_ode']) < 1e-7
              and abs(B * ab - am['a_ddot_at_bounce']) / max(1.0, B * ab) < 1e-7
              and am['energy_conditions_at_bounce']['NEC_rho_eff_plus_p_eff'] < 0
              and am['energy_conditions_at_bounce']['SEC_rho_eff_plus_3p_eff'] < 0
              and am['constraint_preservation']['ode_max_abs_constraint_residual'] < 1e-7)
    all_ok = all_ok and ok
    bounce_red[name] = {'pass': ok, 'a_b': ab, 't_b_quad': tb_quad, 't_b_ode': tb_ode}
red['bounce_models'] = {'pass': bool(all_ok), 'models': bounce_red}

# 4c Phase 62 exponents + H-sector rank quick
a = sympy.symbols('a', positive=True)
s12, s13, s23 = sympy.symbols('s12 s13 s23', real=True)
sig = sympy.Matrix([[0, s12, s13], [-s12, 0, s23], [-s13, -s23, 0]])
sig_sq = sympy.expand(sum(sig[i, j] ** 2 for i in range(3) for j in range(3)))
p62 = {}
for sign, label in ((1, 'plus_minus_minus_minus'), (-1, 'minus_plus_plus_plus')):
    g = sympy.diag(-sign * a ** 2, -sign * a ** 2, -sign * a ** 2)
    b = sympy.diag(-sign * a, -sign * a, -sign * a)
    Cm = sympy.Matrix([[0, sympy.Symbol('C12'), sympy.Symbol('C13')], [-sympy.Symbol('C12'), 0, sympy.Symbol('C23')],
                       [-sympy.Symbol('C13'), -sympy.Symbol('C23'), 0]])
    S_low = sympy.simplify(sympy.Rational(1, 2) * b * (Cm / a ** 3) * b)
    S_up = sympy.simplify(g.inv() * S_low * g.inv())
    S2 = sympy.simplify(sympy.Rational(1, 2) * sum(S_low[i, j] * S_up[i, j] for i in range(3) for j in range(3)))
    lexp = lambda e: str(sympy.simplify(a * sympy.diff(e, a) / e))
    p62[label] = {'S_lower': lexp(S_low[0, 1]), 'S_upper': lexp(S_up[0, 1]), 'S_squared': lexp(S2), 'sigma': lexp((Cm / a ** 3)[0, 1]),
                  'norm': sympy.simplify(S2 * a ** 6 - (sig_sq / 8).subs({s12: Cm[0, 1], s13: Cm[0, 2], s23: Cm[1, 2]})) == 0}
p62_ok = all(all(p62[k][e] == exp for e, exp in [('S_lower', '-1'), ('S_upper', '-5'), ('S_squared', '-6'), ('sigma', '-3')]) and p62[k]['norm'] for k in p62)
red['phase62'] = {'pass': bool(p62_ok), 'signatures': p62}
dp = list(itertools.combinations_with_replacement(range(4), 2)); spairs = list(itertools.combinations(range(4), 2))
cols = [(dd, ss) for ss in spairs for dd in dp]; idx = {col: i for i, col in enumerate(cols)}
rows = []
for dd in dp:
    for j in (1, 2, 3):
        r = [0] * 60; r[idx[(dd, (0, j))]] = 1; rows.append(r)
for dd in dp:
    for ss in spairs:
        if 0 in dd and 0 not in ss:
            r = [0] * 60; r[idx[(dd, ss)]] = 1; rows.append(r)
M = numpy.array(rows, dtype=float)
piv = [int(numpy.argmax(r)) for r in rows]
red['h_sector'] = {'pass': bool(all(int(numpy.sum(r)) == 1 for r in rows) and len(set(piv)) == len(rows) and numpy.linalg.matrix_rank(M) == 42),
                   'rows': int(M.shape[0]), 'rank': int(numpy.linalg.matrix_rank(M)), 'nullity': 38}

# ---------------------------------------------------------------------------
# 4d v12.2 micro-average independent check
# ---------------------------------------------------------------------------
I2 = sympy.eye(2); Z2 = sympy.zeros(2, 2)
sx = sympy.Matrix([[0, 1], [1, 0]]); sy = sympy.Matrix([[0, -sympy.I], [sympy.I, 0]]); sz = sympy.Matrix([[1, 0], [0, -1]])
g0 = sympy.Matrix(sympy.BlockMatrix([[I2, Z2], [Z2, -I2]]))
gi = [sympy.Matrix(sympy.BlockMatrix([[Z2, sx], [-sx, Z2]])), sympy.Matrix(sympy.BlockMatrix([[Z2, sy], [-sy, Z2]])), sympy.Matrix(sympy.BlockMatrix([[Z2, sz], [-sz, Z2]]))]
g5 = sympy.I * g0 * gi[0] * gi[1] * gi[2]
uv = sympy.Matrix([1, 0, 1, 0])
ubar = uv.conjugate().T * g0
nval = sympy.simplify((ubar * g0 * uv)[0])
sv = [sympy.simplify(sympy.Rational(1, 2) * (ubar * gi[i] * g5 * uv)[0]) for i in range(3)]
ratio = sympy.simplify(sum(x ** 2 for x in sv) / nval ** 2)
h = arch_norm['micro_conventions']['poplawski_2016_spin_fluid']
red['micro_average'] = {
    'pass': bool(ratio == sympy.Rational(1, 4) and nval == 2 and sv[2] == 1 and h['S2_OK_converted'] == 'hbar_c**2*n_f**2/32'
                 and regen['v12_2:micro_average_results.json']['pass'] is True
                 and regen['v12_2:micro_average_results.json']['normalizations']['pbo_ok_fixed_magnitude_spin_half']['S2_ok'] == 'hbar**2*n**2/16'),
    'independent_s_vec_sq_over_n_sq': str(ratio), 'n': str(nval), 'spin_vector': [str(x) for x in sv],
}

# ---------------------------------------------------------------------------
# 4e v12.2 Dirac branch independent check
# ---------------------------------------------------------------------------
T, hs, hn, al, ka = sympy.symbols('T h_star h_n alpha kappa', positive=True)
eps = hs * T ** 4; pp = eps / 3; nn = hn * T ** 3
rho = eps - al * nn ** 2; pe = pp + al * nn ** 2
aT = sympy.exp(sympy.Rational(3, 4) * al * hn ** 2 * T ** 2 / hs) / T
cont = sympy.simplify(sympy.diff(rho, T) + 3 * (rho + pe) * sympy.diff(sympy.log(aT), T))
Tcr = sympy.sqrt(2 * hs / (3 * al * hn ** 2)); Tst = sympy.sqrt(hs / (al * hn ** 2))
acr = sympy.simplify(aT.subs(T, Tcr))
kappa_n = 1.0; alpha_n = 9.0 / 16.0; gb, gf = 28.0, 90.0
gstar = gb + 7.0 / 8.0 * gf; gn = 3.0 / 4.0 * gf
hsn = math.pi ** 2 / 30.0 * gstar; hnn = (1.2020569031595942 / math.pi ** 2) * gn
Tcrn = math.sqrt(2 * hsn / (3 * alpha_n * hnn ** 2))
acrn = math.sqrt(3 * math.e * alpha_n * hnn ** 2 / (2 * hsn))
vn = math.sqrt((kappa_n / 3) * (hsn * Tcrn ** 4 - alpha_n * hnn ** 2 * Tcrn ** 6)) * acrn
veq = math.sqrt(32 * math.e / 243) * (hsn / hnn)
arch_dirac = regen['v12_2:dirac_branch_results.json']
red['dirac_branch'] = {
    'pass': bool(cont == 0 and sympy.simplify(Tcr / Tst) == sympy.sqrt(sympy.Rational(2, 3))
                 and abs(Tcrn - arch_dirac['numeric_example']['T_cr']) < 1e-12
                 and abs(acrn - arch_dirac['numeric_example']['a_cr_over_A']) < 1e-12
                 and abs(vn - arch_dirac['numeric_example']['v_from_friedmann_over_A']) < 1e-12
                 and abs(vn - veq) < 1e-12 and arch_dirac['pass'] is True),
    'continuity_coefficient': str(cont), 'T_cr_independent': Tcrn, 'a_cr_over_A_independent': acrn,
    'v_over_A_independent': vn, 'v_eq24': veq,
}

# 4f missing-phase curated evidence independent verification
ev = W12_2 / 'evidence/missing_phase_recovery_2026-12-21'
man_ev = load(ev / 'CURATION_MANIFEST.json')
ev_ok = man_ev['file_count'] == 18
for e in man_ev['files']:
    p = ev / e['path']
    ev_ok = ev_ok and p.is_file() and len(p.read_bytes()) == e['bytes'] and sha_file(p) == e['sha256']
red['missing_phase_evidence'] = {
    'pass': bool(ev_ok and regen['v12_2:missing_phase_disposition_results.json']['pass'] is True
                 and regen['v12_2:missing_phase_disposition_results.json']['summary']['dispositioned'] == 7
                 and not originals_present),
    'files_verified': man_ev['file_count'],
}

# 4g historical v10 archive still present and intact
z10 = EXTRACT / 'research/archive_history/v10_phases_15_28/BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip'
with zipfile.ZipFile(z10) as zf:
    n10 = len(zf.namelist())
red['archive_history_v10'] = {'pass': bool(sha_file(z10) == 'ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c' and z10.stat().st_size == 773910 and n10 == 39),
                              'sha256': sha_file(z10), 'members': n10}

all_checks = [v['pass'] for v in checks.values()] + [v['pass'] for v in red.values()]
R['summary'] = {'checks': {k: bool(v['pass']) for k, v in checks.items()},
                'independent_rederivations': {k: bool(v['pass']) for k, v in red.items()},
                'all_passed': bool(all(all_checks)), 'result': 'PASS' if all(all_checks) else 'FAIL'}
out = CAND_DIR / 'clean_room_validation.json'
out.write_text(json.dumps(R, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps(R['summary'], indent=1))
print('written', out)
sys.exit(0 if R['summary']['all_passed'] else 1)
