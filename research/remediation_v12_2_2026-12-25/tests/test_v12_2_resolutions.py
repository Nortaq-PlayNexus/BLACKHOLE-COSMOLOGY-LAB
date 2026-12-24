"""v12.2 resolution regression tests (read-only; runnable from extracted archive)."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / 'research' / 'remediation_v12_2_2026-12-25'
VAL = WORK / 'validation'
EVID = WORK / 'evidence' / 'missing_phase_recovery_2026-12-21'


def load(p: Path):
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def test_environment_matches_requirements_manifest():
    import numpy
    import pytest
    import scipy
    import sympy
    req = load(WORK / 'requirements_manifest.json')
    dd = req['direct_dependencies']
    td = req['transitive_dependencies_installed_by_pip']
    assert req['python'] == sys.version.split()[0]
    assert dd['sympy'] == sympy.__version__
    assert dd['numpy'] == numpy.__version__
    assert dd['scipy'] == scipy.__version__
    assert dd['pytest'] == pytest.__version__
    assert td['mpmath'] == __import__('mpmath').__version__


def test_micro_average_resolution():
    d = load(VAL / 'micro_average_results.json')
    assert d['pass'] is True
    assert d['dirac_spinor']['states']['up']['s_vec_sq_over_n_sq'] == '1/4'
    assert d['dirac_spinor']['states']['down']['s_vec_sq_over_n_sq'] == '1/4'
    assert d['dirac_spinor']['states']['x+']['s_vec_sq_over_n_sq'] == '1/4'
    assert d['normalizations']['poplawski_fixed_magnitude_spin_half']['s2_pop'] == 'hbar**2*n**2/4'
    assert d['normalizations']['pbo_ok_fixed_magnitude_spin_half']['S2_ok'] == 'hbar**2*n**2/16'
    assert d['normalizations']['poplawski_converted_to_ok']['S2_ok_converted'] == 'hbar**2*n**2/32'
    assert d['normalizations']['ratios'] == {'pop_printed_1_8': 1, 'fixed_magnitude_pop': 2, 'pbo_printed_for_S': 4, 'unpolarized_quantum': 6}
    assert d['resolution']['resolved_classification'] == 'RESOLVED_AS_SOURCE_CONVENTION_ASSUMPTION'
    assert 'assume' in d['source_statement']['quote'].lower()


def test_orientation_averaging_preserves_magnitude():
    d = load(VAL / 'micro_average_results.json')['orientation_averaging']
    assert d['pass'] is True
    assert d['samples'] == 200000
    assert abs(d['mean_squared_length'] - 1.0) < 1e-12
    assert d['max_abs_mean_component'] < 0.01


def test_dirac_branch_closure():
    d = load(VAL / 'dirac_branch_results.json')
    assert d['pass'] is True
    s = d['symbolic']
    assert s['continuity_holds_identically'] is True
    assert s['eq19_H2_matches_friedmann'] is True
    assert s['eq24_velocity_check'] is True
    assert s['continuity_coefficient'] == '0'
    assert s['T_cr_over_T_st'] == 'sqrt(6)/3'
    assert s['rho_eff_over_p_eff_at_cr'] == '1/3'
    n = d['numeric_example']
    assert abs(n['T_cr'] - 0.7847606892775505) < 1e-12
    assert abs(n['a_cr_over_A'] - 2.1009223489748683) < 1e-12
    assert abs(n['v_from_friedmann_over_A'] - 2.5558561876093435) < 1e-12
    assert n['v_match_rel_error'] < 1e-12
    assert abs(n['p_eff_over_rho_eff_at_cr'] - 3.0) < 1e-12
    assert n['NEC_at_cr'] > 0 and n['SEC_at_cr'] > 0


def test_dirac_cusp_not_smooth():
    d = load(VAL / 'dirac_branch_results.json')
    c = d['cusp']
    assert c['t_linear_coefficient_at_eta_cr'] == '0'
    assert c['a_linear_coefficient_at_eta_cr'] == '0'
    assert d['numeric_example']['cusp_slope_rel_error'] < 1e-9
    joined = ' '.join(d['resolution']['key_results']).lower()
    assert 'cusp' in joined and 'distributional' in joined and 'not a smooth' in joined
    assert 'dec violated' in joined


def test_missing_phase_disposition_results():
    d = load(VAL / 'missing_phase_disposition_results.json')
    assert d['pass'] is True
    assert d['manifest_hashes_verified'] is True
    assert d['local_path_hits'] == []
    phases = d['phases']
    assert set(phases) == {'29', '49A', '49B', '49H', '49K', '49L', '49M'}
    assert phases['29']['disposition'] == 'STATUS_RECOVERED_NO_REPORT_R3'
    assert phases['49A']['disposition'] == 'NOT_A_PHASE_R5'
    for p in ['49B', '49H', '49K', '49L', '49M']:
        assert phases[p]['disposition'] == 'ATTEMPTED_NOT_COMPLETED_R3'
    assert d['summary']['original_reports_exist'] == 0
    assert d['summary']['dispositioned'] == 7


def test_curated_evidence_manifest():
    man = load(EVID / 'CURATION_MANIFEST.json')
    assert man['file_count'] == 18
    for e in man['files']:
        p = EVID / e['path']
        assert p.is_file()
        data = p.read_bytes()
        assert len(data) == e['bytes']
        assert hashlib.sha256(data).hexdigest() == e['sha256']
    readme = (EVID / 'README.md').read_text(encoding='utf-8')
    assert 'curated' in readme.lower() and 'not redistributed' in readme.lower()


def test_phase_register_v12_2():
    d = load(WORK / 'PHASE_REGISTER_V12_2.json')
    assert d['phase_count'] == 85 and len(d['rows']) == 85
    assert d['status_counts_unchanged'] == {'PARTIAL': 28, 'C': 32, 'UNRESOLVED': 7, 'PASS': 12, 'FAIL': 6}
    rows = {r['canonical_phase']: r for r in d['rows']}
    for p in ['29', '49A', '49B', '49H', '49K', '49L', '49M']:
        assert 'v12_2_resolution' in rows[p], p
    assert rows['49A']['v12_2_resolution']['disposition'] == 'NOT_A_PHASE_R5'
    assert rows['49B']['v12_2_resolution']['disposition'] == 'ATTEMPTED_NOT_COMPLETED_R3'
    for p in ['42', '43', '48', '55', '61', '62']:
        assert 'v12_2_resolution' in rows[p], p
    assert d['disposition_counts']['ATTEMPTED_NOT_COMPLETED_R3'] == 5
    assert d['disposition_counts']['NOT_A_PHASE_R5'] == 1
    assert d['disposition_counts']['STATUS_RECOVERED_NO_REPORT_R3'] == 1


def test_unresolved_resolution_register():
    d = load(WORK / 'UNRESOLVED_RESOLUTION_REGISTER.json')
    assert d['entry_count'] == 11 and len(d['entries']) == 11
    assert d['disposition_counts'] == {'RESOLVED': 5, 'NOT_RESOLVED': 4, 'RESOLVED_POLICY': 1, 'EXTERNAL_NOT_PERFORMED': 1}
    e = {x['id']: x for x in d['entries']}
    for i in ['U-01', 'U-02', 'U-03', 'U-04', 'U-11']:
        assert e[i]['disposition'] == 'RESOLVED', i
    for i in ['U-05', 'U-06', 'U-07', 'U-08']:
        assert e[i]['disposition'] == 'NOT_RESOLVED', i
    assert e['U-09']['disposition'] == 'RESOLVED_POLICY'
    assert e['U-10']['disposition'] == 'EXTERNAL_NOT_PERFORMED'


def test_dependency_register_v12_2():
    d = load(WORK / 'DEPENDENCY_PROPAGATION_V12_2.json')
    assert d['entry_count'] == 17
    ids = [x['id'] for x in d['entries']]
    assert ids == ['DEP-%02d' % i for i in range(1, 18)]
    deps = {x['id']: x for x in d['entries']}
    assert 'source convention/assumption' in deps['DEP-15']['change']
    assert 'temperature law' in deps['DEP-16']['change']
    assert '49A never a phase' in deps['DEP-17']['change']


def test_required_documentation_statements():
    micro = (WORK / 'MICRO_AVERAGE_RESOLUTION.md').read_text(encoding='utf-8')
    assert 'RESOLVED' in micro and 'assumption' in micro.lower() and '1/8' in micro and '1/4' in micro
    assert 'PBO Eq. (4.43) is internally inconsistent' in micro
    dirac = (WORK / 'DIRAC_BRANCH_CLOSURE.md').read_text(encoding='utf-8')
    assert 'cusp' in dirac.lower() and 'distributional' in dirac.lower() and 'not a smooth' in dirac.lower()
    assert 'T_cr' in dirac and 'a_cr' in dirac and 'DEC violated' in dirac
    miss = (WORK / 'MISSING_PHASE_DISPOSITION.md').read_text(encoding='utf-8')
    assert 'R3' in miss and 'R5' in miss and 'no original report' in miss.lower()
    rep = (WORK / 'V12_2_RESOLUTION_REPORT.md').read_text(encoding='utf-8')
    assert 'U-01' in rep and 'U-05' in rep and 'NOT_RESOLVED' in rep
    readme = (WORK / 'README.md').read_text(encoding='utf-8')
    assert 'run_validation_v12_2.py' in readme


def test_no_local_paths_in_v12_2_workspace_and_evidence():
    bad = ['C:' + '/Users', 'C:' + '\\Users', 'PRESERVATION' + '_BLACKHOLE', 'AppData' + '/Local/Temp', 'AppData' + '\\Local\\Temp', 'Play' + 'Nexus']
    path_patterns = [re.compile(r'[A-Za-z]:[\\/]{1,2}Users'), re.compile(r'[A-Za-z]:[\\/]{1,2}Windows'), re.compile(r'AppData[\\/]{1,2}Local')]
    exts = {'.md', '.py', '.json', '.txt', '.csv'}
    checked = 0
    for p in WORK.rglob('*'):
        if p.is_file() and p.suffix.lower() in exts:
            checked += 1
            text = p.read_text(encoding='utf-8', errors='replace')
            for b in bad:
                assert b not in text, (str(p.relative_to(WORK)), b)
            for pat in path_patterns:
                assert pat.search(text) is None, (str(p.relative_to(WORK)), pat.pattern)
            assert '\x00' not in text, str(p)
    assert checked >= 35
