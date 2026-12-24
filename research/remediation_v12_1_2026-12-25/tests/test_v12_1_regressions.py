"""v12.1 regression tests (read-only; run from an extracted release archive).

No test requires the corrupt Phase 62 originals: they are described by the
quarantine record and verified only if present. Tests do not touch any database
and do not modify repository files.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / 'research' / 'remediation_v12_1_2026-12-25'
VAL = WORK / 'validation'
V62 = ROOT / 'research' / 'v62_spin_normalization_audit'
HIST = ROOT / 'research' / 'archive_history' / 'v10_phases_15_28'


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load(path: Path):
    with open(path, encoding='utf-8') as fh:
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
    assert req['reproduction_command'].startswith('python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/')


def test_v10_archive_history_present_and_intact():
    zpath = HIST / 'BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip'
    assert zpath.is_file()
    assert zpath.stat().st_size == 773910
    assert sha256(zpath) == 'ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c'
    manifest = load(HIST / 'manifest.json')
    assert manifest['payload_file_count'] == 39
    # The published v10 archive (SHA-256 above) was sanitized after its manifest was
    # built: 4 members have local paths replaced by <HOME>, shortening each by 12 bytes.
    sanitized = {
        'research/v16/CONTINUOUS_RESEARCH_STATE.md': ('ca90d17e67f088cac1d2db577342d662d0850938139ebfca5c5b269f73cc77bb', 5825),
        'research/v25/phase25_report.md': ('4a40025802476511a82c228ed59b76c272cf0e7a067ac4e79d7df72d61df6a75', 2628),
        'research/v26/obukhov_korotky_local_pdf_audit.md': ('681ade97c4e5d70d26a5da168fdd766f8b2bab05ea51e541f4f5588230fad290', 753),
        'research/v28/phase28_report.md': ('066ce81b94e1f8dfafc54d7feec0c57b06f1fad5dbe3effd91e9064453ca6a6a', 1288),
    }
    with zipfile.ZipFile(zpath) as zf:
        names = sorted(zf.namelist())
        assert len(names) == 39
        expected = {e['path']: e for e in manifest['payload']}
        assert set(names) == set(expected)
        for n in names:
            data = zf.read(n)
            if n in sanitized:
                sha, size = sanitized[n]
                assert len(data) == size == expected[n]['bytes'] - 12, n
                assert hashlib.sha256(data).hexdigest() == sha, n
                assert b'<HOME>' in data and (b'C:' + b'/Users') not in data and (b'C:' + b'\\Users') not in data, n
            else:
                assert len(data) == expected[n]['bytes'], n
                assert hashlib.sha256(data).hexdigest() == expected[n]['sha256'], n
        assert any(n.startswith('research/v15/') for n in names)
        assert any(n.startswith('research/v28/') for n in names)
    readme = (HIST / 'README.md').read_text(encoding='utf-8')
    assert '10.5281/zenodo.25448271' in readme
    assert '15-28' in readme


def test_phase62_quarantine_record_and_successor_clean():
    qr = load(WORK / 'PHASE62_QUARANTINE_RECORD.json')
    recs = {Path(o['path_in_repository']).name: o for o in qr['originals']}
    assert set(recs) == {'phase62_symbolic_results.json', 'phase62_symbolic_verification.py'}
    for name, rec in recs.items():
        p = V62 / name
        if p.exists():
            assert p.stat().st_size == rec['bytes'], name
            assert sha256(p) == rec['sha256'], name
        else:
            assert rec['public_archive_status'] == 'excluded from public release archives', name
    src = (V62 / 'phase62_symbolic_verification_successor_2026-12-21.py').read_text(encoding='utf-8')
    assert 'if False' not in src
    assert '"-6"' not in src and "'-6'" not in src
    data = load(V62 / 'phase62_symbolic_results_successor_2026-12-21.json')
    assert data['normalization']['S_squared_equals_sigma_squared_over_8'] is True
    assert data['normalization']['S_squared_equals_tilde_sigma_squared_over_4'] is True
    for v in data['scaling']['computed_exponents'].values():
        assert (v['S_lower'], v['S_upper'], v['S_squared'], v['sigma']) == ('-1', '-5', '-6', '-3')


def test_independent_target_checks_all_pass():
    data = load(VAL / 'independent_target_checks_v12_1.json')
    assert data['summary']['status'] == 'ALL PASS'
    assert data['summary']['total'] == 6 and data['summary']['passed'] == 6 and data['summary']['failed'] == 0
    s = data['sections']
    assert set(s) == {'T-HSECTOR', 'T-62', 'T-49S', 'T-52', 'T-SPIN', 'T-54'}
    h = s['T-HSECTOR']
    assert h['frenkel']['rank'] == 30 and h['frenkel']['nullity'] == 30
    assert h['restricted']['rank'] == 42 and h['restricted']['nullity'] == 18
    assert h['frenkel']['matrix_is_selection_identity_block_up_to_permutation'] is True
    assert h['restricted']['transport_fixed_columns_count'] == 12
    assert 'selection/projection' in h['interpretation'].lower()
    assert 'do not count physical degrees of freedom' in h['interpretation'].lower()
    assert s['T-62']['pass'] and s['T-62']['originals_ok'] and s['T-62']['successor']['archived_exponents_match_independent']
    assert s['T-49S']['symmetric_projection_identically_zero'] is True
    assert s['T-52']['plus_minus_minus_minus']['div_lower_equals_dot_plus_H'] is True
    assert s['T-52']['plus_minus_minus_minus']['div_upper_equals_dot_plus_5H'] is True
    assert s['T-SPIN']['full_equals_weyssenhoff'] is True
    assert s['T-54']['pass'] is True


def test_normalization_results():
    d = load(VAL / 'normalization_results.json')
    assert d['classification_factor4']['answer'].startswith('B')
    assert d['effective_corrections']['equal'] is True
    assert d['effective_corrections']['q_poplawski_kappa_over_4_s2'] == 'S2*kappa'
    assert d['torsion_conversion']['with_c_equals_1'] == '-2*S_ik'
    mc = d['micro_conventions']
    assert {k: v['alpha_over_baseline'] for k, v in mc.items()} == {
        'poplawski_2016_spin_fluid': '1',
        'pbo_2017_printed_fermion_average': '4',
        'fixed_magnitude_spin_half_classical': '2',
        'unpolarized_quantum_spin_half_casimir': '6',
        'dirac_spinor_branch_cubero_poplawski': '18',
    }
    assert mc['poplawski_2016_spin_fluid']['S2_OK_converted'] == 'hbar_c**2*n_f**2/32'
    assert mc['poplawski_2016_spin_fluid']['sigma_A_squared'] == 'hbar_c**2*n_f**2/4'
    assert d['micro_discrepancy']['quotient_pbo_printed_S2_over_poplawski_converted_S2'] == '4'
    assert d['micro_discrepancy']['classification'].startswith('D')
    assert len(d['conversion_table']) >= 6


def test_cosmology_models_per_convention():
    import math
    d = load(VAL / 'cosmology_models_results.json')
    assert d['symbolic']['continuity_residual_zero'] is True
    assert d['symbolic']['small_a_limit_a6_H2'] == '-alpha*kappa*n0**2/3'
    assert d['dirac_branch']['residual_equals_6H_qD'] is True
    models = d['models']
    assert len(models) == 4
    expected_c = [1 / 32, 1 / 16, 1 / 8, 3 / 16]
    expected_ab = [0.2, 0.282842712474619, 0.4, 0.4898979485566356]
    expected_nec = [-416.6666666667, -104.1666666667, -26.0416666667, -11.5740740741]
    for m, c, ab, nec in zip(models, expected_c, expected_ab, expected_nec):
        assert abs(m['coefficient_c_q_over_kappa_hbarc2_n2'] - c) < 1e-15
        q0 = m['benchmark_parameters']['q0']
        assert abs(q0 - 0.04 * c / (1 / 32)) < 1e-12
        ab_derived = math.sqrt(q0 / m['benchmark_parameters']['rho_r0'])
        assert abs(m['a_bounce_analytic'] - ab_derived) < 1e-12
        assert abs(m['a_bounce_analytic'] - ab) < 1e-8
        assert abs(m['a_bounce_ode'] - ab) < 1e-7
        assert abs(m['t_bounce_quadrature'] - m['t_bounce_ode']) < 1e-8
        assert m['a_ddot_at_bounce'] > 0
        assert m['bounce_condition_4q_gt_rho_plus_3p_at_bounce'] is True
        assert abs(m['torsion_contribution']['q_over_rho_at_bounce'] - 1.0) < 1e-12
        assert m['minimum_scale_factor'] == m['a_bounce_analytic']
        bv = m['bounce_values']
        assert bv['rho_eff'] == 0.0 or abs(bv['rho_eff']) < 1e-9
        assert bv['H_bounce'] == 0.0
        ec = m['energy_conditions_at_bounce']
        assert ec['NEC_holds'] is False and ec['SEC_holds'] is False and ec['WEC_holds'] is False and ec['DEC_holds'] is False
        assert abs(ec['NEC_rho_eff_plus_p_eff'] - nec) < 1e-6
        assert ec['SEC_rho_eff_plus_3p_eff'] < 0
        kap = m['benchmark_parameters']['kappa']
        qb = m['torsion_contribution']['q_at_bounce']
        assert abs(m['curvature_invariants_at_bounce']['Ricci_scalar'] + 2 * kap * qb) < 1e-6
        assert m['curvature_invariants_at_bounce']['Weyl_squared'] == 0.0
        assert m['constraint_preservation']['continuity_residual_analytic'] == 0.0
        assert m['constraint_preservation']['ode_max_abs_constraint_residual'] < 1e-7
    assert abs(models[0]['t_bounce_quadrature'] - 0.185097309662) < 1e-9
    assert len({round(m['a_bounce_analytic'], 9) for m in models}) == 4


def test_phase_register_v12_1():
    d = load(WORK / 'PHASE_REGISTER_V12_1.json')
    assert d['phase_count'] == 85 and len(d['rows']) == 85
    assert d['status_counts_unchanged'] == {'PARTIAL': 28, 'C': 32, 'UNRESOLVED': 7, 'PASS': 12, 'FAIL': 6}
    rows = {r['canonical_phase']: r for r in d['rows']}
    for ph in ['42', '43', '48', '49N', '55', '58', '59', '61', '62']:
        assert 'v12_1_update' in rows[ph], ph
    assert 'NOT physical degrees' in rows['49N']['v12_1_update']['scope']
    assert 'mixed Pop' in rows['62']['v12_1_update']['scope']
    assert d['limitations_document'].endswith('PHASE_AUDIT_LIMITATIONS_85.md')
    md = (WORK / 'PHASE_REGISTER_V12_1.md').read_text(encoding='utf-8')
    assert '85' in md and 'DEP-08' in md


def test_dependency_register_v12_1():
    d = load(WORK / 'DEPENDENCY_PROPAGATION_V12_1.json')
    assert d['entry_count'] == 14 and len(d['entries']) == 14
    ids = [e['id'] for e in d['entries']]
    assert ids == ['DEP-%02d' % i for i in range(1, 15)]
    assert d['carried_forward'] == ['DEP-%02d' % i for i in range(1, 8)]
    assert d['new_in_v12_1'] == ['DEP-%02d' % i for i in range(8, 15)]
    deps = {e['id']: e for e in d['entries']}
    assert 'normalization conversion (B)' in deps['DEP-08']['change']
    assert 'random orientation averaging' in deps['DEP-09']['change']
    assert 'not physical degrees' in deps['DEP-10']['change'].lower()
    assert 'withdraw "full Weyssenhoff transport"' in deps['DEP-11']['change']
    assert 'effective homogeneous fluid truncation' in deps['DEP-12']['change']
    assert 'PHASE62_QUARANTINE_RECORD.json' in deps['DEP-13']['affected_v12_0_artifacts'][0] or any(
        'PHASE62' in s for s in deps['DEP-13']['authoritative_successors'])
    for i in range(8, 15):
        e = deps['DEP-%02d' % i]
        assert e['affected_phases'] and e['authoritative_successors'] and e['recalculated'] and e['register_ref']


def test_required_documentation_statements():
    sci = (WORK / 'SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md').read_text(encoding='utf-8').lower()
    for phrase in ['selection/projection', 'not physical degrees of freedom', 'ideal-tetrad', 'full weyssenhoff',
                   'effective homogeneous fluid truncation', 'nec', 'sec', 'normalization sensitivity']:
        assert phrase in sci, phrase
    spin = (WORK / 'SPIN_NORMALIZATION_DERIVATION.md').read_text(encoding='utf-8')
    assert 's_P = 2' in spin and 'factor 4' in spin.lower() and '1/8' in spin and '1/4' in spin
    assert 'random orientation averaging' in spin
    for label in ['Class A', 'Class B', 'Class C', 'Class D']:
        assert label in spin, label
    lim = (WORK / 'PHASE_AUDIT_LIMITATIONS_85.md').read_text(encoding='utf-8').lower()
    assert '85' in lim and 'limitation' in lim and ('15-28' in lim or '15–28' in lim)
    assert 'not a fresh execution' in lim or 'not re-executed' in lim
    rep = (WORK / 'V12_1_REMEDIATION_REPORT.md').read_text(encoding='utf-8')
    assert 'v12.0.0' in rep and 'BLOCKED' in rep.upper()
    readme = (WORK / 'README.md').read_text(encoding='utf-8')
    assert 'run_validation_v12_1.py' in readme


def test_no_local_paths_or_secrets_in_v12_1_workspace():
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
    assert checked >= 15


def test_public_payload_has_no_excluded_originals_or_caches():
    forbidden_names = {'phase62_symbolic_results.json', 'phase62_symbolic_verification.py'}
    for p in ROOT.rglob('*'):
        rel = str(p.relative_to(ROOT)).replace('\\', '/')
        assert '.git/' not in rel, rel
        assert '__pycache__' not in p.parts, rel
        assert p.suffix.lower() != '.pyc', rel
        assert p.name != 'lab.sqlite3', rel
        if p.is_file() and p.parent == V62:
            assert p.name not in forbidden_names, rel
