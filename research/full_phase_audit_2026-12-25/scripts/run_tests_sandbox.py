"""Run root and phase tests in a sandbox copy of the repository."""
from __future__ import annotations
import json, os, shutil, subprocess, sys, tempfile, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SANDBOX = Path(tempfile.gettempdir()) / 'v13_audit_sandbox'
COP = SANDBOX / 'repo'
if SANDBOX.exists():
    shutil.rmtree(SANDBOX)
SANDBOX.mkdir(parents=True)

def ignore(dirpath, names):
    out = set()
    for n in names:
        if n in ('.git', '.venv', '.venv-phase13', '__pycache__', '.pytest_cache'):
            out.add(n)
    return out

shutil.copytree(REPO, COP, ignore=ignore)
# remove audit workspace from sandbox copy to avoid recursion/perf (not needed for tests)
aw = COP / 'research' / 'full_phase_audit_2026-12-25'
if aw.exists():
    shutil.rmtree(aw)
print('sandbox copied', sum(1 for _ in COP.rglob('*')))

ENV = dict(os.environ)
ENV['PYTHONDONTWRITEBYTECODE'] = '1'
ENV.pop('PYTHONPATH', None)

def run(cmd, timeout=300):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=str(COP), env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout)
        return {'returncode': p.returncode, 'seconds': round(time.time()-t0, 2), 'stdout_tail': p.stdout[-2500:], 'stderr_tail': p.stderr[-1500:], 'timeout': False}
    except subprocess.TimeoutExpired as e:
        return {'returncode': None, 'seconds': round(time.time()-t0, 2), 'stdout_tail': (e.stdout or '')[-1500:] if isinstance(e.stdout, str) else '', 'stderr_tail': 'TIMEOUT', 'timeout': True}

results = {}
# root suite
results['root_tests'] = run([sys.executable, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'tests'], timeout=300)
print('root', results['root_tests']['returncode'], results['root_tests']['stdout_tail'][-300:])

phase_tests = [
    ('v3', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v3/tests']),
    ('v4', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v4/tests']),
    ('v5', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v5/tests']),
    ('v6', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v6/tests']),
    ('v7', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v7/tests']),
    ('v8', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v8/tests']),
    ('v9', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v9/tests']),
    ('v10', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v10/tests']),
    ('v11', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v11/tests']),
    ('v12', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v12/tests']),
    ('v13', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v13/tests']),
    ('v14c', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v14c/tests']),
    ('v14d', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v14d/tests']),
    ('v15', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/v15/tests']),
    ('v12_1', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/remediation_v12_1_2026-12-25/tests']),
    ('v12_2', ['-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'research/remediation_v12_2_2026-12-25/tests']),
]
for label, args in phase_tests:
    results['pytest_' + label] = run([sys.executable, '-B', '-X', 'utf8', *args], timeout=300)
    print(label, results['pytest_' + label]['returncode'], results['pytest_' + label]['stdout_tail'].strip().splitlines()[-1] if results['pytest_' + label]['stdout_tail'].strip() else results['pytest_' + label]['stderr_tail'][-120:])

# v14d test files explicitly (non test_ prefix)
for fn in ['averaging_tests.py', 'bounce_causal_boundary_tests.py', 'nonzero_spin_tests.py']:
    p = f'research/v14d/tests/{fn}'
    if (COP / p).exists():
        results['pytest_v14d_' + fn.replace('.py', '')] = run([sys.executable, '-B', '-X', 'utf8', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', p], timeout=120)
        print(fn, results['pytest_v14d_' + fn.replace('.py', '')]['returncode'], results['pytest_v14d_' + fn.replace('.py', '')]['stdout_tail'][-150:])

out = REPO / 'research' / 'full_phase_audit_2026-12-25' / 'baseline' / 'TEST_RUNS_SANDBOX.json'
out.write_text(json.dumps({'results': results}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print('written', out)
