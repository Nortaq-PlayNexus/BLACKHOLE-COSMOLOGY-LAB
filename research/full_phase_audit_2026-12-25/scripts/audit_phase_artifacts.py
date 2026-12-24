"""Validate artifacts of every canonical phase (JSON/CSV parse, empty/NUL, local-path scan)."""
from __future__ import annotations
import csv, hashlib, json, os, re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = REPO / 'research' / 'full_phase_audit_2026-12-25'
VAL = WORK / 'validation'
VAL.mkdir(parents=True, exist_ok=True)
SKIP_DIRS = {'.git', '.venv', '.venv-phase13', '__pycache__', '.pytest_cache'}
LOCAL_RE = re.compile(r'[A-Za-z]:[\\/]{1,2}Users[\\/]|[A-Za-z]:[\\/]{1,2}Program Files')
TEXT_EXT = {'.md', '.txt', '.json', '.csv', '.py', '.toml', '.yaml', '.yml', '.tex'}

reg_path = REPO / 'research/reconciliation/blackhole_research_reconciliation_2026-12-21/PHASE_REGISTER.json'
if not reg_path.is_file():
    reg_path = WORK / 'baseline' / 'SOURCE_PHASE_REGISTER_2026-12-21.json'
reg = json.load(open(reg_path, encoding='utf-8'))
rows = reg['rows']
out = {}
for r in rows:
    ph = r['canonical_phase']
    rec = {'canonical_phase': ph, 'directory': r.get('directory'), 'exists': bool(r['directory_exists']), 'files': 0, 'bytes': 0,
           'json_files': 0, 'json_invalid': [], 'csv_files': 0, 'csv_invalid': [], 'nul_or_empty': [], 'local_path_files': [],
           'report_file': r.get('report_file'), 'report_exists': False, 'scripts': [], 'tests': []}
    d = r.get('directory')
    if d and (REPO / d).exists():
        dp = REPO / d
        for p in sorted(dp.rglob('*')):
            if not p.is_file() or any(x in SKIP_DIRS for x in p.parts) or p.suffix == '.pyc':
                continue
            rel = p.relative_to(REPO).as_posix()
            rec['files'] += 1
            rec['bytes'] += p.stat().st_size
            data = p.read_bytes()
            if len(data) == 0 or data.count(b'\x00') > max(2, len(data) // 10):
                rec['nul_or_empty'].append({'path': rel, 'bytes': len(data), 'nul_count': data.count(b'\x00')})
            if p.suffix.lower() == '.json':
                rec['json_files'] += 1
                try:
                    json.loads(data.decode('utf-8'))
                except Exception as e:
                    rec['json_invalid'].append({'path': rel, 'error': str(e)[:160]})
            elif p.suffix.lower() == '.csv':
                rec['csv_files'] += 1
                try:
                    txt = data.decode('utf-8-sig')
                    list(csv.reader(txt.splitlines()[:5]))
                    if len(txt.splitlines()) > 1 and len(txt.splitlines()[0].split(',')) < 2:
                        pass
                except Exception as e:
                    rec['csv_invalid'].append({'path': rel, 'error': str(e)[:160]})
            if p.suffix.lower() in TEXT_EXT:
                t = data.decode('utf-8', errors='replace')
                if LOCAL_RE.search(t):
                    rec['local_path_files'].append(rel)
            if p.suffix == '.py':
                relp = p.relative_to(dp).as_posix()
                if '/tests/' in rel or relp.startswith('tests/') or p.name.startswith('test_'):
                    if p.name != '__init__.py': rec['tests'].append(rel)
                elif p.name != '__init__.py':
                    rec['scripts'].append(rel)
        if r.get('report_file'):
            rec['report_exists'] = (REPO / r['report_file']).is_file()
    out[ph] = rec

summary = {
    'phase_rows': len(rows),
    'with_directory': sum(1 for v in out.values() if v['exists']),
    'without_directory': sorted([k for k, v in out.items() if not v['exists']], key=lambda x: (int(re.match(r'\d+', x).group()), x)),
    'invalid_json_total': sum(len(v['json_invalid']) for v in out.values()),
    'invalid_csv_total': sum(len(v['csv_invalid']) for v in out.values()),
    'nul_or_empty_total': sum(len(v['nul_or_empty']) for v in out.values()),
    'local_path_phase_files': sorted({p for v in out.values() for p in v['local_path_files']}),
    'report_missing_count': sum(1 for v in out.values() if v['exists'] and not v['report_exists'] and v['report_file']),
    'rows': out,
}
(VAL / 'PHASE_ARTIFACT_VALIDATION.json').write_text(json.dumps(summary, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({k: v for k, v in summary.items() if k != 'rows'}, indent=1, ensure_ascii=False))
