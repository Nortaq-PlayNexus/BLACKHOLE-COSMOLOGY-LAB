"""Inventory and hash untracked local repository entries (excluding this workspace)."""
from __future__ import annotations
import datetime, hashlib, json, subprocess
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parents[1]
EXCLUDE = 'research/integration_2026-12-25'
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024*1024), b''): h.update(c)
    return h.hexdigest()
out = subprocess.check_output(['git', 'status', '--porcelain', '-z'], cwd=str(REPO)).decode('utf-8', 'replace')
raw = [x[3:] for x in out.split('\0') if x.startswith('?? ')]
entries = []
for rel in raw:
    rel = rel.rstrip('/')
    if rel == EXCLUDE or rel.startswith(EXCLUDE + '/'): continue
    p = REPO / rel
    files = []
    if p.is_file():
        files = [p]
    elif p.is_dir():
        files = sorted(f for f in p.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.suffix != '.pyc')
    fentries = []
    for f in files:
        fentries.append({'path': f.relative_to(REPO).as_posix(), 'bytes': f.stat().st_size, 'sha256': sha(f)})
    aggregate = hashlib.sha256('\n'.join(f"{x['sha256']}  {x['path']}" for x in fentries).encode('utf-8')).hexdigest()
    entries.append({'entry': rel, 'type': 'file' if p.is_file() else 'directory', 'file_count': len(fentries), 'bytes': sum(x['bytes'] for x in fentries), 'manifest_sha256': aggregate, 'files': fentries})
entries.sort(key=lambda e: e['entry'])
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=str(REPO), text=True).strip()
branch = subprocess.check_output(['git', 'branch', '--show-current'], cwd=str(REPO), text=True).strip()
result = {
    'manifest_id': 'PRESERVATION_INVENTORY_UNTRACKED_2026-12-25',
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'repository': 'BLACKHOLE-COSMOLOGY-LAB',
    'branch_at_inventory': branch, 'head_at_inventory': head,
    'policy': 'Inventory only: these 112 pre-existing untracked entries are NOT committed to Git in the integration branch. Hashes allow later verification; they remain preserved in the local workspace/emergency preservation archive subject to separate backup verification.',
    'entry_count': len(entries), 'file_count': sum(e['file_count'] for e in entries), 'total_bytes': sum(e['bytes'] for e in entries),
    'entries': entries,
}
(WORK / 'PRESERVATION_MANIFEST.json').write_text(json.dumps(result, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'entry_count': result['entry_count'], 'file_count': result['file_count'], 'total_bytes': result['total_bytes'], 'head': head}, indent=1))
