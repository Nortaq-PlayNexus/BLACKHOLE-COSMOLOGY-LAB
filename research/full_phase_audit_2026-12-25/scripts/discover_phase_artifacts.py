"""Scan repository for phase directories, scripts, tests and risky patterns."""
from __future__ import annotations
import datetime, hashlib, json, os, re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = REPO / 'research' / 'full_phase_audit_2026-12-25'
OUT = WORK / 'baseline'
OUT.mkdir(parents=True, exist_ok=True)
SKIP_DIRS = {'.git', '.venv', '.venv-phase13', '__pycache__', '.pytest_cache'}

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024 * 1024), b''): h.update(c)
    return h.hexdigest()

py_files = []
for dp, dns, fns in os.walk(REPO / 'research'):
    dns[:] = [d for d in dns if d not in SKIP_DIRS]
    for f in sorted(fns):
        if f.endswith('.py'):
            p = Path(dp) / f
            rel = p.relative_to(REPO).as_posix()
            if rel.startswith('research/full_phase_audit_2026-12-25/'): continue
            t = p.read_text(encoding='utf-8', errors='replace')
            # classify phase dir
            parts = rel.split('/')
            phase_dir = parts[1] if len(parts) > 2 and parts[0] == 'research' else ''
            flags = {
                'local_abs_path': bool(re.search(r'[A-Za-z]:[\\/]{1,2}Users|[A-Za-z]:[\\/]{1,2}Windows', t)),
                'writes_file': bool(re.search(r"open\([^\n]*['\"](?:w|a|wb|ab)['\"]|\.write_text\(|\.write_bytes\(|json\.dump\([^,\n]+,\s*(?:open|fh|f\b)|shutil\.(?:copy|move)|os\.(?:remove|unlink|makedirs)", t)),
                'has_main': "__main__" in t,
            }
            py_files.append({'path': rel, 'phase_dir': phase_dir, 'bytes': p.stat().st_size, 'sha256': sha(p), **flags})

root_tests = sorted(str(p.relative_to(REPO)).replace('\\','/') for p in (REPO / 'tests').rglob('test_*.py'))
reg = json.load(open(REPO / 'research/reconciliation/blackhole_research_reconciliation_2026-12-21/PHASE_REGISTER.json', encoding='utf-8'))
rows = reg['rows']
phase_dirs = {}
for r in rows:
    d = r.get('directory')
    if d:
        p = REPO / d
        if p.exists():
            files = [q for q in p.rglob('*') if q.is_file() and '__pycache__' not in q.parts and q.suffix != '.pyc']
            phase_dirs[d] = {'canonical_phase': r['canonical_phase'], 'files': len(files), 'bytes': sum(q.stat().st_size for q in files)}
# find any research/v* dirs not linked to a canonical row
linked = {r.get('directory') for r in rows if r.get('directory')}
extra_dirs = []
for p in sorted((REPO / 'research').iterdir()):
    if p.is_dir() and p.name.startswith('v'):
        rel = 'research/' + p.name
        if rel not in linked:
            extra_dirs.append(rel)

summary = {
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'phase_rows': len(rows),
    'phase_dirs_linked': len(phase_dirs),
    'extra_v_dirs_not_in_register': extra_dirs,
    'root_tests': root_tests,
    'root_test_files_count': len(root_tests),
    'research_python_files': len(py_files),
    'python_files_with_local_abs_path': [x['path'] for x in py_files if x['local_abs_path']],
    'python_files_with_writes': [x['path'] for x in py_files if x['writes_file']],
    'python_files_with_main': [x['path'] for x in py_files if x['has_main']],
    'py_files': py_files,
}
(OUT / 'CODE_AND_TEST_SCAN.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({k: v for k, v in summary.items() if k not in ('py_files', 'root_tests')}, indent=1, ensure_ascii=False))
print('root tests', len(root_tests))
print('py files', len(py_files), 'abs', len(summary['python_files_with_local_abs_path']), 'writes', len(summary['python_files_with_writes']), 'main', len(summary['python_files_with_main']))
