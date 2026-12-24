"""v13 full audit baseline: confirm git state, preserved archives and inventory."""
from __future__ import annotations
import datetime
import hashlib
import json
import os
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = REPO / 'research' / 'full_phase_audit_2026-12-25'
BASE = WORK / 'baseline'
BASE.mkdir(parents=True, exist_ok=True)
SKIP_DIRS = {'.git', '.venv', '.venv-phase13', '__pycache__', '.pytest_cache'}


def sha_file(p: Path):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(c)
    return h.hexdigest()


def git(*args):
    return subprocess.run(['git', *args], cwd=str(REPO), capture_output=True, text=True, encoding='utf-8', errors='replace')


branch = git('rev-parse', '--abbrev-ref', 'HEAD').stdout.strip()
head = git('rev-parse', 'HEAD').stdout.strip()
log = git('log', '--oneline', '-6').stdout.strip().splitlines()
commit_present = git('cat-file', '-t', 'ed84a5c').stdout.strip() == 'commit'
status_s = git('status', '--porcelain').stdout
status_lines = [l for l in status_s.splitlines() if l.strip()]

archives = {
    'v10_v15_v28': 'research/zenodo_v10_release_candidate/BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip',
    'v11_v30_v75': 'research/publication/release_2026-12-25_v11/BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediated.zip',
    'v12_0_candidate': 'research/publication/release_2026-12-25_v12_candidate/BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation2.zip',
    'v12_1_candidate': 'research/publication/release_2026-12-25_v12_1_candidate/BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-1.zip',
    'v12_2_candidate': 'research/publication/release_2026-12-25_v12_2_candidate/BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-2.zip',
    'v9_candidate_zip': 'research/zenodo_release_v9_candidate/payload/BLACKHOLE-COSMOLOGY-LAB-research-v2-v10.zip',
    'zenodo_full_v2_v10': 'research/zenodo/BLACKHOLE-COSMOLOGY-LAB-research-v2-v10.zip',
}
expected = {
    'v10_v15_v28': 'ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c',
    'v11_v30_v75': 'a3a025820bdbe52183951290bf62d227c1e761b1f056e40b412ac3292c767c4f',
    'v12_0_candidate': '2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb',
    'v12_1_candidate': '9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc',
    'v12_2_candidate': 'd051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0',
}
archive_info = {}
for k, rel in archives.items():
    p = REPO / rel
    info = {'path': rel, 'exists': p.is_file()}
    if p.is_file():
        info.update({'bytes': p.stat().st_size, 'sha256': sha_file(p), 'expected_sha256': expected.get(k), 'matches_expected': (sha_file(p) == expected[k]) if k in expected else None})
    archive_info[k] = info

pres = Path(os.environ.get('BHLAB_PRESERVATION_ARCHIVE', str(Path.home() / 'PRESERVATION_BLACKHOLE-COSMOLOGY-LAB_2026-12-24T155047Z' / 'BLACKHOLE-COSMOLOGY-LAB_working_tree_2026-12-24T155047Z.zip')))
db = REPO / 'data/database/lab.sqlite3'
backup_dir = Path(os.environ.get('BHLAB_BACKUP_DIR', '<BACKUP_ARCHIVE>'))
backups = {}
if backup_dir.exists():
    for p in sorted(backup_dir.iterdir()):
        if p.is_file():
            backups[p.name] = {'bytes': p.stat().st_size, 'sha256': sha_file(p)}
preservation = {
    'emergency_archive': {'path': str(pres), 'exists': pres.is_file(),
                          'bytes': pres.stat().st_size if pres.is_file() else None,
                          'sha256': sha_file(pres) if pres.is_file() else None,
                          'expected': 'e5c3261e53b7b7917aa18c130c0e684694d40412cda080720fe1adb9b51e3471'},
    'database': {'path': 'data/database/lab.sqlite3', 'exists': db.is_file(),
                 'bytes': db.stat().st_size if db.is_file() else None,
                 'sha256': sha_file(db) if db.is_file() else None,
                 'expected': '6e979cc066aadebbf672cf8016b10e3ac8a170aa740d55222358c3de982b7385'},
    'session_exports': backups,
}
preservation['emergency_archive']['matches_expected'] = preservation['emergency_archive']['sha256'] == preservation['emergency_archive']['expected']
preservation['database']['matches_expected'] = preservation['database']['sha256'] == preservation['database']['expected']

# Full working tree inventory (excluding env/caches/git)
files = []
for dp, dns, fns in os.walk(REPO):
    dns[:] = sorted(d for d in dns if d not in SKIP_DIRS)
    for f in sorted(fns):
        p = Path(dp) / f
        rel = p.relative_to(REPO).as_posix()
        if rel.startswith('research/full_phase_audit_2026-12-25/'):
            continue
        files.append({'path': rel, 'bytes': p.stat().st_size, 'sha256': sha_file(p)})
files.sort(key=lambda e: e['path'])

inventory = {
    'inventory_id': 'V13_BASELINE_INVENTORY_2026-12-25',
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'repository': 'BLACKHOLE-COSMOLOGY-LAB',
    'branch': branch,
    'head': head,
    'recent_commits': log,
    'commit_ed84a5c_present': commit_present,
    'working_tree_status': status_lines,
    'working_tree_status_count': len(status_lines),
    'file_count': len(files),
    'total_bytes': sum(f['bytes'] for f in files),
    'archives': archive_info,
    'preservation': preservation,
    'files': files,
}
(BASE / 'INVENTORY_BEFORE.json').write_text(json.dumps(inventory, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({k: v for k, v in inventory.items() if k != 'files'}, indent=1, ensure_ascii=False))
print('files', len(files), 'bytes', sum(f['bytes'] for f in files))
assert branch == 'research/v13-full-phase-audit-2026-12-25' and commit_present
assert all(v['matches_expected'] for k, v in archive_info.items() if v.get('expected_sha256'))
assert preservation['emergency_archive']['matches_expected'] and preservation['database']['matches_expected']
