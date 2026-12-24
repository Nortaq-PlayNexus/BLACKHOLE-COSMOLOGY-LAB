"""v13 full-phase audit regression tests (work in repository or extracted archive)."""
from __future__ import annotations
import hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / 'research' / 'full_phase_audit_2026-12-25'
VAL = WORK / 'validation'


def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def test_complete_phase_register_complete():
    r = load(WORK / 'COMPLETE_PHASE_REGISTER.json')
    rows = r['rows']
    assert r['canonical_phase_count'] == 104 and len(rows) == 104
    labels = [x['phase_identifier'] for x in rows]
    assert len(set(labels)) == 104
    allowed = {'PASS', 'PASS_WITH_LIMITATIONS', 'RECONSTRUCTED_AND_VERIFIED', 'PARTIAL', 'BLOCKED', 'NOT_COMPLETED', 'NOT_FOUND', 'NOT_APPLICABLE', 'UNRESOLVED'}
    assert all(x['final_disposition'] in allowed for x in rows)
    counts = {}
    for x in rows:
        counts[x['final_disposition']] = counts.get(x['final_disposition'], 0) + 1
    assert counts == r['disposition_counts']
    assert counts.get('RECONSTRUCTED_AND_VERIFIED') == 3
    assert {x['label'] for x in r['non_phase_notes']} == {'2A', '51A-51J', '14A'}


def test_every_phase_has_required_fields_and_dependencies_resolve():
    r = load(WORK / 'COMPLETE_PHASE_REGISTER.json')
    labels = {x['phase_identifier'] for x in r['rows']}
    missing_dirs = sorted([x['phase_identifier'] for x in r['rows'] if not x['original_source_material']['directory_exists']])
    assert missing_dirs == ['1', '29', '49A', '49B', '49H', '49K', '49L', '49M']
    for x in r['rows']:
        for key in ['title', 'research_question', 'mathematical_and_physical_assumptions', 'equations_and_derivations',
                    'input_dependencies', 'output_artifacts', 'scripts', 'tests', 'references_to_other_phases',
                    'current_status_from_sources', 'identified_defects', 'reconstruction_requirements', 'validation_evidence',
                    'final_disposition', 'disposition_rationale']:
            assert key in x, (x['phase_identifier'], key)
        assert x['title'] and x['disposition_rationale']
        for d in x['input_dependencies']:
            assert d in labels, (x['phase_identifier'], d)


def test_phase49a_correction():
    r = {x['phase_identifier']: x for x in load(WORK / 'COMPLETE_PHASE_REGISTER.json')['rows']}
    assert r['49A']['final_disposition'] == 'NOT_COMPLETED'
    assert 'attempted' in r['49A']['disposition_rationale'].lower()
    ev = (WORK / 'reconstructed' / 'phase49a_primary_evidence.md').read_text(encoding='utf-8')
    assert 'cannot honestly complete Phase 49' in ev
    assert 'No Phase 49 files were created' in ev
    assert '528e134f96966f50a47fdda508e998e2ec6206bfce07e8c0ee73a1cb6d1be0b8' in ev
    assert 'NOT_A_PHASE_R5' in ev
    d = load(VAL / 'DEFECT_AND_REPAIR_REGISTER.json')
    d8 = {x['id']: x for x in d['defects']}['D-008']
    assert d8['status'] == 'REPAIRED' and 'NOT_A_PHASE' in d8['original_defect']


def test_reconstructed_phases_and_reconstruction_log():
    r = {x['phase_identifier']: x for x in load(WORK / 'COMPLETE_PHASE_REGISTER.json')['rows']}
    for p in ['52', '54', '62']:
        assert r[p]['final_disposition'] == 'RECONSTRUCTED_AND_VERIFIED'
    log = load(WORK / 'PHASE_RECONSTRUCTION_LOG.json')
    assert set(log['reconstructed_phases']) == {'52', '54', '62'}
    assert log['clean_legacy_reconstructions']['7']['pass'] is True


def test_defect_register_counts_and_closure():
    d = load(VAL / 'DEFECT_AND_REPAIR_REGISTER.json')
    c = d['counts']
    assert c['total_discovered'] == 24 and c['repaired'] == 20 and c['confirmed_limitation'] == 3 and c['resolved_policy'] == 1 and c['remaining_actionable'] == 0
    assert len(d['defects']) == 24
    for x in d['defects']:
        for k in ['original_defect', 'evidence', 'root_cause', 'correction', 'files_affected', 'verification', 'status', 'remaining']:
            assert k in x and x[k], (x['id'], k)
    statuses = {x['status'] for x in d['defects']}
    assert statuses <= {'REPAIRED', 'CONFIRMED_LIMITATION', 'RESOLVED_POLICY'}


def test_independent_math_audit_all_pass():
    m = load(VAL / 'INDEPENDENT_MATH_AUDIT.json')
    assert m['summary']['status'] == 'ALL PASS' and m['summary']['total'] == 11 and m['summary']['passed'] == 11
    for k in ['MATH-01_normalization_dirac_pbo', 'MATH-02_flrw_transport_scaling', 'MATH-03_h_sector_selection_matrices',
              'MATH-04_49s_torsion_any_connection', 'MATH-05_49x_hessian_stationarity', 'MATH-06_spin_fluid_bounce',
              'MATH-07_dirac_branch_closure_cusp', 'MATH-08_phase46_counterexample', 'MATH-09_causal_bound_incompatibility',
              'MATH-10_closed_turn_inequality', 'MATH-11_phase49a_primary_export']:
        assert m['checks'][k]['pass'] is True, k


def test_legacy_reconstructed_validation_all_pass():
    v = load(VAL / 'RECONSTRUCTED_LEGACY_VALIDATION.json')
    assert v['summary'] == {'phases_checked': 6, 'passed': 6, 'failed': 0}
    for p in ['7', '9', '10', '11', '12', '13']:
        assert v['phases'][p]['pass'] is True
    assert v['phases']['7']['manifest_files'] == 10 and (v['phases']['7']['zenodo_compare_count'] == 14)


def test_test_coverage_register_and_sandbox_runs():
    tc = load(VAL / 'TEST_COVERAGE_REGISTER.json')
    tr = tc['phase_test_runs']
    assert tr['root_tests']['returncode'] == 0 and tr['pytest_v3']['passed'] == 4 and tr['pytest_v4']['passed'] == 14
    assert tr['pytest_v5']['passed'] == 20 and tr['pytest_v15']['passed'] == 5 and tr['pytest_v12_2']['passed'] == 12
    assert sum(tr['pytest_v14d_' + x]['passed'] for x in ['averaging_tests', 'bounce_causal_boundary_tests', 'nonzero_spin_tests']) == 11
    assert all(v.get('failed', 0) == 0 for k, v in tr.items() if k not in ('pytest_v12_1',) and not k.startswith('pytest_v14d'))
    assert 'NOT_APPLICABLE_IN_REPO_TREE' in tr['pytest_v12_1']['repository_tree_applicability']
    assert len(tc['rows']) == 104


def test_cross_phase_dependency_audit():
    c = load(WORK / 'CROSS_PHASE_DEPENDENCY_AUDIT.json')
    assert c['summary']['all_pass'] is True and c['checks']['canonical_rows_104'] is True
    assert c['checks']['all_dependency_refs_resolve'] is True and c['checks']['math_audit_all_pass'] is True
    assert len(c['superseded_contradictions_register']) >= 8


def test_source_verification_register():
    s = load(WORK / 'SOURCE_VERIFICATION_REGISTER.json')
    assert len(s['sources']) >= 9 and all(x['verified'] for x in s['sources'])
    assert any(x['id'] == 'S-HEHL1976' for x in s['sources'])
    assert len(s['source_conflict_resolutions']) == 4
    assert any('49A' in x['conflict'] and 'NOT_COMPLETED' in x['resolution'] for x in s['source_conflict_resolutions'])


def test_scientific_claims_and_checklist():
    sc = load(WORK / 'SCIENTIFIC_CLAIMS_AND_LIMITATIONS.json')
    assert len(sc['established']) >= 10 and len(sc['speculative_or_unestablished']) >= 5
    joined = ' '.join(sc['speculative_or_unestablished']).lower()
    for term in ['u-05', 'u-06', 'u-07', 'u-08', 'black-hole', 'strong hyperbolicity']:
        assert term in joined, term
    cl = load(VAL / 'FINAL_ZERO_ISSUE_CHECKLIST.json')
    assert all(v['status'] == 'PASS' for v in cl['criteria'].values())
    assert cl['engineering_clean'] is True and cl['scientific_completeness'].startswith('NOT_COMPLETE')
    assert cl['defect_counts']['remaining_actionable'] == 0


def test_v13_harness_has_no_hardcoded_path_dependencies():
    pats = [re.compile(r"Path\(['\"][A-Za-z]:[\\/]"), re.compile(r"open\(['\"][A-Za-z]:[\\/]")]
    bad = []
    for p in (WORK / 'scripts').glob('*.py'):
        t = p.read_text(encoding='utf-8')
        for pat in pats:
            if pat.search(t):
                bad.append(p.name)
    assert not bad, bad
    # Workspace has no NUL text files
    for p in WORK.rglob('*'):
        if p.is_file() and p.suffix.lower() in {'.json', '.md', '.py', '.txt', '.csv'}:
            assert b'\x00' not in p.read_bytes(), str(p)
