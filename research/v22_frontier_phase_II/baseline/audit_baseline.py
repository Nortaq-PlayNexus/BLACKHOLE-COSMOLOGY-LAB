"""Read-only baseline audit for Frontier Programme Phase II."""
from __future__ import annotations
import datetime, hashlib, json, subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = Path(__file__).resolve().parents[1]
V14 = REPO / 'research/publication/release_2026-12-25_v14_candidate'
V13 = REPO / 'research/publication/release_2026-12-25_v13_candidate'

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as fh:
        for c in iter(lambda: fh.read(1024*1024), b''): h.update(c)
    return h.hexdigest()

def check(p, expected=None):
    got = sha(p) if p.is_file() else None
    return {'path': str(p.relative_to(REPO)) if p.is_relative_to(REPO) else str(p), 'exists': p.is_file(), 'sha256': got, 'expected': expected, 'match': bool(got == expected) if expected else None}

m14 = json.loads((V14/'manifest.json').read_text(encoding='utf-8'))
arch14 = V14 / m14['archive']
asset_bad = []
for line in (V14/'RELEASE_ASSETS_SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
    d, n = line.split('  ', 1)
    if not (V14/n).is_file() or sha(V14/n) != d: asset_bad.append(n)
portable = {
    'v14_archive_manifest': bool(arch14.stat().st_size == m14['archive_bytes'] and sha(arch14) == m14['archive_sha256']),
    'v14_archive_expected_sha': sha(arch14) == '5fd8935348f631a75306cc6d44de6f868396c1e8a211fcfdd26c423f3d00d916',
    'v14_manifest_file_count': m14['file_count'] == 53,
    'v14_assets_all_match': not asset_bad,
    'v14_public_receipt_exists': (V14/'publication_receipt.json').is_file() and (V14/'PUBLISHED.md').is_file(),
    'v13_archive_unchanged': sha(V13/'BLACKHOLE-COSMOLOGY-LAB-research-v13-full-phase-audit.zip') == 'a3d221dc17565d0b57427cc00da8350d5168e479dd2040824f18184f97ee1de8',
    'v12_2_archive_unchanged': sha(REPO/'research/publication/release_2026-12-25_v12_2_candidate/BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-2.zip') == 'd051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0',
    'v11_archive_unchanged': sha(REPO/'research/publication/release_2026-12-25_v11/BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediated.zip') == 'a3a025820bdbe52183951290bf62d227c1e761b1f056e40b412ac3292c767c4f',
    'database_unchanged': sha(REPO/'data/database/lab.sqlite3') == '6e979cc066aadebbf672cf8016b10e3ac8a170aa740d55222358c3de982b7385',
    'emergency_archive_unchanged': sha(Path.home() / 'PRESERVATION_BLACKHOLE-COSMOLOGY-LAB_2026-12-24T155047Z/BLACKHOLE-COSMOLOGY-LAB_working_tree_2026-12-24T155047Z.zip') == 'e5c3261e53b7b7917aa18c130c0e684694d40412cda080720fe1adb9b51e3471',
}
receipt = json.loads((V14/'publication_receipt.json').read_text(encoding='utf-8'))
workspaces = {}
for d in sorted((REPO/'research').iterdir()):
    if d.is_dir() and d.name.startswith(('v14_','v15_','v16_','v17_','v18_','v19_','v20_','v21_','v22_')):
        files = [p for p in d.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc']
        workspaces[d.name] = {'files': len(files), 'bytes': sum(p.stat().st_size for p in files)}
def git(*args):
    r = subprocess.run(['git', *args], cwd=str(REPO), capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None
out = {
    'audit_id': 'PHASE_II_BASELINE_AUDIT',
    'generated_utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
    'git': {'branch': git('branch', '--show-current'), 'head': git('rev-parse', 'HEAD'), 'recent': git('log', '--oneline', '-6').splitlines(), 'scoped_status_before': git('status', '--short', 'research/v22_frontier_phase_II')},
    'published_baseline': {'version': receipt['version'], 'record_id': receipt['record_id'], 'doi': receipt['doi'], 'concept_doi': receipt['concept_doi'], 'v14_archive_bytes': arch14.stat().st_size, 'v14_archive_sha256': sha(arch14), 'v14_release_assets_bad': asset_bad},
    'preservation_checks': portable,
    'workspace_inventory': workspaces,
    'all_baseline_checks_pass': all(v for k, v in portable.items() if isinstance(v, bool)),
}
(WORK/'baseline/BASELINE_AUDIT.json').write_text(json.dumps(out, indent=1, ensure_ascii=False)+'\n', encoding='utf-8', newline='\n')
print(json.dumps({'all_baseline_checks_pass': out['all_baseline_checks_pass'], 'git': out['git'], 'published': out['published_baseline']}, indent=1))
raise SystemExit(0 if out['all_baseline_checks_pass'] else 1)
