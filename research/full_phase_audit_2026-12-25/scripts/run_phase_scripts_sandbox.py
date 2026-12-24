"""Execute every canonical phase script in an isolated sandbox copy and record results."""
from __future__ import annotations
import hashlib, json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = REPO / 'research' / 'full_phase_audit_2026-12-25'
SANDBOX = Path(tempfile.gettempdir()) / 'v13_audit_sandbox_scripts'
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
for rel in ['research/full_phase_audit_2026-12-25', 'research/publication/release_2026-12-25_v11',
            'research/publication/release_2026-12-25_v12_candidate', 'research/publication/release_2026-12-25_v12_1_candidate',
            'research/publication/release_2026-12-25_v12_2_candidate', 'research/zenodo', 'research/zenodo_release_v9_candidate']:
    p = COP / rel
    if p.exists():
        shutil.rmtree(p)

# patch hard-coded repo paths in sandbox copies so nothing can touch the original repo
pat = re.compile(r'[A-Za-z]:[\\/]+Users[\\/]+[^\\/]+[\\/]+BLACKHOLE-COSMOLOGY-LAB')
patched = []
for p in COP.rglob('*.py'):
    try:
        t = p.read_text(encoding='utf-8', errors='replace')
    except Exception:
        continue
    new = pat.sub(lambda m: str(COP), t)
    if new != t:
        p.write_text(new, encoding='utf-8')
        patched.append(p.relative_to(COP).as_posix())
print('patched local repo paths in sandbox copies:', len(patched))

ENV = dict(os.environ)
ENV['PYTHONDONTWRITEBYTECODE'] = '1'
ENV.pop('PYTHONPATH', None)

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024 * 1024), b''): h.update(c)
    return h.hexdigest()

def snapshot():
    out = {}
    for base in ['research']:
        for dp, dns, fns in os.walk(COP / base):
            dns[:] = [d for d in dns if d not in ('__pycache__', '.pytest_cache')]
            for f in fns:
                if f.endswith('.pyc'): continue
                p = Path(dp) / f
                out[p.relative_to(COP).as_posix()] = sha(p)
    return out

reg = json.load(open(REPO / 'research/reconciliation/blackhole_research_reconciliation_2026-12-21/PHASE_REGISTER.json', encoding='utf-8'))
rows = reg['rows']
scripts_by_phase = {}
for r in rows:
    d = r.get('directory')
    if not d: continue
    dp = COP / d
    if not dp.exists(): continue
    scripts = []
    for p in sorted(dp.rglob('*.py')):
        rel = p.relative_to(COP).as_posix()
        if '__pycache__' in p.parts or p.name == '__init__.py': continue
        if '/tests/' in rel or p.name.startswith('test_'): continue
        scripts.append(rel)
    scripts_by_phase[r['canonical_phase']] = scripts

before = snapshot()
results = {}
changed = {}
for phase, scripts in scripts_by_phase.items():
    for s in scripts:
        t0 = time.time()
        try:
            p = subprocess.run([sys.executable, '-B', '-X', 'utf8', s], cwd=str(COP), env=ENV, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=120)
            rec = {'returncode': p.returncode, 'seconds': round(time.time()-t0, 2), 'timeout': False, 'stdout_tail': p.stdout[-1200:], 'stderr_tail': p.stderr[-1200:]}
        except subprocess.TimeoutExpired as e:
            rec = {'returncode': None, 'seconds': round(time.time()-t0, 2), 'timeout': True, 'stdout_tail': '', 'stderr_tail': 'TIMEOUT 120s'}
        results.setdefault(phase, []).append({'script': s, **rec})
        print(phase, s, rec['returncode'], rec['seconds'], 'TIMEOUT' if rec['timeout'] else '')
after = snapshot()
for k, v in after.items():
    if k not in before:
        changed.setdefault(k, {'status': 'created'})
    elif before[k] != v:
        changed.setdefault(k, {'status': 'modified'})

out = WORK / 'baseline' / 'PHASE_SCRIPT_RUNS_SANDBOX.json'
out.write_text(json.dumps({'patched_sandbox_files': patched, 'phase_scripts_run': sum(len(v) for v in results.values()),
                           'results': results, 'sandbox_changes': changed}, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print('scripts run', sum(len(v) for v in results.values()), 'changed files', len(changed), 'written', out)
