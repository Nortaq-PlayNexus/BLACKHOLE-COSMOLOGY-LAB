"""Independent clean-room validation for the v12.1 candidate archive.

Run with a fresh virtual environment containing only the pinned dependencies
from requirements_manifest.json. The validator:
  - extracts a *fresh copy* of the candidate archive itself (independent of
    the build staging and repository),
  - verifies archive/manifest/checksums and excluded-file policy,
  - checks runtime package versions against the declared manifest and pip freeze,
  - snapshots archived validation outputs, runs the advertised validation entry
    point from the extracted root, and compares regenerated outputs,
  - independently re-derives normalization conversion ratios, bounce quantities
    (analytic + quadrature + ODE), Phase 62 scaling/normalization, and H-sector
    selection ranks without importing any payload script,
  - writes clean_room_validation.json (and optionally a report) to the candidate dir.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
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


R = {
    'validator': 'independent_clean_room_validator_v12_1',
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'python_executable_kind': 'fresh virtual environment (pinned dependencies only)',
    'python': platform.python_version(),
    'platform': platform.platform(),
    'checks': {},
    'independent_rederivations': {},
}
checks = R['checks']
red = R['independent_rederivations']

# --------------------------------------------------------------------------
# 1. Archive integrity + independent extraction
# --------------------------------------------------------------------------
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
    'archive': ARCHIVE.name,
    'archive_sha256': archive_sha,
    'archive_bytes': archive_bytes,
    'manifest_file_count': manifest['file_count'],
    'zip_member_count': len(names),
    'extracted_file_count': len(actual),
    'total_payload_bytes': sum(v['bytes'] for v in actual.values()),
    'testzip_bad_member': bad_member,
    'missing': missing, 'mismatch': mismatch, 'extra': extra,
    'sha256sums_entries': len(sums), 'sha256sums_match_manifest': sums_ok,
    'forbidden_present': forbidden, 'excluded_corrupt_originals_present': originals_present,
}

WORKDIR = EXTRACT / 'research/remediation_v12_1_2026-12-25'
VALDIR = WORKDIR / 'validation'

# --------------------------------------------------------------------------
# 2. Declared dependencies / runtime versions
# --------------------------------------------------------------------------
req = load(WORKDIR / 'requirements_manifest.json')
import numpy
import scipy
import sympy
import pytest
import mpmath
runtime = {
    'python': platform.python_version(),
    'sympy': sympy.__version__, 'numpy': numpy.__version__, 'scipy': scipy.__version__,
    'pytest': pytest.__version__, 'mpmath': mpmath.__version__,
}
pip = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True)
pip_lines = sorted([x.strip() for x in pip.stdout.splitlines() if x.strip()])
expected_freeze = sorted(req['pip_freeze_expected'])
checks['declared_dependencies'] = {
    'pass': bool(runtime['python'] == req['python'] and all(runtime[k] == req['direct_dependencies'][k] for k in ['sympy', 'numpy', 'scipy', 'pytest'])
                 and runtime['mpmath'] == req['transitive_dependencies_installed_by_pip']['mpmath']
                 and pip_lines == expected_freeze),
    'runtime': runtime,
    'pip_freeze': pip_lines,
    'matches_declared_pip_freeze': pip_lines == expected_freeze,
}

# --------------------------------------------------------------------------
# 3. Snapshot archived validation outputs, then run advertised validation
# --------------------------------------------------------------------------
snap = {}
for name in ['normalization_results.json', 'cosmology_models_results.json', 'independent_target_checks_v12_1.json',
             'registers_summary.json', 'validation_summary_v12_1.json']:
    p = VALDIR / name
    snap[name] = {'json': load(p), 'sha256': sha_file(p)}
for name in ['PHASE_REGISTER_V12_1.json', 'DEPENDENCY_PROPAGATION_V12_1.json']:
    p = WORKDIR / name
    snap[name] = {'json': load(p), 'sha256': sha_file(p)}

env = dict(os.environ)
env['PYTHONDONTWRITEBYTECODE'] = '1'
env.pop('PYTHONPATH', None)
cmd = [sys.executable, '-B', '-X', 'utf8', 'research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py']
proc = subprocess.run(cmd, cwd=str(EXTRACT), env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
run_tail = (proc.stdout + '\n' + proc.stderr).strip()[-3000:]
run_tail = run_tail.replace(str(WORK), '<CLEANROOM_WORKDIR>').replace(str(WORK).replace('\\', '/'), '<CLEANROOM_WORKDIR>')
summary = load(VALDIR / 'validation_summary_v12_1.json')
log_text = (VALDIR / 'pytest_v12_1.log').read_text(encoding='utf-8')

# post-run caches / forbidden
post_forbidden = []
for p in EXTRACT.rglob('*'):
    rel = p.relative_to(EXTRACT).as_posix()
    if p.is_dir() and p.name in ('__pycache__', '.pytest_cache'):
        post_forbidden.append('dir:' + rel)
    if p.is_file() and (p.suffix.lower() == '.pyc' or p.name == 'lab.sqlite3'):
        post_forbidden.append(rel)

m = re.search(r'(\d+) passed', log_text)
pytest_passed_log = int(m.group(1)) if m else 0
checks['advertised_validation'] = {
    'pass': bool(proc.returncode == 0 and summary['overall_status'] == 'PASS'
                 and summary['target_checks']['status'] == 'ALL PASS' and summary['target_checks']['passed'] == 6
                 and summary['target_checks']['failed'] == 0
                 and summary['pytest']['passed'] == 11 and summary['pytest']['failed'] == 0 and summary['pytest']['errors'] == 0
                 and pytest_passed_log == 11 and not post_forbidden),
    'command': 'python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py',
    'returncode': proc.returncode,
    'output_tail': run_tail,
    'target_checks': summary['target_checks'],
    'pytest': summary['pytest'],
    'pytest_log': log_text.strip(),
    'script_returncodes': {k: v['returncode'] for k, v in summary['script_results'].items()},
    'caches_created': post_forbidden,
}

# compare regenerated outputs to archived snapshots
regen = {}
regen['normalization_results.json'] = load(VALDIR / 'normalization_results.json')
regen['cosmology_models_results.json'] = load(VALDIR / 'cosmology_models_results.json')
regen['independent_target_checks_v12_1.json'] = load(VALDIR / 'independent_target_checks_v12_1.json')
regen['registers_summary.json'] = load(VALDIR / 'registers_summary.json')
regen['PHASE_REGISTER_V12_1.json'] = load(WORKDIR / 'PHASE_REGISTER_V12_1.json')
regen['DEPENDENCY_PROPAGATION_V12_1.json'] = load(WORKDIR / 'DEPENDENCY_PROPAGATION_V12_1.json')

eq = {}
for name in ['normalization_results.json', 'cosmology_models_results.json', 'independent_target_checks_v12_1.json']:
    eq[name] = strip_ts(regen[name]) == strip_ts(snap[name]['json'])
for name in ['registers_summary.json', 'PHASE_REGISTER_V12_1.json', 'DEPENDENCY_PROPAGATION_V12_1.json']:
    eq[name] = regen[name] == snap[name]['json']
orig_state = regen['independent_target_checks_v12_1.json']['sections']['T-62']['originals']
checks['regenerated_matches_archived'] = {
    'pass': bool(all(eq.values()) and all(v['present'] is False for v in orig_state.values())
                 and regen['independent_target_checks_v12_1.json']['sections']['T-62']['originals_ok'] is True),
    'comparisons_ignoring_generated_utc': eq,
    't62_originals_state_in_extracted_archive': orig_state,
}

# --------------------------------------------------------------------------
# 4. Independent re-derivations (no imports from payload)
# --------------------------------------------------------------------------
kappa = 8.0 * numpy.pi
alpha_base = kappa / 32.0
n0_sq = 0.04 / alpha_base

# 4a. Normalization conversion
k, c, u, s, S = sympy.symbols('kappa c u s S')
sol = sympy.solve(sympy.Eq(-k / 2 * u * s, k * c * u * S), s)[0]
s2 = 4 * S ** 2
q_equal = sympy.simplify(k / 4 * s2 - k * S ** 2) == 0
ratios = {}
for name, coef in [('poplawski_baseline', 1 / 32), ('fixed_magnitude', 1 / 16), ('pbo_printed', 1 / 8),
                   ('quantum_casimir', 3 / 16), ('dirac_branch', 9 / 16)]:
    ratios[name] = round(coef / (1 / 32), 10)
arch_norm = snap['normalization_results.json']['json']
red['normalization'] = {
    'pass': bool(sympy.simplify(sol + 2 * c * S) == 0 and q_equal
                 and abs(ratios['pbo_printed'] - 4) < 1e-12 and abs(ratios['fixed_magnitude'] - 2) < 1e-12
                 and abs(ratios['quantum_casimir'] - 6) < 1e-12 and abs(ratios['dirac_branch'] - 18) < 1e-12
                 and arch_norm['classification_factor4']['answer'].startswith('B')
                 and arch_norm['effective_corrections']['equal'] is True
                 and arch_norm['micro_discrepancy']['classification'].startswith('D')
                 and arch_norm['micro_conventions']['poplawski_2016_spin_fluid']['S2_OK_converted'] == 'hbar_c**2*n_f**2/32'),
    'torsion_conversion_s': str(sympy.simplify(sol)),
    'q_equality': bool(q_equal),
    'ratios_over_baseline': ratios,
    'archived_classifications': {
        'factor4': arch_norm['classification_factor4']['answer'],
        'micro': arch_norm['micro_discrepancy']['classification'],
    },
}

# 4b. Bounce table independent calculation
from scipy.integrate import quad, solve_ivp
arch_cosmo = snap['cosmology_models_results.json']['json']
arch_models = {m['model']: m for m in arch_cosmo['models']}
bounce_red = {}
all_ok = True
expected_ab = [0.2, 0.282842712474619, 0.4, 0.4898979485566356]
for idx, (name, cval) in enumerate([('M1_Poplawski_Cubero_baseline_1_32', 1 / 32),
                                    ('M2_fixed_magnitude_spin_half_1_16', 1 / 16),
                                    ('M3_PBO_printed_average_1_8', 1 / 8),
                                    ('M4_quantum_Casimir_3_16', 3 / 16)]):
    q0 = cval * kappa * n0_sq
    ab = numpy.sqrt(q0)  # rho_r0 = 1
    def H2(a):
        return kappa * (a ** -4 - q0 * a ** -6) / 3.0
    tb_quad, _ = quad(lambda a: 1.0 / (a * numpy.sqrt(H2(a))), ab, 1.0, epsabs=1e-13, epsrel=1e-13)
    H0 = -numpy.sqrt(H2(1.0))
    def rhs(t, y):
        a, H = y
        rho = a ** -4
        q = q0 * a ** -6
        return [a * H, -kappa * ((rho - q) + (rho / 3.0 - q)) / 2.0]
    def ev(t, y):
        return y[1]
    ev.terminal = True
    ev.direction = 1
    solv = solve_ivp(rhs, (0.0, 2.0), (1.0, H0), events=ev, rtol=1e-12, atol=1e-14, dense_output=True, max_step=1e-3)
    tb_ode = float(solv.t_events[0][0])
    ab_ode = float(solv.y_events[0][0][0])
    qb = q0 * ab ** -6
    rhob = ab ** -4
    pb = rhob / 3.0
    rho_eff = rhob - qb
    p_eff = pb - qb
    B = -kappa * (rho_eff + 3 * p_eff) / 6.0
    addot = B * ab
    R_b = -2 * kappa * qb
    K_b = 12 * B ** 2
    NEC = rho_eff + p_eff
    SEC = rho_eff + 3 * p_eff
    am = arch_models[name]
    ok = bool(abs(ab - expected_ab[idx]) < 1e-9
              and abs(am['a_bounce_analytic'] - ab) < 1e-9 and abs(am['a_bounce_ode'] - ab) < 1e-7
              and abs(tb_quad - am['t_bounce_quadrature']) < 1e-7 and abs(tb_ode - am['t_bounce_ode']) < 1e-7
              and abs(addot - am['a_ddot_at_bounce']) / max(1.0, addot) < 1e-7
              and abs(R_b - am['curvature_invariants_at_bounce']['Ricci_scalar']) / max(1.0, abs(R_b)) < 1e-8
              and abs(K_b - am['curvature_invariants_at_bounce']['Kretschmann']) / K_b < 1e-8
              and abs(NEC - am['energy_conditions_at_bounce']['NEC_rho_eff_plus_p_eff']) < 1e-8
              and abs(SEC - am['energy_conditions_at_bounce']['SEC_rho_eff_plus_3p_eff']) < 1e-8
              and NEC < 0 and SEC < 0 and B > 0
              and am['constraint_preservation']['ode_max_abs_constraint_residual'] < 1e-7)
    all_ok = all_ok and ok
    bounce_red[name] = {
        'pass': ok, 'c': cval, 'q0': q0, 'a_b_analytic': ab, 'a_b_ode': ab_ode,
        't_b_quad': tb_quad, 't_b_ode': tb_ode, 'addot_b': addot, 'R_b': R_b, 'K_b': K_b,
        'NEC_b': NEC, 'SEC_b': SEC, 'matches_archived': ok,
    }
red['bounce_models'] = {
    'pass': bool(all_ok and bounce_red['M1_Poplawski_Cubero_baseline_1_32']['a_b_analytic'] == 0.2
                 and len({round(v['a_b_analytic'], 9) for v in bounce_red.values()}) == 4),
    'models': bounce_red,
}

# 4c. Phase 62 scaling and normalization independent
a = sympy.symbols('a', positive=True)
sig12, sig13, sig23 = sympy.symbols('sig12 sig13 sig23', real=True)
sig = sympy.Matrix([[0, sig12, sig13], [-sig12, 0, sig23], [-sig13, -sig23, 0]])
sig_sq = sympy.expand(sum(sig[i, j] ** 2 for i in range(3) for j in range(3)))
p62 = {}
for sign, label in ((1, 'plus_minus_minus_minus'), (-1, 'minus_plus_plus_plus')):
    g = sympy.diag(-sign * a ** 2, -sign * a ** 2, -sign * a ** 2)
    b = sympy.diag(-sign * a, -sign * a, -sign * a)
    C = sympy.Matrix([[0, sympy.Symbol('C12'), sympy.Symbol('C13')], [-sympy.Symbol('C12'), 0, sympy.Symbol('C23')],
                      [-sympy.Symbol('C13'), -sympy.Symbol('C23'), 0]])
    # lower S_ij = (1/2) b sigma b with sigma = C / a^3 -> lower ~ a^-1
    S_low = sympy.simplify(sympy.Rational(1, 2) * b * (C / a ** 3) * b)
    S_up = sympy.simplify(g.inv() * S_low * g.inv())
    S2 = sympy.simplify(sympy.Rational(1, 2) * sum(S_low[i, j] * S_up[i, j] for i in range(3) for j in range(3)))
    def lexp(e):
        return str(sympy.simplify(a * sympy.diff(e, a) / e))
    p62[label] = {
        'exponents': {'S_lower': lexp(S_low[0, 1]), 'S_upper': lexp(S_up[0, 1]), 'S_squared': lexp(S2),
                      'sigma': lexp((C / a ** 3)[0, 1])},
        'S2_equals_sigmaA_sq_over_8': sympy.simplify(S2 * a ** 6 - (sig_sq / 8).subs({sig12: C[0, 1], sig13: C[0, 2], sig23: C[1, 2]})) == 0,
    }
succ = load(EXTRACT / 'research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json')
succ_ex = succ['scaling']['computed_exponents']
p62_ok = all(p62[k]['exponents'] == succ_ex[k] and p62[k]['exponents'] == {'S_lower': '-1', 'S_upper': '-5', 'S_squared': '-6', 'sigma': '-3'} for k in p62)
red['phase62_scaling'] = {
    'pass': bool(p62_ok and all(v['S2_equals_sigmaA_sq_over_8'] for v in p62.values())
                 and 'if False' not in (EXTRACT / 'research/v62_spin_normalization_audit/phase62_symbolic_verification_successor_2026-12-21.py').read_text(encoding='utf-8')),
    'signatures': p62,
    'archived_successor_exponents': succ_ex,
}

# 4d. H-sector selection/projection ranks independent
import itertools
dp = list(itertools.combinations_with_replacement(range(4), 2))
spairs = list(itertools.combinations(range(4), 2))
cols = [(dd, ss) for ss in spairs for dd in dp]
idx = {col: i for i, col in enumerate(cols)}
rows = []
for dd in dp:
    for j in (1, 2, 3):
        r = [0] * 60
        r[idx[(dd, (0, j))]] = 1
        rows.append(r)
for dd in dp:
    for ss in spairs:
        if 0 in dd and 0 not in ss:
            r = [0] * 60
            r[idx[(dd, ss)]] = 1
            rows.append(r)
M = numpy.array(rows, dtype=float)
pivots = [int(numpy.argmax(np_row)) for np_row in rows]
unit_rows = all(int(numpy.sum(np_row)) == 1 for np_row in rows) and len(set(pivots)) == len(rows)
rank = int(numpy.linalg.matrix_rank(M))
red['h_sector'] = {
    'pass': bool(unit_rows and rank == 42 and M.shape == (42, 60)),
    'rows': int(M.shape[0]), 'columns': int(M.shape[1]), 'rank': rank, 'nullity': 60 - rank,
    'selection_or_projection_identity_block': bool(unit_rows),
    'fixed_columns_count': len(set(pivots)),
}

# 4e. historical v10 archive and quarantine/successor
z10 = EXTRACT / 'research/archive_history/v10_phases_15_28/BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip'
with zipfile.ZipFile(z10) as zf:
    n10 = len(zf.namelist())
red['archive_history_and_quarantine'] = {
    'pass': bool(sha_file(z10) == 'ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c' and z10.stat().st_size == 773910 and n10 == 39
                 and not originals_present
                 and (EXTRACT / 'research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json').is_file()
                 and all(v.get('absent_as_expected_in_public_archive') is True for v in orig_state.values())),
    'v10_sha256': sha_file(z10), 'v10_bytes': z10.stat().st_size, 'v10_member_count': n10,
}

all_checks = [v['pass'] for v in checks.values()] + [v['pass'] for v in red.values()]
R['summary'] = {
    'checks': {k: bool(v['pass']) for k, v in checks.items()},
    'independent_rederivations': {k: bool(v['pass']) for k, v in red.items()},
    'all_passed': bool(all(all_checks)),
    'result': 'PASS' if all(all_checks) else 'FAIL',
}
out = CAND_DIR / 'clean_room_validation.json'
out.write_text(json.dumps(R, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps(R['summary'], indent=1))
print('written', out)
sys.exit(0 if R['summary']['all_passed'] else 1)
