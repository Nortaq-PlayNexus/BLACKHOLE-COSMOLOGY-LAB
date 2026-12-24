"""Single advertised v13 full-phase audit validation entry point."""
from __future__ import annotations
import datetime, json, os, platform, re, subprocess, sys, time

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(WORK))
SCRIPTS = os.path.join(WORK, 'scripts')
VAL = os.path.join(WORK, 'validation')
LOG = os.path.join(VAL, 'pytest_full_audit.log')
SUMMARY = os.path.join(VAL, 'validation_summary_v13.json')
PYTEST_FILE = os.path.join(WORK, 'tests', 'test_full_audit.py')

ENV = dict(os.environ)
ENV['PYTHONDONTWRITEBYTECODE'] = '1'
ENV.pop('PYTHONPATH', None)


def sanitize(text):
    out = text or ''
    for root in (ROOT, WORK):
        s = str(root)
        out = out.replace(s, '<ARCHIVE_ROOT>').replace(s.replace('\\', '/'), '<ARCHIVE_ROOT>')
    return out


def run(cmd, cwd, timeout=900):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
        return {'returncode': p.returncode, 'seconds': round(time.time() - t0, 2), 'stdout_tail': sanitize(p.stdout[-1800:]), 'stderr_tail': sanitize(p.stderr[-1800:]), 'timeout': False}
    except subprocess.TimeoutExpired:
        return {'returncode': None, 'seconds': round(time.time() - t0, 2), 'stdout_tail': '', 'stderr_tail': 'TIMEOUT', 'timeout': True}


results = {}
for name in ['audit_phase_artifacts.py', 'independent_math_audit.py', 'reconstructed_legacy_validation.py',
             'build_defect_register.py', 'build_complete_phase_register.py', 'build_audit_reports.py']:
    r = run([sys.executable, '-B', '-X', 'utf8', os.path.join(SCRIPTS, name)], ROOT)
    results[name] = r
    print('==', name, 'exit', r['returncode'], 'sec', r['seconds'])
    if r['stderr_tail']:
        print(r['stderr_tail'][-600:])

p = run([sys.executable, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', PYTEST_FILE], ROOT, timeout=300)
pytest_output = sanitize((p['stdout_tail'] or '') + '')
# capture full pytest output separately (tail may be truncated)
try:
    pp = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', PYTEST_FILE],
                        cwd=ROOT, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300)
    pytest_output = sanitize((pp.stdout + pp.stderr).strip())
    prc = pp.returncode
except Exception as e:
    pytest_output = sanitize(str(e)); prc = 1
open(LOG, 'w', encoding='utf-8', newline='\n').write(pytest_output + '\n')
print('== pytest exit', prc)
print(pytest_output[-1200:])


def cnt(pat, text):
    m = re.search(pat, text)
    return int(m.group(1)) if m else 0


pyt = {'passed': cnt(r'(\d+) passed', pytest_output), 'failed': cnt(r'(\d+) failed', pytest_output),
       'errors': cnt(r'(\d+) error', pytest_output), 'skipped': cnt(r'(\d+) skipped', pytest_output), 'returncode': prc}
reg = json.load(open(os.path.join(WORK, 'COMPLETE_PHASE_REGISTER.json'), encoding='utf-8'))
mathr = json.load(open(os.path.join(VAL, 'INDEPENDENT_MATH_AUDIT.json'), encoding='utf-8'))
legacy = json.load(open(os.path.join(VAL, 'RECONSTRUCTED_LEGACY_VALIDATION.json'), encoding='utf-8'))
defects = json.load(open(os.path.join(VAL, 'DEFECT_AND_REPAIR_REGISTER.json'), encoding='utf-8'))
check = json.load(open(os.path.join(VAL, 'FINAL_ZERO_ISSUE_CHECKLIST.json'), encoding='utf-8'))
all_ok = (all(v['returncode'] == 0 for v in results.values()) and prc == 0 and pyt['failed'] == 0 and pyt['errors'] == 0 and pyt['passed'] >= 12
          and mathr['summary']['status'] == 'ALL PASS' and legacy['summary']['passed'] == 6 and legacy['summary']['failed'] == 0
          and reg['canonical_phase_count'] == 104 and defects['counts']['remaining_actionable'] == 0
          and all(v['status'] == 'PASS' for v in check['criteria'].values()))
summary = {
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'artifact': 'v13_full_audit_validation_summary',
    'command': 'python -B -X utf8 research/full_phase_audit_2026-12-25/scripts/run_full_audit.py',
    'environment': {'python': platform.python_version(), 'platform': platform.platform()},
    'script_results': {k: {'returncode': v['returncode'], 'seconds': v['seconds'], 'timeout': v['timeout']} for k, v in results.items()},
    'phase_register': {'rows': reg['canonical_phase_count'], 'disposition_counts': reg['disposition_counts']},
    'math_audit': mathr['summary'], 'legacy_reconstructed': legacy['summary'], 'defect_counts': defects['counts'],
    'pytest': dict(pyt, log='validation/pytest_full_audit.log'),
    'overall_status': 'PASS' if all_ok else 'FAIL',
}
open(SUMMARY, 'w', encoding='utf-8', newline='\n').write(json.dumps(summary, indent=1, ensure_ascii=False) + '\n')
print('OVERALL', summary['overall_status'], 'pytest', pyt['passed'], 'passed', pyt['failed'], 'failed')
sys.exit(0 if all_ok else 1)
