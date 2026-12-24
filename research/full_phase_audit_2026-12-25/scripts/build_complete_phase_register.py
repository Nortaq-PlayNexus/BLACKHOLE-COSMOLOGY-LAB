"""Build the canonical v13 complete phase register (104 canonical rows + non-phase notes)."""
from __future__ import annotations
import csv, json, re
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
WORK = REPO / 'research' / 'full_phase_audit_2026-12-25'
VAL = WORK / 'validation'
REC = REPO / 'research' / 'reconciliation' / 'blackhole_research_reconciliation_2026-12-21'
if not (REC / 'PHASE_REGISTER.json').is_file():
    REC = WORK / 'baseline'  # archived copy SOURCE_PHASE_REGISTER_2026-12-21.json
    rec_rows = json.load(open(REC / 'SOURCE_PHASE_REGISTER_2026-12-21.json', encoding='utf-8'))['rows']
else:
    rec_rows = json.load(open(REC / 'PHASE_REGISTER.json', encoding='utf-8'))['rows']
v121 = {r['canonical_phase']: r for r in json.load(open(REPO / 'research/remediation_integrity_2026-12-25/validation/phase_audit_final.json', encoding='utf-8'))['rows']}
art = json.load(open(VAL / 'PHASE_ARTIFACT_VALIDATION.json', encoding='utf-8'))['rows']
tests_s = json.load(open(WORK / 'baseline' / 'TEST_RUNS_SANDBOX.json', encoding='utf-8'))['results']
scripts_s = json.load(open(WORK / 'baseline' / 'PHASE_SCRIPT_RUNS_SANDBOX.json', encoding='utf-8'))
math_s = json.load(open(VAL / 'INDEPENDENT_MATH_AUDIT.json', encoding='utf-8'))['checks']
legacy_s = json.load(open(VAL / 'RECONSTRUCTED_LEGACY_VALIDATION.json', encoding='utf-8'))['phases']
defects = json.load(open(VAL / 'DEFECT_AND_REPAIR_REGISTER.json', encoding='utf-8'))['defects']

MANUAL_DISPOSITION = {
    '29': ('NOT_FOUND', 'No research/v29 report exists; only chat status (R3) recovered. Reassessment supersedes status claims; no original report fabricated.'),
    '49A': ('NOT_COMPLETED', 'Attempted/refused at primary export msgs 1493->1494 (R5, no files); response states cannot honestly complete Phase 49. v12.2 NOT_A_PHASE label corrected in C-037.'),
    '49B': ('NOT_COMPLETED', 'Attempted; curvature commutator A-level identity only; no files created (R3).'),
    '49H': ('NOT_COMPLETED', 'Attempted; response states cannot complete; no files created (R3).'),
    '49K': ('NOT_COMPLETED', 'Attempted; response states cannot complete / will not fabricate; no files created (R3).'),
    '49L': ('NOT_COMPLETED', 'Attempted; hand 30-row argument only; no files created (R3).'),
    '49M': ('NOT_COMPLETED', 'Attempted; same hand argument; no files created (R3).'),
    '52': ('RECONSTRUCTED_AND_VERIFIED', 'Original 3H/a^-3 claim contradicted; corrected FLRW transport dot S_ij+H S_ij=0 and scaling a^-1/a^-5/a^-6 reconstructed in Phases 58/59/62 and verified independently (MATH-02).'),
    '54': ('RECONSTRUCTED_AND_VERIFIED', 'Original a^4-dependent invariant contradicted; correct S^2=sigma_A^2/8 (Def A) / tilde_sigma^2/4 (Def B) reconstructed in 55/62 and verified (MATH-01/02).'),
    '62': ('RECONSTRUCTED_AND_VERIFIED', 'Original 301-NUL JSON and hard-coded exponent script preserved; clean successor script/JSON reconstructs both normalizations and exponents (-1,-5,-6,-3); independently verified (MATH-01/02, T-62).'),
    '46': ('PASS', 'Explicit Frenkel counterexample independently reproduced (MATH-08): nonzero derivative-spin divergence for A*c*x != 0.'),
    '6': ('BLOCKED', 'Gate investigation completed (5/5 tests, covariant audit) but dynamical solver authorization FAILED/NO-GO: full Weyssenhoff closure and constraint propagation absent.'),
    '8': ('BLOCKED', 'Gate investigation completed (5/5 tests, audit scripts) but dynamical solver authorization FAILED/NO-GO: no gauge-fixed coupled evolution; 9 experiments blocked.'),
    '1': ('PASS_WITH_LIMITATIONS', 'Production baseline root suite 24/24 passes in app environment; reduced FLRW/collapse/anisotropic/effective-EC models only; source convention audited by Phase 2; database excluded.'),
    '2': ('PASS_WITH_LIMITATIONS', 'Independent audit script rerun (exit 0); reproduces flat bounce and identifies Dirac vs Weyssenhoff convention discrepancy; conditional scope.'),
    '3': ('PASS_WITH_LIMITATIONS', '4/4 tests pass; independent symbolic/bounce scripts rerun; two EC matter branches separated; production expansion deferred (C decision).'),
    '4': ('PASS_WITH_LIMITATIONS', '14/14 tests pass; experiments rerun with identical numerical results; PNG/manifest hash differs only by media/version metadata; homogeneous prototype only.'),
    '5': ('PASS_WITH_LIMITATIONS', '20/20 tests pass; spherical initial-data prototype verified (22 trapped samples, min chi -0.0462); no time evolution/horizon/black-hole claim.'),
    '7': ('PASS_WITH_LIMITATIONS', '5/5 tests pass; symbolic audit rerun; conditional isotropic statistical-moment closure only; reconstructed clean validator passes; full generic Weyssenhoff NO-GO.'),
    '9': ('PASS_WITH_LIMITATIONS', '9/9 tests pass; independent audit rerun; causal-bound/bounce-threshold incompatibility independently verified (MATH-09); scope is reduced matter block.'),
    '10': ('PASS_WITH_LIMITATIONS', '10/10 tests pass; independent reconstruction script rerun; 25 symbolic checks; reduced-model results survive with narrower wording; historical bounce not causally admissible.'),
    '11': ('PASS_WITH_LIMITATIONS', '5/5 tests pass; independent audit rerun; ideal zero-mean isotropic ensemble only; spin sector factorizes as zero-speed modes.'),
    '12': ('PASS_WITH_LIMITATIONS', '5/5 tests pass; independent audit rerun; covariance/acoustic checks pass in limited cases; strong hyperbolicity unresolved (C).'),
    '13': ('PARTIAL', '5/5 tests pass; independent audit and archived manifest (19/19) verified; historical preservation runner depends on git/Zenodo staging; constrained principal-symbol results conditional.'),
    '14': ('UNRESOLVED', 'Field-equation inventory only; complete variational action not reconstructed.'),
    '14B': ('PARTIAL', 'Partial action-level reconciliation; matter check script exit 0; complete variational closure open.'),
    '14C': ('PARTIAL', 'Partial normalization checks (5/5 old tests pass) but tests mirrored implementation (D-017); normalization independently re-derived in MATH-01/v12.2.'),
    '14D': ('PARTIAL', 'Corrected averaging calculation and 11/11 tests pass; exposes 14C test-quality defect; full physical model open.'),
    '14E': ('UNRESOLVED', 'Assessment only; physical action/principal symbol not reconstructed.'),
    '14F': ('UNRESOLVED', 'No complete variational spin-fluid action; physical nonzero-spin principal symbol unresolved.'),
}

# extract titles/equations from report files

def clean_text(t):
    t = re.sub(r'[A-Za-z]:[\\/]{1,4}Users[\\/]{1,4}[^\\/\s\'"<>]+[\\/]{1,4}BLACKHOLE-COSMOLOGY-LAB', '<REPOSITORY>', t)
    t = re.sub(r'[A-Za-z]:[\\/]{1,4}Users[\\/]{1,4}[^\\/\s\'"<>]+[\\/]{1,4}AppData[\\/]{1,4}Local[\\/]{1,4}Temp[\\/]{1,4}opencode', '<TEMPORARY>', t)
    t = re.sub(r'[A-Za-z]:[\\/]{1,4}Users[\\/]{1,4}[^\\/\s\'"<>]+', '<HOME>', t)
    t = re.sub(r'[A-Za-z]:[\\/]{1,4}OPENCODE_BACKUPS[^\s\'"<>]*', '<BACKUP_ARCHIVE>', t)
    return t

def extract_report(rel):
    p = REPO / rel if rel else None
    if not p or not p.is_file():
        return '', '', ''
    t = clean_text(p.read_text(encoding='utf-8', errors='replace'))
    lines = t.splitlines()
    title = ''
    for l in lines:
        if l.startswith('# '):
            title = l[2:].strip(); break
    # first prose paragraph after title
    para = ''
    buf = []
    started = False
    for l in lines:
        if l.startswith('#'):
            if started and buf: break
            continue
        s = l.strip()
        if not s:
            if started and buf: break
            continue
        if s.startswith('```'):
            if started and buf: break
            continue
        if not started: started = True
        buf.append(s)
        if len(' '.join(buf)) > 360: break
    para = ' '.join(buf)[:420]
    blocks = re.findall(r'```(?:text|latex|sympy)?\n(.*?)```', t, re.S)
    eq = ' | '.join(b.strip().replace('\n', '; ')[:240] for b in blocks[:2])
    return title, para, eq

def extract_refs(texts):
    labels = set()
    for t in texts:
        for m in re.finditer(r'\bPhase\s+(\d+[A-Za-z]?)\b', t):
            lab = m.group(1).upper()
            if lab.endswith('B') and lab[:-1].isdigit() and lab[:-1] in ('14',):
                pass
            labels.add(lab)
    return labels

TITLE_OVERRIDES = {
    '1': 'Phase 1 - production baseline (v1.0 implementation)', '2': 'Phase 2 - independent audit of v1 EC bounce',
    '3': 'Phase 3 - source convention reconciliation and EC reduction', '4': 'Phase 4 - closed homogeneous Tolman-EC prototype',
    '5': 'Phase 5 - inhomogeneous spherical EC initial data', '6': 'Phase 6 - covariant closure and well-posedness NO-GO audit',
    '7': 'Phase 7 - conditional statistical-moment spin-fluid closure', '8': 'Phase 8 - dynamical collapse gate',
    '9': 'Phase 9 - causal-bounce compatibility investigation', '10': 'Phase 10 - retrospective scientific audit',
    '11': 'Phase 11 - Weyssenhoff derivative-spin principal symbol', '12': 'Phase 12 - spin covariance and strong hyperbolicity',
    '13': 'Phase 13 - constrained principal-symbol audit', '14': 'Phase 14 - field-equation and spin-current inventory',
}
GLOBAL_DEFECTS = {'D-012', 'D-013', 'D-021', 'D-023'}

canon = {r['canonical_phase'] for r in rec_rows}
# title overrides for missing phases
missing_titles = {'29': 'Phase 29 (missing report; status only)', '49A': 'Phase 49 initial general covariant divergence (attempted/refused)',
                  '49B': 'Phase 49 second-derivative spin structure (attempted)', '49H': 'Phase 49 general divergence operator/exact rank (attempted)',
                  '49K': 'Phase 49 machine-verified general divergence/residual map (attempted)', '49L': 'Phase 49 exact twice-differentiated Frenkel reconstruction (attempted)',
                  '49M': 'Phase 49 independent exact Frenkel tensor reconstruction (attempted)'}

out_rows = []
for r in rec_rows:
    ph = r['canonical_phase']
    a = art[ph]
    texts = []
    report_rel = r.get('report_file')
    if report_rel and (REPO / report_rel).is_file():
        texts.append((REPO / report_rel).read_text(encoding='utf-8', errors='replace'))
    for rel in a.get('local_path_files', [])[:0]:
        pass
    title, para, eq = extract_report(report_rel)
    title = TITLE_OVERRIDES.get(ph) or title or missing_titles.get(ph, f'Phase {ph}')
    # references from report + README if present
    d = r.get('directory')
    if d:
        for extra in ['README.md', 'phase_report.md']:
            p = REPO / d / extra
            if p.is_file():
                texts.append(p.read_text(encoding='utf-8', errors='replace'))
    refs_raw = extract_refs(texts)
    refs = sorted([x for x in refs_raw if x in canon and x != ph], key=lambda x: (int(re.match(r'\d+', x).group()), x))
    # validation evidence
    test_info = None
    for k, v in tests_s.items():
        if k == 'pytest_' + d.split('/')[-1].split('_')[0] if d else False:
            test_info = v
    # simpler map by directory prefix
    dir_test_key = None
    if d:
        base = d.split('/')[-1]
        for key in tests_s:
            if key.startswith('pytest_v'):
                v = key[len('pytest_'):]
                if base.startswith(v) or (v in base):
                    dir_test_key = key; break
    test_rec = tests_s.get(dir_test_key) if dir_test_key else None
    script_recs = scripts_s['results'].get(ph, [])
    # defect IDs
    dids = [dd['id'] for dd in defects if (ph in dd['phases'] or 'all' in dd['phases']) and dd['id'] not in GLOBAL_DEFECTS]
    # disposition
    if ph in MANUAL_DISPOSITION:
        disp, disp_note = MANUAL_DISPOSITION[ph]
    elif ph in v121:
        st = v121[ph]['final_status']
        if st == 'PASS': disp, disp_note = 'PASS_WITH_LIMITATIONS', f"v12.1 audit PASS (formal scope): {v121[ph]['reason']}"
        elif st == 'PARTIAL': disp, disp_note = 'PARTIAL', f"v12.1 audit PARTIAL: {v121[ph]['reason']}"
        elif st == 'C': disp, disp_note = 'PARTIAL', f"v12.1 audit C (underdetermined/conditional): {v121[ph]['reason']}"
        elif st == 'FAIL': disp, disp_note = 'PARTIAL', f"v12.1 audit FAIL (original claim superseded): {v121[ph]['reason']}"
        else: disp, disp_note = 'UNRESOLVED', f"v12.1 audit {st}: {v121[ph]['reason']}"
    else:
        disp, disp_note = 'UNRESOLVED', r.get('outcome', '')
    # reconstruction requirements
    if disp == 'RECONSTRUCTED_AND_VERIFIED':
        recon = 'Reconstruction exists in successor artifacts; independent verification passed; original preserved.'
    elif ph in ('29',):
        recon = 'Original report not recoverable (status only); no reconstruction attempted. Reassessment/transport correction recorded in v12.1.'
    elif ph in ('49A', '49B', '49H', '49K', '49L', '49M'):
        recon = 'Attempted but not completed; no files created. Do not fabricate original report; disposition recorded from session evidence.'
    elif dids:
        recon = 'See defect register entries: ' + ', '.join(dids)
    else:
        recon = 'No defect requiring reconstruction identified; limitations retained.'
    # assumptions/equations
    assumptions = 'Documented in original report; scope/assumptions extracted/recorded in PHASE_BY_PHASE_AUDIT and source reports. Key scope: ' + clean_text(r.get('strongest_result_and_limit') or '')[:260]
    equations = eq or 'See original report/artifact (no fenced equation block extracted).'
    out_rows.append({
        'phase_identifier': ph,
        'title': title,
        'original_source_material': {'directory': d, 'directory_exists': r['directory_exists'], 'report_file': report_rel,
                                     'evidence_pointer': r.get('evidence_pointer'), 'prompt_msg_indices': r.get('prompt_msg_indices'),
                                     'report_msg_indices': r.get('report_msg_indices'), 'file_count': a['files'], 'bytes': a['bytes']},
        'research_question': para or clean_text(r.get('outcome', '')),
        'mathematical_and_physical_assumptions': assumptions,
        'equations_and_derivations': equations,
        'input_dependencies': refs,
        'output_artifacts': {'files': a['files'], 'json_files': a['json_files'], 'csv_files': a['csv_files'],
                             'json_invalid': a['json_invalid'], 'csv_invalid': a['csv_invalid'], 'nul_or_empty_text': [x for x in a['nul_or_empty'] if x['path'].endswith('.json')]},
        'scripts': a['scripts'],
        'tests': a['tests'],
        'references_to_other_phases': refs,
        'current_status_from_sources': r.get('outcome'),
        'identified_defects': dids,
        'reconstruction_requirements': recon,
        'validation_evidence': {
            'tests_sandbox': ({'key': dir_test_key, 'returncode': test_rec['returncode'], 'stdout_tail_last': (test_rec['stdout_tail'] or '').strip().splitlines()[-1] if (test_rec['stdout_tail'] or '').strip() else ''} if test_rec else None),
            'scripts_sandbox': [{'script': x['script'], 'returncode': x['returncode'], 'timeout': x['timeout']} for x in script_recs],
            'legacy_reconstructed_validation': legacy_s.get(ph),
            'math_checks': [k for k in math_s if ph in k or (ph.startswith('49') and '49' in k) or (ph == '29' and '49a' in k.lower())],
        },
        'final_disposition': disp,
        'disposition_rationale': disp_note,
    })

summary_counts = {}
for r in out_rows:
    summary_counts[r['final_disposition']] = summary_counts.get(r['final_disposition'], 0) + 1
register = {
    'register_id': 'V13_COMPLETE_PHASE_REGISTER_2026-12-25',
    'scope': 'Every canonical phase 1-75 including 14B-14F and 49A-49Y subphases (104 rows), plus explicit non-phase notes. Historical phase originals preserved; this register is authoritative for disposition.',
    'canonical_phase_count': len(out_rows),
    'top_level_numbered_phases': 75,
    'disposition_counts': summary_counts,
    'global_defect_ids': sorted(GLOBAL_DEFECTS),
    'non_phase_notes': [
        {'label': '2A', 'disposition': 'NOT_APPLICABLE', 'note': 'Hypothetical naming choice in Phase 2 recommendations; no task, prompt, directory or files exist.'},
        {'label': '51A-51J', 'disposition': 'NOT_FOUND', 'note': 'Requested Phase 51 sub-deliverables not created; only phase51_report.md and phase51_results.json exist. Not separate canonical phases; recorded as missing sub-deliverables.'},
        {'label': '14A', 'disposition': 'NOT_APPLICABLE', 'note': 'No Phase 14A exists; sequence jumps from 14 to 14B; treated as never defined.'},
    ],
    'rows': out_rows,
}
(WORK / 'COMPLETE_PHASE_REGISTER.json').write_text(json.dumps(register, indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
(WORK / 'COMPLETE_PHASE_REGISTER_NONPHASES.json').write_text(json.dumps(register['non_phase_notes'], indent=1, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
# CSV
cols = ['phase_identifier', 'title', 'directory', 'report_file', 'final_disposition', 'current_status_from_sources', 'identified_defects', 'references_to_other_phases']
with open(WORK / 'COMPLETE_PHASE_REGISTER.csv', 'w', encoding='utf-8', newline='') as fh:
    w = csv.writer(fh, lineterminator='\n'); w.writerow(cols)
    for r in out_rows:
        w.writerow([r['phase_identifier'], r['title'], r['original_source_material']['directory'] or '', r['original_source_material']['report_file'] or '',
                    r['final_disposition'], r['current_status_from_sources'], ';'.join(r['identified_defects']), ';'.join(r['references_to_other_phases'])])
# MD
md = ['# Complete phase register - v13 full phase audit', '',
      f"Canonical rows: {len(out_rows)} (phases 1-75 plus 14B-14F and 49A-49Y). Disposition counts: " + ', '.join(f'{k}={v}' for k, v in sorted(summary_counts.items())), '',
      '| Phase | Title | Directory | Disposition | Defects |', '| --- | --- | --- | --- | --- |']
for r in out_rows:
    md.append(f"| {r['phase_identifier']} | {r['title'][:90]} | {r['original_source_material']['directory'] or '-'} | **{r['final_disposition']}** | {', '.join(r['identified_defects']) or '-'} |")
md += ['', 'Non-phase notes: ' + '; '.join(f"{x['label']}={x['disposition']}" for x in register['non_phase_notes'])]
(WORK / 'COMPLETE_PHASE_REGISTER.md').write_text('\n'.join(md) + '\n', encoding='utf-8', newline='\n')
print('rows', len(out_rows)); print(json.dumps(summary_counts, indent=1)); print('written register')
