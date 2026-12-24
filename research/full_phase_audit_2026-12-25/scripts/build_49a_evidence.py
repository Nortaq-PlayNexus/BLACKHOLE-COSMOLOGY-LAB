"""Archive primary-export evidence for Phase 49A correction (v13)."""
import json, hashlib, os
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
WORK = REPO / 'research/full_phase_audit_2026-12-25/reconstructed'
WORK.mkdir(parents=True, exist_ok=True)
export = Path(os.environ.get('BHLAB_EXPORT_MAIN', '<BACKUP_ARCHIVE>/blackhole_cosmology_lab_v1.json'))
data = export.read_bytes()
d = json.loads(data.decode('utf-8-sig'))
msgs = d['messages']
def text_of(m):
    c = m.get('content')
    if isinstance(c, str): return c
    if isinstance(c, list): return '\n'.join(str(x.get('text', x.get('content', ''))) if isinstance(x, dict) else str(x) for x in c)
    return str(c or '')
prompt = text_of(msgs[1493]); response = text_of(msgs[1494])
md = f"""# Phase 49A primary-export evidence (v13 correction of v12.2 misclassification)

- Source export: `<BACKUP_ARCHIVE>/blackhole_cosmology_lab_v1.json`
- Export bytes: {len(data)}
- Export SHA-256: `{hashlib.sha256(data).hexdigest()}`
- Message index 1493 (type `{msgs[1493].get('type')}`) is the Phase 49 prompt; index 1494 (type `{msgs[1494].get('type')}`) is the assistant response.

## Response excerpt (message 1494, verbatim first 700 chars)

```text
{response[:700]}
```

## Required classification

- Attempted: yes (message 1493->1494).
- Completed: no; response begins "I cannot honestly complete Phase 49 in this response" and states "No Phase 49 files were created".
- Recovery class: R5 attempted/refused, no files.
- v12.2 register disposition `NOT_A_PHASE_R5` was inaccurate (derived from the secondary recovery assessment, which missed this export record). v13 canonical disposition: **NOT_COMPLETED**, defect D-008, correction C-037.
- Primary export matches the 2026-12-21 reconciliation register (`prompt_msg_indices 1493`, `report_msg_indices 1494`) and supersedes the conflicting recovery assessment statement.
"""
(WORK / 'phase49a_primary_evidence.md').write_text(md, encoding='utf-8', newline='\n')
print('written', WORK / 'phase49a_primary_evidence.md', 'response len', len(response))
