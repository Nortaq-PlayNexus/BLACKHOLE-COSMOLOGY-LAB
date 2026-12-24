"""Single advertised v12.1 validation entry point.

Runs, from the extracted archive (or repository) root using the current Python
interpreter only:
  1. normalization_audit.py
  2. cosmology_models_v12_1.py
  3. independent_target_checks_v12_1.py
  4. build_v12_1_registers.py
  5. pytest on tests/test_v12_1_regressions.py
and writes validation/validation_summary_v12_1.json + validation/pytest_v12_1.log.

Exit code 0 iff all scripts exit 0 and pytest reports 0 failures.
"""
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
LOG = os.path.join(VAL, 'pytest_v12_1.log')
SUMMARY = os.path.join(VAL, 'validation_summary_v12_1.json')
PYTEST_FILE = os.path.join(WORK, 'tests', 'test_v12_1_regressions.py')

ENV = dict(os.environ)
ENV['PYTHONDONTWRITEBYTECODE'] = '1'
ENV.pop('PYTHONPATH', None)


def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return p


def sanitize(text):
    out = text
    for root in (ROOT, WORK):
        s = str(root)
        out = out.replace(s, '<ARCHIVE_ROOT>').replace(s.replace('\\', '/'), '<ARCHIVE_ROOT>')
    return out


def load(name):
    with open(os.path.join(VAL, name), encoding='utf-8') as fh:
        return json.load(fh)


script_names = [
    'normalization_audit.py',
    'cosmology_models_v12_1.py',
    'independent_target_checks_v12_1.py',
    'build_v12_1_registers.py',
]
script_results = {}
for name in script_names:
    path = os.path.join(SCRIPTS, name)
    p = run([sys.executable, '-B', '-X', 'utf8', path], ROOT)
    script_results[name] = {
        'returncode': p.returncode,
        'stdout_tail': sanitize(p.stdout.strip()[-1500:]),
        'stderr_tail': sanitize(p.stderr.strip()[-1500:]),
    }
    print('==', name, 'exit', p.returncode)
    if p.stdout.strip():
        print(p.stdout.strip()[-800:])
    if p.stderr.strip():
        print(p.stderr.strip()[-800:])

pytest_cmd = [sys.executable, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', PYTEST_FILE]
pp = run(pytest_cmd, ROOT)
pytest_output = sanitize((pp.stdout + pp.stderr).strip())
with open(LOG, 'w', encoding='utf-8', newline='\n') as fh:
    fh.write(pytest_output + '\n')
print('== pytest exit', pp.returncode)
print(pytest_output[-1200:])


def count(pattern, text):
    m = re.search(pattern, text)
    return int(m.group(1)) if m else 0


pytest_counts = {
    'passed': count(r'(\d+) passed', pytest_output),
    'failed': count(r'(\d+) failed', pytest_output),
    'errors': count(r'(\d+) error', pytest_output),
    'skipped': count(r'(\d+) skipped', pytest_output),
    'returncode': pp.returncode,
}

norm = load('normalization_results.json')
cosmo = load('cosmology_models_results.json')
targets = load('independent_target_checks_v12_1.json')
regsum = load('registers_summary.json')

import numpy
import scipy
import sympy
try:
    import pytest as _pytest
    pytest_version = _pytest.__version__
except Exception:
    pytest_version = None

env_info = {
    'python': platform.python_version(),
    'platform': platform.platform(),
    'sympy': sympy.__version__,
    'numpy': numpy.__version__,
    'scipy': scipy.__version__,
    'pytest': pytest_version,
}

all_ok = (
    all(v['returncode'] == 0 for v in script_results.values())
    and pp.returncode == 0
    and pytest_counts['failed'] == 0
    and pytest_counts['errors'] == 0
    and pytest_counts['passed'] > 0
    and targets['summary']['status'] == 'ALL PASS'
    and targets['summary']['passed'] == targets['summary']['total'] == 6
    and norm.get('classification_factor4', {}).get('answer', '').startswith('B')
    and len(cosmo.get('models', [])) == 4
)

summary = {
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'artifact': 'v12_1_validation_summary',
    'command': 'python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py',
    'environment': env_info,
    'script_results': script_results,
    'target_checks': {
        'total': targets['summary']['total'],
        'passed': targets['summary']['passed'],
        'failed': targets['summary']['failed'],
        'status': targets['summary']['status'],
        'results': targets['summary']['results'],
    },
    'normalization': {
        'factor4_classification': norm['classification_factor4']['answer'],
        'torsion_relation': norm['torsion_conversion']['with_c_equals_1'],
        'q_equality': norm['effective_corrections']['equal'],
        'alpha_over_baseline': {k: v.get('alpha_over_baseline') for k, v in norm['micro_conventions'].items()},
        'micro_discrepancy_classification': norm['micro_discrepancy']['classification'],
    },
    'cosmology_models': [
        {
            'model': m['model'],
            'c': m['coefficient_c_q_over_kappa_hbarc2_n2'],
            'q0': m['benchmark_parameters']['q0'],
            'a_bounce': m['a_bounce_analytic'],
            't_bounce': m['t_bounce_quadrature'],
            'a_ddot_bounce': m['a_ddot_at_bounce'],
            'NEC_at_bounce': m['energy_conditions_at_bounce']['NEC_rho_eff_plus_p_eff'],
            'SEC_at_bounce': m['energy_conditions_at_bounce']['SEC_rho_eff_plus_3p_eff'],
            'constraint_residual_max': m['constraint_preservation']['ode_max_abs_constraint_residual'],
        }
        for m in cosmo['models']
    ],
    'dirac_branch': {
        'residual_equals_6H_qD': cosmo['dirac_branch']['residual_equals_6H_qD'],
        'verdict': cosmo['dirac_branch']['verdict'],
    },
    'registers': regsum,
    'pytest': dict(pytest_counts, log='validation/pytest_v12_1.log', command='python -B -X utf8 -m pytest -q -p no:cacheprovider research/remediation_v12_1_2026-12-25/tests/test_v12_1_regressions.py'),
    'overall_status': 'PASS' if all_ok else 'FAIL',
}
with open(SUMMARY, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(summary, fh, indent=1, ensure_ascii=False)
print('written', SUMMARY)
print('OVERALL', summary['overall_status'], 'targets', targets['summary']['passed'], '/', targets['summary']['total'],
      'pytest', pytest_counts['passed'], 'passed', pytest_counts['failed'], 'failed')
sys.exit(0 if all_ok else 1)
