"""Automated regression tests for the 2026-12-25 remediation package.

Read-only tests against archived artifacts and validation outputs. They do not
touch the original database and do not modify repository files.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / 'research' / 'remediation_integrity_2026-12-25'
VAL = WORK / 'validation'
V62 = ROOT / 'research' / 'v62_spin_normalization_audit'


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_phase62_original_corrupt_artifacts_unchanged():
    j = V62 / 'phase62_symbolic_results.json'
    data = j.read_bytes()
    assert len(data) == 301 and set(data) == {0}
    assert sha256(j) == '1386bff17a8c6c42bc4a3e0d13b31ba158bfbcbf941a5e0b22c6bed8cc6a4a0b'
    s = V62 / 'phase62_symbolic_verification.py'
    text = s.read_text(encoding='utf-8')
    assert 'if False' in text and '"-6"' in text
    assert sha256(s) == '2cceebe80e3ec417719d569355542dab7e38c7ae8a8ac46e6965e2d9ad088344'


def test_phase62_successor_is_clean_and_correct():
    s = V62 / 'phase62_symbolic_verification_successor_2026-12-21.py'
    text = s.read_text(encoding='utf-8')
    assert 'if False' not in text
    assert '"-6"' not in text and "'-6'" not in text
    data = json.loads((V62 / 'phase62_symbolic_results_successor_2026-12-21.json').read_text(encoding='utf-8'))
    assert data['normalization']['S_squared_equals_sigma_squared_over_8'] is True
    assert data['normalization']['S_squared_equals_tilde_sigma_squared_over_4'] is True
    ex = data['scaling']['computed_exponents']
    assert set(ex) == {'plus_minus_minus_minus', 'minus_plus_plus_plus'}
    for v in ex.values():
        assert (v['S_lower'], v['S_upper'], v['S_squared'], v['sigma']) == ('-1', '-5', '-6', '-3')


def test_independent_target_checks_all_pass():
    data = json.loads((VAL / 'independent_target_checks.json').read_text(encoding='utf-8'))
    assert data['summary']['status'] == 'ALL PASS'
    assert data['summary']['passed'] == 6 and data['summary']['failed'] == 0
    s = data['sections']
    assert s['T-HSECTOR']['frenkel_checks']['rank_30'] and s['T-HSECTOR']['frenkel_checks']['nullity_30']
    assert s['T-HSECTOR']['restricted_checks']['rank_42'] and s['T-HSECTOR']['restricted_checks']['nullity_18']
    assert s['T-SPIN']['identity']['full_DuS_equals_weyssenhoff_rhs']
    assert s['T-SPIN']['random_tests']['max_tensor_residual'] < 1e-10
    assert s['T-62']['normalization']['pass'] and s['T-62']['exponents_match']
    assert s['T-49S']['49S']['symmetric_projection_zero']
    assert s['T-52']['plus_minus_minus_minus']['lower_divergence_is_dot_plus_H']


def test_theoretical_gap_checks_recorded():
    data = json.loads((VAL / 'theoretical_gap_checks.json').read_text(encoding='utf-8'))
    gaps = data['gaps']
    assert len(gaps) == 9
    assert gaps['GAP-11_12_flrw_bounce']['checks']['numerical_reproduction']['matches_known_reference'] is True
    assert gaps['GAP-04_05_06_noether_belinfante']['checks']['belinfante_improved_symmetric'] is True
    assert gaps['GAP-07_spin_normalization_chain']['checks']['sigma_sq_equals_hbarc_n_squared_if_S2_equals_s2'] is True


def test_phase_audit_register_counts():
    data = json.loads((VAL / 'phase_audit_final.json').read_text(encoding='utf-8'))
    assert data['phase_count'] == 85
    counts = data['status_counts']
    assert counts.get('PASS') == 12 and counts.get('FAIL') == 6 and counts.get('UNRESOLVED') == 7
    rows = {r['canonical_phase']: r for r in data['rows']}
    assert rows['29']['final_status'] == 'UNRESOLVED'
    assert rows['49S']['final_status'] == 'FAIL'
    assert rows['52']['final_status'] == 'FAIL'
    assert rows['54']['final_status'] == 'FAIL'
    assert rows['62']['final_status'] == 'PASS'
    assert rows['49N']['final_status'] == 'PASS'


def test_dependency_register_present():
    data = json.loads((VAL / 'dependency_propagation.json').read_text(encoding='utf-8'))
    assert len(data['entries']) == 7
    ids = {e['id'] for e in data['entries']}
    assert {'DEP-01', 'DEP-02', 'DEP-03', 'DEP-05', 'DEP-06', 'DEP-07'} <= ids


def test_no_local_paths_in_public_remediation_docs_and_scripts():
    checked = []
    for rel in ['README.md', 'PHASE_AUDIT_15_75.md', 'DEPENDENCY_PROPAGATION.md', 'THEORETICAL_GAPS_ASSESSMENT.md',
                'FINAL_REMEDIATION_REPORT_2026-12-25.md', 'scripts/independent_target_checks.py', 'scripts/theoretical_gap_checks.py']:
        p = WORK / rel
        if p.is_file():
            checked.append(rel)
            t = p.read_text(encoding='utf-8', errors='replace')
            assert not re.search(r'[A-Za-z]:[\\/]Users[\\/]', t), rel
            assert 'PRESERVATION_BLACKHOLE' not in t, rel
    assert checked
