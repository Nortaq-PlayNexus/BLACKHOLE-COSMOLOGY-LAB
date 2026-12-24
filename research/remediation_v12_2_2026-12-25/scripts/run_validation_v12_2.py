"""Single advertised v12.2 validation entry point."""
from __future__ import annotations
import datetime
import json
import os
import platform
import re
import subprocess
import sys

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(WORK))
SCRIPTS = os.path.join(WORK, 'scripts')
VAL = os.path.join(WORK, 'validation')
LOG = os.path.join(VAL, 'pytest_v12_2.log')
SUMMARY = os.path.join(VAL, 'validation_summary_v12_2.json')
PYTEST_FILE = os.path.join(WORK, 'tests', 'test_v12_2_resolutions.py')

ENV = dict(os.environ)
ENV['PYTHONDONTWRITEBYTECODE'] = '1'
ENV.pop('PYTHONPATH', None)


def sanitize(text):
    out = text
    for root in (ROOT, WORK):
        s = str(root)
        out = out.replace(s, '<ARCHIVE_ROOT>').replace(s.replace('\\', '/'), '<ARCHIVE_ROOT>')
    return out


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')


def load(name):
    with open(os.path.join(VAL, name), encoding='utf-8') as fh:
        return json.load(fh)


names = ['micro_average_derivation.py', 'dirac_branch_closure.py', 'build_v12_2_registers.py', 'missing_phase_disposition.py']
script_results = {}
for name in names:
    p = run([sys.executable, '-B', '-X', 'utf8', os.path.join(SCRIPTS, name)], ROOT)
    script_results[name] = {'returncode': p.returncode, 'stdout_tail': sanitize(p.stdout.strip()[-1500:]),
                            'stderr_tail': sanitize(p.stderr.strip()[-1500:])}
    print('==', name, 'exit', p.returncode)
    if p.stderr.strip():
        print(p.stderr.strip()[-800:])

pp = run([sys.executable, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', PYTEST_FILE], ROOT)
pytest_output = sanitize((pp.stdout + pp.stderr).strip())
with open(LOG, 'w', encoding='utf-8', newline='\n') as fh:
    fh.write(pytest_output + '\n')
print('== pytest exit', pp.returncode)
print(pytest_output[-1200:])


def count(pattern, text):
    m = re.search(pattern, text)
    return int(m.group(1)) if m else 0


pytest_counts = {'passed': count(r'(\d+) passed', pytest_output), 'failed': count(r'(\d+) failed', pytest_output),
                 'errors': count(r'(\d+) error', pytest_output), 'skipped': count(r'(\d+) skipped', pytest_output),
                 'returncode': pp.returncode}
micro = load('micro_average_results.json')
dirac = load('dirac_branch_results.json')
missing = load('missing_phase_disposition_results.json')
reg = load('registers_v12_2_summary.json')

import numpy
import scipy
import sympy
try:
    import pytest as _pytest
    pytest_version = _pytest.__version__
except Exception:
    pytest_version = None

env_info = {'python': platform.python_version(), 'platform': platform.platform(),
            'sympy': sympy.__version__, 'numpy': numpy.__version__, 'scipy': scipy.__version__, 'pytest': pytest_version}

all_ok = (all(v['returncode'] == 0 for v in script_results.values()) and pp.returncode == 0
          and pytest_counts['failed'] == 0 and pytest_counts['errors'] == 0 and pytest_counts['passed'] > 0
          and micro.get('pass') is True and dirac.get('pass') is True and missing.get('pass') is True
          and reg['unresolved_disposition_counts'].get('RESOLVED') == 5
          and reg['unresolved_disposition_counts'].get('NOT_RESOLVED') == 4
          and reg['unresolved_disposition_counts'].get('RESOLVED_POLICY') == 1
          and reg['unresolved_disposition_counts'].get('EXTERNAL_NOT_PERFORMED') == 1
          and reg['unresolved_entries'] == 11 and reg['phase_rows'] == 85)

summary = {
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'artifact': 'v12_2_validation_summary',
    'command': 'python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py',
    'environment': env_info,
    'script_results': script_results,
    'resolution_checks': {
        'micro_average_pass': micro.get('pass'),
        'micro_resolution': micro['resolution']['resolved_classification'],
        'dirac_branch_pass': dirac.get('pass'),
        'dirac_T_cr': dirac['numeric_example']['T_cr'],
        'dirac_a_cr_over_A': dirac['numeric_example']['a_cr_over_A'],
        'dirac_v_over_A': dirac['numeric_example']['v_from_friedmann_over_A'],
        'dirac_p_eff_over_rho_eff_at_cr': dirac['numeric_example']['p_eff_over_rho_eff_at_cr'],
        'missing_phase_pass': missing.get('pass'),
        'missing_phase_dispositioned': missing['summary']['dispositioned'],
    },
    'registers': reg,
    'pytest': dict(pytest_counts, log='validation/pytest_v12_2.log'),
    'overall_status': 'PASS' if all_ok else 'FAIL',
}
with open(SUMMARY, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(summary, fh, indent=1, ensure_ascii=False)
print('written', SUMMARY)
print('OVERALL', summary['overall_status'], 'pytest', pytest_counts['passed'], 'passed', pytest_counts['failed'], 'failed')
sys.exit(0 if all_ok else 1)
