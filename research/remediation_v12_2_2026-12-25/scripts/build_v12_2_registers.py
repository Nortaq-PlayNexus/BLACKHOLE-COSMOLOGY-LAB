"""Build the v12.2 updated phase register and unresolved-resolution register."""
from __future__ import annotations
import json
import os

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(WORK))
V12_1 = os.path.join(ROOT, 'research', 'remediation_v12_1_2026-12-25', 'PHASE_REGISTER_V12_1.json')
VAL = os.path.join(WORK, 'validation')
os.makedirs(VAL, exist_ok=True)

with open(V12_1, encoding='utf-8') as fh:
    base = json.load(fh)

RES = {
    '29': {'disposition': 'STATUS_RECOVERED_NO_REPORT_R3', 'detail': 'Complete stored Phase 29 status recovered (R3); no report or deliverable file exists. Reassessment: acceleration-cancellation claim false for unprojected derivative; no research/v29 created. Scientific content superseded by v12.1 transport scope (C-029); remaining ideal-tetrad/FLRW vs full transport distinction tracked as U-06.'},
    '49A': {'disposition': 'NOT_A_PHASE_R5', 'detail': 'No task prompt, response, file, git path or archive entry exists; only a prose false positive ("Phase 49 a serious investigation"). No evidence a 49A phase was ever defined.'},
    '49B': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'detail': 'Stored agent response recovered; established torsion-free curvature commutator as A under stated convention; explicitly created no files; superseded by 49Q-49U and torsion-term Phase 73.'},
    '49H': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'detail': 'Stored response states "I cannot complete Phase 49H"; no files; superseded by 49I/49J/49N.'},
    '49K': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'detail': 'Stored response states cannot complete and will not fabricate outputs; no files; superseded by 49N exact matrix.'},
    '49L': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'detail': 'Stored response: not completed as specified; no files; includes hand-derived 30-row H-sector argument later machine-verified in 49N.'},
    '49M': {'disposition': 'ATTEMPTED_NOT_COMPLETED_R3', 'detail': 'Stored response: not completed; no files; same hand-derived 30-row H-sector argument later machine-verified in 49N.'},
    '42': {'disposition': 'MICRO_AVERAGE_CONVENTION_RESOLVED', 'detail': 'v12.2 resolves the former Class D micro-average as a source convention/assumption: fixed-magnitude spin-1/2 gives s_P^2=(hbar n)^2/4 (alpha=kappa/16), unpolarized quantum Casimir 3/4 (alpha=3kappa/16), Poplawski printed 1/8 is an assumed continuum scaling (Hehl et al. 1976 p.409), PBO printed S^2=hbar^2 rho^2/8 is internally 2x the spin-1/2 value in OK normalization. M1-M4 effective homogeneous bounce models remain convention-dependent (alpha=kappa/32 baseline retained by convention).'},
    '43': {'disposition': 'MICRO_AVERAGE_CONVENTION_RESOLVED', 'detail': 'PBO Eq. (4.6)-(4.7) confirmed; PBO p.75 Eq. (4.43) printed S^2=hbar^2 rho^2/8 cannot be reconciled with Eq. (4.6) for |spin|=hbar/2 (which gives hbar^2 rho^2/16) nor with Poplawski-converted hbar^2 rho^2/32; classified as unstated convention/source inconsistency. Derivative-spin equation remains C.'},
    '48': {'disposition': 'CONVENTION_RESOLVED_MICRO_ASSUMPTION', 'detail': 's_P=2 S_OK conversion (B) plus micro-average resolution: 1/8 is an assumption/convention, not a derivation; physical fixed-magnitude value 1/4. OK Eq. (3.31) dotted-index semantics remain C.'},
    '55': {'disposition': 'CONVENTION_RESOLVED_MICRO_ASSUMPTION', 'detail': 'S^2=sigma^2/8 (Def A) / tilde_sigma^2/4 (Def B) unchanged; micro-average alternatives derived/resolved as convention; source micro-action equivalence remains C.'},
    '58': {'disposition': 'SCOPED_UNCHANGED', 'detail': 'Formal FLRW result unchanged; full torsionful/non-ideal transport remains open (U-06).'},
    '59': {'disposition': 'SCOPED_UNCHANGED', 'detail': 'Formal verification unchanged; full torsionful/non-ideal transport remains open (U-06).'},
    '61': {'disposition': 'CONVENTION_RESOLVED_MICRO_ASSUMPTION', 'detail': 'Tensor-normalization conversion factor 4 resolved (B); micro-average 1/8 resolved as source assumption/convention; full source-variable/micro-action equivalence remains C.'},
    '62': {'disposition': 'CONVENTION_RESOLVED_MICRO_ASSUMPTION', 'detail': 'Formal PASS and exponents unchanged; scalar label corrected in v12.1; micro-average 1/8 resolved as source assumption/convention (Hehl et al. 1976 p.409); M1-M4 remain convention-dependent.'},
    '47': {'disposition': 'DIRAC_SOURCE_MODEL_CLOSED', 'detail': 'Dirac-spinor branch closed within Poplawski 2012 Eqs. (11)-(26): temperature law makes continuity exact, a_cr>0, cusp-like bounce with velocity jump v (Eq. 24 verified); curvature distributional at cusp, not a smooth regular bounce. Raw-scaling continuity obstruction removed.'},
    '42_D': {'note': 'see 42'},
}

rows_out = []
for row in base['rows']:
    r = dict(row)
    res = RES.get(str(row['canonical_phase']))
    if res:
        r['v12_2_resolution'] = res
    rows_out.append(r)

dispositions = {}
for r in rows_out:
    d = r.get('v12_2_resolution', {}).get('disposition')
    if d:
        dispositions.setdefault(d, []).append(r['canonical_phase'])

phase_register = {
    'register_id': 'V12_2_PHASE_REGISTER_UPDATE_2026-12-25',
    'basis': 'research/remediation_v12_1_2026-12-25/PHASE_REGISTER_V12_1.json (85 entries)',
    'phase_count': base['phase_count'],
    'status_counts_unchanged': base['status_counts_unchanged'],
    'disposition_counts': {k: len(v) for k, v in dispositions.items()},
    'dispositions': dispositions,
    'rows': rows_out,
}
with open(os.path.join(WORK, 'PHASE_REGISTER_V12_2.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(phase_register, fh, indent=1, ensure_ascii=False)

lines = ['# Updated phase register - v12.2 (resolution dispositions)', '',
         'Baseline: v12.1 `PHASE_REGISTER_V12_1.json` (85 entries; status counts unchanged: PASS 12, PARTIAL 28, C 32, FAIL 6, UNRESOLVED 7). '
         'v12.2 adds resolution/provenance dispositions; the seven previously missing entries are now dispositioned using the 2026-12-21 recovery evidence included in `evidence/missing_phase_recovery_2026-12-21/`.', '',
         '| Disposition | Phases |', '| --- | --- |']
for k, v in sorted(dispositions.items()):
    lines.append('| %s | %s |' % (k, ', '.join(v)))
lines += ['', 'Full machine-readable register: `PHASE_REGISTER_V12_2.json`. Unresolved-item register: `UNRESOLVED_RESOLUTION_REGISTER.json/.md`.']
with open(os.path.join(WORK, 'PHASE_REGISTER_V12_2.md'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

# ---------------------------------------------------------------------------
# Unresolved resolution register
# ---------------------------------------------------------------------------
U = [
    {'id': 'U-01', 'topic': 'Spin micro-average 1/8 vs 1/4 vs 3/4 (former Class D)',
     'former_status': 'D unresolved (v12.1)', 'disposition': 'RESOLVED',
     'resolution': ('Resolved as a source convention/assumption, not an open derivation. Explicit Dirac spinor calculation gives fixed-magnitude '
                    's_P^2=(hbar n)^2/4 (OK/PBO S^2=(hbar n)^2/16). Unpolarized quantum Casimir gives 3/4. Poplawski printed 1/8 is half the '
                    'fixed-magnitude value; Hehl et al. (1976) p.409 explicitly state the random-spin inverse-volume scaling is an assumption. '
                    'PBO printed S^2=hbar^2 rho^2/8 is 2x the fixed-magnitude spin-1/2 value in OK normalization and 4x the Poplawski-converted value. '
                    'Baseline alpha=kappa/32 is retained by convention; M1-M4 remain conditional alternatives.'),
     'evidence': ['scripts/micro_average_derivation.py', 'validation/micro_average_results.json', 'MICRO_AVERAGE_RESOLUTION.md'],
     'remaining': 'none for derivation; convention choice remains with researcher'},
    {'id': 'U-02', 'topic': 'PBO 2017 printed micro value factor-4/factor-2 source inconsistency',
     'former_status': 'D unresolved (v12.1)', 'disposition': 'RESOLVED',
     'resolution': ('Source-level inconsistency identified: PBO Eq. (4.6) with S=(1/2)rho mu and |spin|=hbar/2 implies S^2=hbar^2 rho^2/16, '
                    'not hbar^2 rho^2/8 as printed in Eq. (4.43); after s_P=2S_OK conversion Poplawski gives hbar^2 rho^2/32. PBO p.75 value '
                    'therefore requires an unstated convention (mu^2=hbar^2) or is a factor-2 slip. Do not use as independent derivation.'),
     'evidence': ['validation/micro_average_results.json', 'SPIN_NORMALIZATION_DERIVATION.md (v12.1)'],
     'remaining': 'none; PBO-printed convention retained only as conditional model M3'},
    {'id': 'U-03', 'topic': 'Dirac-spinor branch continuity/thermodynamics and bounce',
     'former_status': 'C: raw radiation scaling violates continuity by 6Hq_D; no bounce numbers', 'disposition': 'RESOLVED',
     'resolution': ('Closed within Poplawski 2012 Eqs. (11)-(26): epsilon=h*T^4, n=h_n T^3, a(T)=(a_r T_r/T)exp(3 alpha h_n^2 T^2/(4h*)), '
                    'T_cr=sqrt(2h*/(3 alpha h_n^2)), a_cr=(a_r T_r)sqrt(3e alpha h_n^2/(2h*)); continuity exact; Friedmann + temperature law give '
                    'velocity jump v=sqrt(32e/243)(h*/h_n)a_rT_r (Eq. 24) verified symbolically/numerically. Bounce is a cusp: da/dt jumps -v to +v, '
                    'd^2a/dt^2 has 2v delta(t); curvature is distributional at the bounce, so NOT a smooth regular bounce. NEC/SEC hold (attractive); DEC violated at bounce.'),
     'evidence': ['scripts/dirac_branch_closure.py', 'validation/dirac_branch_results.json', 'DIRAC_BRANCH_CLOSURE.md'],
     'remaining': 'no complete PDE/stability claim; cusp is not smooth regularity'},
    {'id': 'U-04', 'topic': 'Missing phase records 29, 49A, 49B, 49H, 49K, 49L, 49M',
     'former_status': 'UNRESOLVED (7 entries, v12.1)', 'disposition': 'RESOLVED',
     'resolution': ('Recovery investigation evidence included (curated, unmodified): Phase 29 complete status recovered (R3), no report exists; '
                    '49B/H/K/L/M complete agent responses recovered (R3) showing attempted-not-completed with no files created; 49A has no record (R5) '
                    'and no evidence it was ever a phase. No original report exists; no phase was completed and lost. Later phases 49N and v12.1 supersede.'),
     'evidence': ['evidence/missing_phase_recovery_2026-12-21/', 'scripts/missing_phase_disposition.py', 'validation/missing_phase_disposition_results.json', 'MISSING_PHASE_DISPOSITION.md'],
     'remaining': 'historical scientific claims of attempted phases remain superseded/C as recorded'},
    {'id': 'U-05', 'topic': 'First-principles derivation of torsion elimination / q coefficient from a complete EC action',
     'former_status': 'C', 'disposition': 'NOT_RESOLVED',
     'resolution': ('Not resolved in this pass. The tensor-normalization factor 4 is resolved (s_P=2S_OK, q=kappa S_OK^2=kappa s_P^2/4) and the '
                    'effective coefficient alpha=kappa(hbar c)^2/32 is consistent across Poplawski/Cubero-Poplawski; a complete derivation of the '
                    'torsion-eliminated effective action for the project matter model (including derivative-stress b_(mu alpha)beta and total Noether identity) remains open.'),
     'evidence': ['SPIN_NORMALIZATION_DERIVATION.md (v12.1)'],
     'remaining': 'requires full Einstein-Cartan action/field-equation derivation; not a data gap'},
    {'id': 'U-06', 'topic': 'Full Weyssenhoff/torsionful spin transport and conservation',
     'former_status': 'C (scoped to ideal-tetrad/FLRW in v12.1)', 'disposition': 'NOT_RESOLVED',
     'resolution': ('Not resolved. Ideal-tetrad/FLRW identities remain verified; missing torsion/contortion, non-ideal tetrad, spin-density/temperature '
                    'evolution, derivative-stress b_(mu alpha)beta, total Noether conservation and inhomogeneous terms are listed in v12.1 documentation.'),
     'evidence': ['SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md (v12.1)', 'DEPENDENCY_PROPAGATION_V12_1.json DEP-11'],
     'remaining': 'open theoretical programme'},
    {'id': 'U-07', 'topic': 'Physical degrees of freedom, strong hyperbolicity, constraint propagation of full EC system',
     'former_status': 'C', 'disposition': 'NOT_RESOLVED',
     'resolution': ('Not resolved. H-sector matrices are algebraic selection/projection matrices (ranks 30 and 42; nullities 30 and 18) and not physical DOF counts. '
                    'No complete principal symbol, symmetriser or constraint propagation exists.'),
     'evidence': ['validation/independent_target_checks_v12_1.json T-HSECTOR', 'SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md (v12.1)'],
     'remaining': 'requires full PDE analysis'},
    {'id': 'U-08', 'topic': 'Inhomogeneous collapse/bounce, black-hole interior, horizons/junction conditions',
     'former_status': 'UNRESOLVED (GAP-13)', 'disposition': 'NOT_RESOLVED',
     'resolution': ('Not resolved. No inhomogeneous solution, viability proof, horizon formation or Riemann-Cartan junction conditions exist; Phase 6/7/8 gate remains NO-GO/blocked.'),
     'evidence': ['THEORETICAL_GAPS_ASSESSMENT.md (v12.1) GAP-13'],
     'remaining': 'open research programme; no black-hole interior or baby-universe claim'},
    {'id': 'U-09', 'topic': 'Local database baseline difference (lab.sqlite3)',
     'former_status': 'excluded/blocked in v12', 'disposition': 'RESOLVED_POLICY',
     'resolution': 'Intentional exclusion: database preserved as found in emergency preservation archive (SHA-256 e5c3261e...); no substitute DB; not a scientific defect.',
     'evidence': ['preservation_verification.json (v12.1)', 'DATABASE_HANDLING.md'],
     'remaining': 'none; remains excluded from all public archives'},
    {'id': 'U-10', 'topic': 'Independent human mathematical peer review',
     'former_status': 'not performed', 'disposition': 'EXTERNAL_NOT_PERFORMED',
     'resolution': 'Cannot be performed by the AI agent; remains an external requirement before publication.',
     'evidence': ['publication_readiness_report.md (v12.1)'],
     'remaining': 'requires human reviewer(s) and explicit publication authorization'},
    {'id': 'U-11', 'topic': 'Archive reproducibility, T-62 and regression tests',
     'former_status': 'BLOCKED in v12.0.0; repaired in v12.1', 'disposition': 'RESOLVED',
     'resolution': 'Resolved in v12.1: quarantine record, successor-based T-62, 11-test suite independent of excluded originals, clean-room PASS (6/6 targets, 11/11 tests).',
     'evidence': ['research/remediation_v12_1_2026-12-25/', 'research/publication/release_2026-12-25_v12_1_candidate/clean_room_validation_report.md'],
     'remaining': 'none'},
]
disp_counts = {}
for e in U:
    disp_counts[e['disposition']] = disp_counts.get(e['disposition'], 0) + 1
ureg = {
    'register_id': 'V12_2_UNRESOLVED_RESOLUTION_REGISTER',
    'disposition_counts': disp_counts,
    'entry_count': len(U),
    'entries': U,
}
with open(os.path.join(WORK, 'UNRESOLVED_RESOLUTION_REGISTER.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(ureg, fh, indent=1, ensure_ascii=False)
ulines = ['# Unresolved-item resolution register - v12.2', '',
          'Inventory of every item previously marked unresolved, Class D, C-scoped or missing, with its v12.2 disposition. '
          'Dispositions: RESOLVED (data/convention/derivation/closure resolved), NOT_RESOLVED (genuine open theoretical programme), '
          'RESOLVED_POLICY, EXTERNAL_NOT_PERFORMED.', '',
          '| ID | Topic | Former status | v12.2 disposition |', '| --- | --- | --- | --- |']
for e in U:
    ulines.append('| %s | %s | %s | **%s** |' % (e['id'], e['topic'], e['former_status'], e['disposition']))
ulines += ['', 'Counts: ' + ', '.join('%s=%d' % (k, v) for k, v in sorted(disp_counts.items())), '']
for e in U:
    ulines += ['## %s - %s' % (e['id'], e['topic']), '',
               '- **Former status:** %s' % e['former_status'],
               '- **Disposition:** %s' % e['disposition'],
               '- **Resolution:** %s' % e['resolution'],
               '- **Evidence:** %s' % '; '.join(e['evidence']),
               '- **Remaining:** %s' % e['remaining'], '']
with open(os.path.join(WORK, 'UNRESOLVED_RESOLUTION_REGISTER.md'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(ulines) + '\n')

# ---------------------------------------------------------------------------
# Dependency propagation update DEP-15..DEP-17
# ---------------------------------------------------------------------------
V12_1_DEP = os.path.join(ROOT, 'research', 'remediation_v12_1_2026-12-25', 'DEPENDENCY_PROPAGATION_V12_1.json')
with open(V12_1_DEP, encoding='utf-8') as fh:
    deps_base = json.load(fh)
NEW_DEPS = [
    {'id': 'DEP-15',
     'change': 'Micro-average 1/8 vs 1/4 vs 3/4 resolved as source convention/assumption (U-01); PBO printed S^2=hbar^2 rho^2/8 resolved as source inconsistency (U-02). Fixed-magnitude spin-1/2 gives s_P^2=(hbar n)^2/4 (alpha=kappa/16); unpolarized quantum Casimir gives 3/4 (alpha=3kappa/16); 1/8 is an assumed continuum scaling; baseline alpha=kappa/32 retained by convention.',
     'corrected_in': ['v12.2 micro-average derivation', 'C-033', 'C-034'],
     'affected_phases': ['42', '43', '48', '55', '61', '62'],
     'recalculated': ['Dirac spinor rest-frame calculation |s_vec|=n/2 -> s_P^2=n^2/4; OK/PBO S^2=n^2/16',
                      'orientation averaging preserves <|s|^2> (200000 samples, mean sq length 1.0)',
                      'PBO Eq. (4.43) S^2=hbar^2 rho^2/8 is 2x PBO Eq. (4.6) spin-1/2 value and 4x Poplawski-converted value',
                      'Hehl et al. 1976 p.409 states random-spin scaling is assumed'],
     'outdated_docs_retained': ['research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md §4 (D unresolved)', 'research/remediation_v12_1_2026-12-25/PHASE_REGISTER_V12_1.json'],
     'authoritative_successors': ['research/remediation_v12_2_2026-12-25/MICRO_AVERAGE_RESOLUTION.md', 'validation/micro_average_results.json'],
     'register_ref': 'C-033 / C-034 (U-01, U-02)'},
    {'id': 'DEP-16',
     'change': 'Dirac-spinor branch raw-scaling continuity obstruction (6Hq_D) resolved within Poplawski 2012 Eqs. (11)-(26): temperature law a(T)=(a_r T_r/T)exp(3 alpha h_n^2 T^2/(4h_*)) makes continuity exact; T_cr, a_cr>0, cusp velocity jump v (Eq. 24) verified; cusp has distributional curvature (not smooth regular bounce); NEC/SEC/WEC hold, DEC violated at bounce.',
     'corrected_in': ['v12.2 Dirac branch closure', 'C-035'],
     'affected_phases': ['42', '43', '47', '48', '73', '75'],
     'recalculated': ['symbolic continuity coefficient 0; Eq. (19) Friedmann consistency; Eq. (24) velocity equality',
                      'Standard-Model-like example (g_b=28,g_f=90,kappa=1): T_cr=0.7847606893, a_cr/A=2.1009223490, v/A=2.5558561876, p_eff/rho_eff=3 at bounce',
                      'cusp series a-a_cr ~ v|t-t_b|; da/dt jumps; d^2a/dt^2 has delta; no smooth curvature regularity'],
     'outdated_docs_retained': ['research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md §5 (no bounce numbers claimed)'],
     'authoritative_successors': ['research/remediation_v12_2_2026-12-25/DIRAC_BRANCH_CLOSURE.md', 'validation/dirac_branch_results.json'],
     'register_ref': 'C-035 (U-03)'},
    {'id': 'DEP-17',
     'change': 'Seven missing phase entries (29, 49A, 49B, 49H, 49K, 49L, 49M) dispositioned from the 2026-12-21 recovery evidence: 29 status recovered (R3, no report); 49B/H/K/L/M attempted-not-completed responses recovered (R3, no files); 49A never a phase (R5). Curated local-path-free evidence included; no original report exists or was fabricated; audit counts unchanged.',
     'corrected_in': ['v12.2 missing-phase disposition', 'C-036'],
     'affected_phases': ['29', '49A', '49B', '49H', '49K', '49L', '49M'],
     'recalculated': ['18 curated evidence files SHA-256 verified; no local path hits; checks on recovered messages passed',
                      '7/7 missing entries dispositioned; 5 attempted-not-completed + 1 status-only + 1 not-a-phase',
                      'phase register 85 rows, status counts unchanged 12/28/32/6/7'],
     'outdated_docs_retained': ['research/remediation_v12_1_2026-12-25/PHASE_AUDIT_LIMITATIONS_85.md (UNRESOLVED 7)'],
     'authoritative_successors': ['research/remediation_v12_2_2026-12-25/MISSING_PHASE_DISPOSITION.md', 'evidence/missing_phase_recovery_2026-12-21/', 'validation/missing_phase_disposition_results.json'],
     'register_ref': 'C-036 (U-04)'},
]
deps_all = list(deps_base['entries']) + NEW_DEPS
dep_reg = {
    'register_id': 'V12_2_DEPENDENCY_PROPAGATION_2026-12-25',
    'description': 'v12.1 DEP-01..DEP-14 carried forward; DEP-15..DEP-17 record v12.2 resolutions.',
    'carried_forward': [e['id'] for e in deps_base['entries']],
    'new_in_v12_2': [e['id'] for e in NEW_DEPS],
    'entry_count': len(deps_all),
    'entries': deps_all,
}
with open(os.path.join(WORK, 'DEPENDENCY_PROPAGATION_V12_2.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(dep_reg, fh, indent=1, ensure_ascii=False)
dlines = ['# Dependency propagation register - v12.2', '',
          'DEP-01..DEP-14 are carried forward from `research/remediation_v12_1_2026-12-25/DEPENDENCY_PROPAGATION_V12_1.json`. '
          'New entries DEP-15..DEP-17 record the v12.2 resolutions.', '']
for e in NEW_DEPS:
    dlines += ['## %s' % e['id'], '',
               '- **Change:** %s' % e['change'],
               '- **Corrected in:** %s' % ', '.join(e['corrected_in']),
               '- **Affected phases:** %s' % ', '.join(e['affected_phases']),
               '- **Recalculated/verified:** %s' % '; '.join(e['recalculated']),
               '- **Outdated docs retained:** %s' % '; '.join(e['outdated_docs_retained']),
               '- **Authoritative successors:** %s' % '; '.join(e['authoritative_successors']),
               '- **Register ref:** %s' % e['register_ref'], '']
with open(os.path.join(WORK, 'DEPENDENCY_PROPAGATION_V12_2.md'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(dlines) + '\n')

summary = {'phase_rows': len(rows_out), 'status_counts_unchanged': base['status_counts_unchanged'],
           'phase_disposition_counts': phase_register['disposition_counts'],
           'unresolved_entries': len(U), 'unresolved_disposition_counts': disp_counts,
           'dependency_entries': len(deps_all), 'new_dependency_ids': [e['id'] for e in NEW_DEPS]}
with open(os.path.join(VAL, 'registers_v12_2_summary.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(summary, fh, indent=1)
print(json.dumps(summary, indent=1))
