"""Verify curated missing-phase recovery evidence and record dispositions."""
from __future__ import annotations
import datetime
import hashlib
import json
import os
import re

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EVID = os.path.join(WORK, 'evidence', 'missing_phase_recovery_2026-12-21')
OUT = os.path.join(WORK, 'validation', 'missing_phase_disposition_results.json')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
R = {'generated_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
     'artifact': 'v12_2_missing_phase_disposition'}

with open(os.path.join(EVID, 'CURATION_MANIFEST.json'), encoding='utf-8') as fh:
    manifest = json.load(fh)
verified = []
all_ok = True
for e in manifest['files']:
    p = os.path.join(EVID, e['path'])
    with open(p, 'rb') as fh:
        data = fh.read()
    ok = len(data) == e['bytes'] and hashlib.sha256(data).hexdigest() == e['sha256']
    all_ok = all_ok and ok
    verified.append({'path': e['path'], 'bytes': len(data), 'sha256_ok': ok})

# no local absolute paths in curated evidence (text files)
bad = []
pat = re.compile(r'[A-Za-z]:[\\/]{1,2}Users')
for root, _, files in os.walk(EVID):
    for f in files:
        p = os.path.join(root, f)
        if os.path.splitext(f)[1].lower() in ('.md', '.json', '.csv', '.txt'):
            t = open(p, encoding='utf-8', errors='replace').read()
            if pat.search(t) or 'Play' + 'Nexus' in t:
                bad.append(os.path.relpath(p, EVID).replace('\\', '/'))

text29 = open(os.path.join(EVID, 'PHASE_29_RECOVERY_ASSESSMENT.md'), encoding='utf-8').read()
text49 = open(os.path.join(EVID, 'PHASE_49_MISSING_SUBPHASES_ASSESSMENT.md'), encoding='utf-8').read()
r49b = open(os.path.join(EVID, 'RECOVERED_ARTIFACTS/opencode_session_store/phase49b_agent_response__session_part_row108953.md'), encoding='utf-8').read()
r49h = open(os.path.join(EVID, 'RECOVERED_ARTIFACTS/opencode_session_store/phase49h_agent_response__session_part_row109051.md'), encoding='utf-8').read()
r49k = open(os.path.join(EVID, 'RECOVERED_ARTIFACTS/opencode_session_store/phase49k_agent_response__session_part_row109073.md'), encoding='utf-8').read()
r49l = open(os.path.join(EVID, 'RECOVERED_ARTIFACTS/opencode_session_store/phase49l_agent_response__session_part_row109075.md'), encoding='utf-8').read()
r49m = open(os.path.join(EVID, 'RECOVERED_ARTIFACTS/opencode_session_store/phase49m_agent_response__session_part_row109077.md'), encoding='utf-8').read()

text29_norm = ' '.join(text29.lower().split())
text49_norm = ' '.join(text49.lower().split())
rows = {
    '29': {'disposition': 'STATUS_RECOVERED_NO_REPORT_R3',
           'evidence': ['PHASE_29_RECOVERY_ASSESSMENT.md', 'RECOVERED_ARTIFACTS/opencode_session_store/phase29_status__session_part_row108766.md'],
           'checks': {'mentions_R3': 'R3' in text29, 'conflict_unresolved_in_original': 'UNRESOLVED' in text29,
                      'no_report_exists': 'no phase 29 report file' in text29_norm}},
    '49A': {'disposition': 'NOT_A_PHASE_R5', 'evidence': ['PHASE_49_MISSING_SUBPHASES_ASSESSMENT.md'],
            'checks': {'mentions_R5': 'R5' in text49, 'no_task_response_file': 'no phase 49a task prompt' in text49_norm}},
    '49B': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'evidence': ['RECOVERED_ARTIFACTS/opencode_session_store/phase49b_agent_response__session_part_row108953.md'],
            'checks': {'no_files_statement': 'did not create' in r49b.lower()}},
    '49H': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'evidence': ['RECOVERED_ARTIFACTS/opencode_session_store/phase49h_agent_response__session_part_row109051.md'],
            'checks': {'cannot_complete': 'cannot complete' in r49h.lower(), 'no_files_statement': 'no phase 49h deliverable' in r49h.lower()}},
    '49K': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'evidence': ['RECOVERED_ARTIFACTS/opencode_session_store/phase49k_agent_response__session_part_row109073.md'],
            'checks': {'cannot_complete': 'cannot complete' in r49k.lower(), 'no_fabrication': 'not fabricate' in r49k.lower()}},
    '49L': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'evidence': ['RECOVERED_ARTIFACTS/opencode_session_store/phase49l_agent_response__session_part_row109075.md'],
            'checks': {'not_completed': 'not completed' in r49l.lower(), 'no_files': 'no files were created' in r49l.lower()}},
    '49M': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'evidence': ['RECOVERED_ARTIFACTS/opencode_session_store/phase49m_agent_response__session_part_row109077.md'],
            'checks': {'not_completed': 'not completed' in r49m.lower(), 'no_files': 'no phase 49m deliverable' in r49m.lower()}},
}
all_checks = all(all(v['checks'].values()) for v in rows.values())
R['manifest_file_count'] = manifest['file_count']
R['manifest_hashes_verified'] = all_ok
R['local_path_hits'] = bad
R['phases'] = rows
R['summary'] = {
    'missing_entries': 7,
    'dispositioned': 7,
    'attempted_not_completed_r3': 5,
    'status_recovered_no_report_r3': 1,
    'not_a_phase_r5': 1,
    'original_reports_exist': 0,
    'all_evidence_checks_passed': bool(all_ok and not bad and all_checks),
}
R['pass'] = R['summary']['all_evidence_checks_passed']
with open(OUT, 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(R, fh, indent=1, ensure_ascii=False)
print('written', OUT)
print(json.dumps(R['summary'], indent=1))
print('local path hits', bad)
