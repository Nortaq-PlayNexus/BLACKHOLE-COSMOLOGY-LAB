"""Independent clean-room validation for the v13 full-audit candidate archive.

Runs with the research clean-room Python (fresh venv, declared research profile).
Also invokes the application clean-room Python for the root/Phase-1 suite.
"""
from __future__ import annotations
import argparse, datetime, hashlib, itertools, json, math, os, platform, re, shutil, subprocess, sys, zipfile
from pathlib import Path
import numpy as np
import sympy as sp
from scipy.integrate import quad

ap = argparse.ArgumentParser()
ap.add_argument('--archive', required=True); ap.add_argument('--manifest', required=True); ap.add_argument('--sums', required=True)
ap.add_argument('--candidate-dir', required=True); ap.add_argument('--workdir', required=True); ap.add_argument('--app-python', required=True)
args = ap.parse_args()
ARCHIVE = Path(args.archive); MANIFEST_PATH = Path(args.manifest); SUMS_PATH = Path(args.sums)
CAND = Path(args.candidate_dir); WORK = Path(args.workdir); APP_PY = args.app_python
EXTRACT = WORK / 'independent_extract'


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024 * 1024), b''): h.update(c)
    return h.hexdigest()


def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def strip_vol(o):
    if isinstance(o, dict):
        return {k: strip_vol(v) for k, v in o.items() if k not in ('generated_utc', 'seconds', 'timeout')}
    if isinstance(o, list):
        return [strip_vol(v) for v in o]
    return o


def sanitize(text):
    for root in (WORK, EXTRACT):
        s = str(root)
        text = text.replace(s, '<CLEANROOM_WORKDIR>').replace(s.replace('\\', '/'), '<CLEANROOM_WORKDIR>')
    text = re.sub(r'[A-Za-z]:[\\/]{1,4}Users[\\/]{1,4}[^\\/\s"\']+[\\/]{1,4}AppData[\\/]{1,4}Local[\\/]{1,4}Temp[\\/]{1,4}opencode[^\s"\']*', '<CLEANROOM_ENV>/...', text)
    text = re.sub(r'[A-Za-z]:[\\/]{1,4}Users[\\/]{1,4}[^\\/\s"\']+', '<CLEANROOM_ENV>', text)
    return text


R = {'validator': 'independent_clean_room_validator_v13', 'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
     'python_executable_kind': 'fresh research virtual environment (declared research profile)', 'python': platform.python_version(), 'platform': platform.platform(),
     'checks': {}, 'independent_rederivations': {}}
C = R['checks']; D = R['independent_rederivations']

# 1. extraction + checksums
manifest = load(MANIFEST_PATH); expected = {e['path']: e for e in manifest['files']}
archive_sha = sha_file(ARCHIVE); archive_bytes = ARCHIVE.stat().st_size
if WORK.exists(): shutil.rmtree(WORK)
EXTRACT.mkdir(parents=True)
with zipfile.ZipFile(ARCHIVE) as zf:
    bad = zf.testzip(); names = zf.namelist()
    for n in names:
        assert '..' not in n.split('/') and not n.startswith('/') and '\\' not in n
        dest = EXTRACT / n; dest.parent.mkdir(parents=True, exist_ok=True); dest.write_bytes(zf.read(n))
actual = {}
for p in EXTRACT.rglob('*'):
    if p.is_file():
        rel = p.relative_to(EXTRACT).as_posix(); actual[rel] = {'bytes': p.stat().st_size, 'sha256': sha_file(p)}
sums = {}
for line in SUMS_PATH.read_text(encoding='utf-8').splitlines():
    if line.strip():
        d, path = line.split('  ', 1); sums[path] = d
missing = sorted(set(expected) - set(actual)); extra = sorted(set(actual) - set(expected))
mismatch = sorted(k for k in set(expected) & set(actual) if expected[k]['bytes'] != actual[k]['bytes'] or expected[k]['sha256'] != actual[k]['sha256'])
sums_ok = set(sums) == set(expected) and all(sums[k] == expected[k]['sha256'] for k in sums)
forbidden = [k for k in actual if '__pycache__' in k.split('/') or k.endswith('.pyc') or k.endswith('lab.sqlite3')]
originals_present = [k for k in actual if k in ('research/v62_spin_normalization_audit/phase62_symbolic_results.json', 'research/v62_spin_normalization_audit/phase62_symbolic_verification.py')]
C['archive_integrity_and_extraction'] = {
    'pass': bool(archive_sha == manifest['archive_sha256'] and archive_bytes == manifest['archive_bytes'] and bad is None
                 and len(names) == len(actual) == len(expected) == manifest['file_count'] and not missing and not extra and not mismatch
                 and sums_ok and not forbidden and not originals_present),
    'archive': ARCHIVE.name, 'archive_sha256': archive_sha, 'archive_bytes': archive_bytes, 'testzip_bad_member': bad,
    'manifest_file_count': manifest['file_count'], 'zip_member_count': len(names), 'extracted_file_count': len(actual),
    'total_payload_bytes': sum(v['bytes'] for v in actual.values()), 'missing': missing, 'mismatch': mismatch, 'extra': extra,
    'sha256sums_entries': len(sums), 'sha256sums_match_manifest': sums_ok, 'forbidden_present': forbidden,
    'excluded_corrupt_originals_present': originals_present,
}

W13 = EXTRACT / 'research/full_phase_audit_2026-12-25'; V13 = W13 / 'validation'
W122 = EXTRACT / 'research/remediation_v12_2_2026-12-25'; V122 = W122 / 'validation'
W121 = EXTRACT / 'research/remediation_v12_1_2026-12-25'; V121 = W121 / 'validation'

# 2. dependencies research profile
req = load(W13 / 'requirements_manifest.json')
import sympy, pytest, mpmath, scipy
runtime = {'python': platform.python_version(), 'sympy': sympy.__version__, 'numpy': np.__version__, 'scipy': scipy.__version__, 'pytest': pytest.__version__, 'mpmath': mpmath.__version__}
pip = subprocess.run([sys.executable, '-m', 'pip', 'freeze'], capture_output=True, text=True)
pip_lines = sorted(x.strip() for x in pip.stdout.splitlines() if x.strip())
reqp = req['research_profile']
C['research_dependencies'] = {
    'pass': bool(runtime['python'] == reqp['python'] and all(runtime[k] == reqp['direct_dependencies'][k] for k in ['sympy', 'numpy', 'scipy', 'pytest'])
                 and not (runtime['sympy'] == req['application_profile']['direct_dependencies']['sympy']) and pip_lines == sorted(reqp['pip_freeze_expected'])),
    'runtime': runtime, 'pip_freeze': pip_lines, 'pip_freeze_exact_match': pip_lines == sorted(reqp['pip_freeze_expected']),
}

# 3. snapshot archived v13/v12.2/v12.1 outputs
snap = {}
for label, root, vdir in [('v13', W13, V13), ('v122', W122, V122), ('v121', W121, V121)]:
    for p in list(root.rglob('*.json')):
        rel = p.relative_to(root).as_posix()
        if rel.startswith('baseline/') or rel.startswith('evidence/'):
            continue
        if rel.startswith('validation/') or '/' not in rel:
            snap[label + ':' + rel] = {'json': load(p), 'sha256': sha_file(p)}
print('snapshot json count', len(snap))

env = dict(os.environ); env['PYTHONDONTWRITEBYTECODE'] = '1'; env.pop('PYTHONPATH', None)

def run(cmd, cwd, timeout=600):
    p = subprocess.run(cmd, cwd=str(cwd), env=env, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
    return p

p13 = run([sys.executable, '-B', '-X', 'utf8', 'research/full_phase_audit_2026-12-25/scripts/run_full_audit.py'], EXTRACT, timeout=900)
s13 = load(V13 / 'validation_summary_v13.json')
log13 = (V13 / 'pytest_full_audit.log').read_text(encoding='utf-8') if (V13 / 'pytest_full_audit.log').is_file() else ''
C['v13_advertised_validation'] = {
    'pass': bool(p13.returncode == 0 and s13['overall_status'] == 'PASS' and s13['pytest']['passed'] == 12 and s13['pytest']['failed'] == 0
                 and s13['math_audit']['status'] == 'ALL PASS' and s13['phase_register']['rows'] == 104
                 and s13['defect_counts']['remaining_actionable'] == 0 and '12 passed' in log13),
    'returncode': p13.returncode, 'output_tail': sanitize((p13.stdout + '\n' + p13.stderr).strip()[-2500:]),
    'pytest': s13['pytest'], 'pytest_log': log13.strip(), 'summary': {k: s13[k] for k in ['overall_status', 'phase_register', 'math_audit', 'legacy_reconstructed', 'defect_counts', 'pytest']},
}
p122 = run([sys.executable, '-B', '-X', 'utf8', 'research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py'], EXTRACT)
s122 = load(V122 / 'validation_summary_v12_2.json')
C['v12_2_carried_validation'] = {'pass': bool(p122.returncode == 0 and s122['overall_status'] == 'PASS' and s122['pytest']['passed'] == 12 and s122['pytest']['failed'] == 0),
                                 'returncode': p122.returncode, 'pytest': s122['pytest'], 'output_tail': sanitize((p122.stdout + p122.stderr).strip()[-1200:])}
p121 = run([sys.executable, '-B', '-X', 'utf8', 'research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py'], EXTRACT)
s121 = load(V121 / 'validation_summary_v12_1.json')
C['v12_1_carried_validation'] = {'pass': bool(p121.returncode == 0 and s121['overall_status'] == 'PASS' and s121['target_checks']['passed'] == 6 and s121['target_checks']['failed'] == 0 and s121['pytest']['passed'] == 11 and s121['pytest']['failed'] == 0),
                                 'returncode': p121.returncode, 'target_checks': s121['target_checks'], 'pytest': s121['pytest'], 'output_tail': sanitize((p121.stdout + p121.stderr).strip()[-1200:])}

# 4. root / Phase-1 application tests in app clean-room env (no database initially in extracted tree)
db_initial = (EXTRACT / 'data/database/lab.sqlite3').exists()
app_ver = subprocess.run([APP_PY, '-B', '-X', 'utf8', '-c', 'import sys,numpy,scipy,sympy,pytest,matplotlib,PySide6,pyqtgraph; print("|".join([sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,pytest.__version__,matplotlib.__version__,PySide6.__version__,pyqtgraph.__version__]))'], capture_output=True, text=True)
ap = run([APP_PY, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'tests'], EXTRACT, timeout=600)
root_log = sanitize((ap.stdout + ap.stderr).strip())
C['root_tests_app_env'] = {
    'pass': bool(ap.returncode == 0 and '24 passed' in root_log and not db_initial),
    'returncode': ap.returncode, 'app_profile_versions': app_ver.stdout.strip(), 'output_tail': root_log[-2500:],
    'database_present_before_root_tests': db_initial,
    'database_created_by_root_tests_in_extracted_copy': (EXTRACT / 'data/database/lab.sqlite3').exists(),
    'note': 'Application tests use tmp_path for explicit DB tests; constructing MainWindow seeds default library at data/database/lab.sqlite3 inside the temporary extracted copy. This is expected app runtime behavior in the isolated copy only; original repository DB was not touched by clean-room runs.',
}

# 5. compare regenerated outputs to archived snapshots
regen = {}
for label, root, vdir in [('v13', W13, V13), ('v122', W122, V122), ('v121', W121, V121)]:
    for p in list(root.rglob('*.json')):
        rel = p.relative_to(root).as_posix()
        if rel.startswith('baseline/') or rel.startswith('evidence/'):
            continue
        if rel.startswith('validation/') or '/' not in rel:
            regen[label + ':' + rel] = load(p)
eq = {}
for k in snap:
    if k not in regen:
        eq[k] = False; continue
    a, b = strip_vol(snap[k]['json']), strip_vol(regen[k])
    if k.endswith('validation_summary_v13.json') or k.endswith('validation_summary_v12_2.json') or k.endswith('validation_summary_v12_1.json'):
        for c in ('pytest', 'script_results', 'environment'):
            a.pop(c, None); b.pop(c, None)
    eq[k] = a == b
C['regenerated_matches_archived'] = {'pass': bool(all(eq.values())), 'comparisons': eq,
                                     'differences': [k for k, v in eq.items() if not v]}

# 6. caches / workspace local paths
post_bad = []
for p in EXTRACT.rglob('*'):
    rel = p.relative_to(EXTRACT).as_posix()
    if p.is_dir() and p.name in ('__pycache__', '.pytest_cache'): post_bad.append('dir:' + rel)
    if p.is_file() and p.suffix.lower() == '.pyc': post_bad.append(rel)
    if p.is_file() and p.name == 'lab.sqlite3' and not (rel == 'data/database/lab.sqlite3' and not db_initial):
        post_bad.append(rel)
pat = re.compile(r'[A-Za-z]:[\\/]{1,2}Users[\\/]')
ws_hits = []
for p in W13.rglob('*'):
    if p.is_file() and p.suffix.lower() in {'.md', '.py', '.json', '.txt', '.csv'}:
        t = p.read_text(encoding='utf-8', errors='replace')
        if pat.search(t): ws_hits.append(p.relative_to(W13).as_posix())
hist_hits = 0
for base in [EXTRACT / 'research']:
    for p in base.rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.md', '.py', '.json', '.csv', '.txt'} and p.stat().st_size < 3_000_000:
            if 'full_phase_audit' in p.parts: continue
            if pat.search(p.read_text(encoding='utf-8', errors='replace')): hist_hits += 1
C['clean_tree_and_path_hygiene'] = {
    'pass': bool(not post_bad and not ws_hits),
    'caches_or_forbidden_after_runs': post_bad, 'v13_workspace_local_path_files': ws_hits,
    'historical_phase_files_with_local_path_text': hist_hits,
    'note': 'Historical phase originals preserved byte-identically carry documented local-path text (D-010); v13 harness/workspace is path-free and never depends on them.',
}

# 7. independent re-derivations (no payload imports)
k, c, u, s, S = sp.symbols('kappa c u s S')
sol = sp.solve(sp.Eq(-k / 2 * u * s, k * c * u * S), s)[0]
I2 = sp.eye(2); Z2 = sp.zeros(2, 2); sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
g0 = sp.Matrix(sp.BlockMatrix([[I2, Z2], [Z2, -I2]]))
gi = [sp.Matrix(sp.BlockMatrix([[Z2, sx], [-sx, Z2]])), sp.Matrix(sp.BlockMatrix([[Z2, sy], [-sy, Z2]])), sp.Matrix(sp.BlockMatrix([[Z2, sz], [-sz, Z2]]))]
g5 = sp.I * g0 * gi[0] * gi[1] * gi[2]; uv = sp.Matrix([1, 0, 1, 0]); ub = uv.conjugate().T * g0
nv = sp.simplify((ub * g0 * uv)[0]); sv = [sp.simplify(sp.Rational(1, 2) * (ub * gi[i] * g5 * uv)[0]) for i in range(3)]
ratio = sp.simplify(sum(x ** 2 for x in sv) / nv ** 2)
D['normalization_and_dirac'] = {'pass': bool(sp.simplify(sol + 2 * c * S) == 0 and sp.simplify(k / 4 * 4 * S ** 2 - k * S ** 2) == 0 and ratio == sp.Rational(1, 4) and nv == 2),
                                'conversion_s': str(sp.simplify(sol)), 'dirac_s_vec_sq_over_n_sq': str(ratio)}
# H-sector
dp = list(itertools.combinations_with_replacement(range(4), 2)); spairs = list(itertools.combinations(range(4), 2))
cols = [(dd, ss) for ss in spairs for dd in dp]; idx = {col: i for i, col in enumerate(cols)}
rows = []
for dd in dp:
    for j in (1, 2, 3):
        r = [0] * 60; r[idx[(dd, (0, j))]] = 1; rows.append(r)
M30 = np.array(rows, float)
for dd in dp:
    for ss in spairs:
        if 0 in dd and 0 not in ss:
            r = [0] * 60; r[idx[(dd, ss)]] = 1; rows.append(r)
M42 = np.array(rows, float)
D['h_sector'] = {'pass': bool(M30.shape == (30, 60) and np.linalg.matrix_rank(M30) == 30 and M42.shape == (42, 60) and np.linalg.matrix_rank(M42) == 42 and len({int(np.argmax(r)) for r in M42}) == 42),
                 'rank30': int(np.linalg.matrix_rank(M30)), 'rank42': int(np.linalg.matrix_rank(M42))}
# bounce M1/M4 and Dirac branch
kappa = 8 * math.pi; n0sq = 0.04 / (kappa / 32.0)
bs = {}
for name, cval in [('M1', 1 / 32), ('M4', 3 / 16)]:
    q0 = cval * kappa * n0sq; ab = math.sqrt(q0); H2 = lambda a_: kappa * (a_ ** -4 - q0 * a_ ** -6) / 3.0
    tb, _ = quad(lambda a_: 1.0 / (a_ * math.sqrt(H2(a_))), ab, 1.0, epsabs=1e-13, epsrel=1e-13)
    qb = q0 * ab ** -6; rhob = ab ** -4; B = -kappa * ((rhob - qb) + 3 * (rhob / 3 - qb)) / 6.0
    bs[name] = {'a_b': ab, 't_b': tb, 'a_ddot': B * ab, 'NEC': -2 * rhob / 3, 'SEC': -2 * rhob}
arch_cosmo = regen.get('v121:validation/cosmology_models_results.json')
arch_ok = False
if arch_cosmo:
    am = {m['model']: m for m in arch_cosmo['models']}
    arch_ok = (abs(am['M1_Poplawski_Cubero_baseline_1_32']['a_bounce_analytic'] - bs['M1']['a_b']) < 1e-12 and abs(am['M1_Poplawski_Cubero_baseline_1_32']['t_bounce_quadrature'] - bs['M1']['t_b']) < 1e-7
               and abs(am['M4_quantum_Casimir_3_16']['a_bounce_analytic'] - bs['M4']['a_b']) < 1e-12 and abs(am['M4_quantum_Casimir_3_16']['a_ddot_at_bounce'] - bs['M4']['a_ddot']) < 1e-5)
    arch_ok = bool(arch_ok and bs['M1']['NEC'] < 0 and bs['M1']['SEC'] < 0 and bs['M4']['NEC'] < 0)
D['bounce_models'] = {'pass': bool(arch_ok), 'models': bs}
# Dirac branch
kn = 1.0; an = 9 / 16; gs = 28 + 7 / 8 * 90; gn = 3 / 4 * 90; hsn = math.pi ** 2 / 30 * gs; hnn = (1.2020569031595942 / math.pi ** 2) * gn
Tcr = math.sqrt(2 * hsn / (3 * an * hnn ** 2)); acr = math.sqrt(3 * math.e * an * hnn ** 2 / (2 * hsn))
vn = math.sqrt((kn / 3) * (hsn * Tcr ** 4 - an * hnn ** 2 * Tcr ** 6)) * acr; veq = math.sqrt(32 * math.e / 243) * (hsn / hnn)
arch_dirac = regen.get('v122:validation/dirac_branch_results.json')
D['dirac_branch'] = {'pass': bool(abs(Tcr - arch_dirac['numeric_example']['T_cr']) < 1e-12 and abs(acr - arch_dirac['numeric_example']['a_cr_over_A']) < 1e-12 and abs(vn - veq) < 1e-12),
                     'T_cr': Tcr, 'a_cr_over_A': acr, 'v_over_A': vn}
# phase 49A correction + counts
reg = load(W13 / 'COMPLETE_PHASE_REGISTER.json'); rows49 = {r['phase_identifier']: r for r in reg['rows']}
ev = (W13 / 'reconstructed' / 'phase49a_primary_evidence.md').read_text(encoding='utf-8')
defects = load(V13 / 'DEFECT_AND_REPAIR_REGISTER.json')
D['phase_register_and_49a'] = {'pass': bool(len(reg['rows']) == 104 and rows49['49A']['final_disposition'] == 'NOT_COMPLETED' and 'cannot honestly complete Phase 49' in ev
                                                and '528e134f96966f50a47fdda508e998e2ec6206bfce07e8c0ee73a1cb6d1be0b8' in ev
                                                and defects['counts']['total_discovered'] == 24 and defects['counts']['repaired'] == 20 and defects['counts']['remaining_actionable'] == 0),
                                       'phase_rows': len(reg['rows']), '49A_disposition': rows49['49A']['final_disposition'], 'defect_counts': defects['counts']}

all_checks = [v['pass'] for v in C.values()] + [v['pass'] for v in D.values()]
R['summary'] = {'checks': {k: bool(v['pass']) for k, v in C.items()}, 'independent_rederivations': {k: bool(v['pass']) for k, v in D.items()},
                'all_passed': bool(all(all_checks)), 'result': 'PASS' if all(all_checks) else 'FAIL'}
out = CAND / 'clean_room_validation.json'
out.write_text(json.dumps(R, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps(R['summary'], indent=1)); print('written', out)
sys.exit(0 if R['summary']['all_passed'] else 1)
