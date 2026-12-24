"""Build the v12.1 updated phase register and dependency propagation register.

Carries forward the 2026-12-25 (v12.0.0) 85-entry phase audit and 7-entry
dependency register byte-for-byte as the historical baseline, then adds
explicit v12.1 scope updates and new dependency entries (DEP-08..DEP-14).
Deterministic output (no volatile timestamps).
"""
from __future__ import annotations
import os
import json

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(WORK))
V12_WORK = os.path.join(ROOT, 'research', 'remediation_integrity_2026-12-25')
OUT = os.path.join(WORK, 'validation')
os.makedirs(OUT, exist_ok=True)

with open(os.path.join(V12_WORK, 'validation', 'phase_audit_final.json'), encoding='utf-8') as fh:
    audit = json.load(fh)
with open(os.path.join(V12_WORK, 'validation', 'dependency_propagation.json'), encoding='utf-8') as fh:
    deps = json.load(fh)

UPDATES = {
    '42': {
        'status_change': 'unchanged',
        'status': 'PARTIAL',
        'scope': ('Effective homogeneous fluid truncation only. Spin-spin correction recalculated for four micro '
                  'conventions: alpha = kappa/32 (Popławski/Cubero baseline), kappa/16 (fixed-magnitude spin-1/2), '
                  'kappa/8 (PBO printed), 3kappa/16 (unpolarized quantum spin-1/2). Each admits a regular homogeneous '
                  'bounce in the flat radiation benchmark with a_b = sqrt(q0/rho_r0) = 0.2, 0.282843, 0.4, 0.489898. '
                  'No complete torsionful EC solution is claimed; micro-average 1/8 is conditional (D).'),
        'evidence': ['research/remediation_v12_1_2026-12-25/validation/cosmology_models_results.json',
                     'research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md'],
    },
    '43': {
        'status_change': 'unchanged',
        'status': 'PARTIAL',
        'scope': ('PBO 2017 Eq. (4.6)-(4.7) confirmed from the book PDF (explicit 1/2 in S_{mu nu}=(1/2) rho mu_ij b b; '
                  'q=kappa c^2 S^2). PBO p.75 Eq. (4.43) prints S^2 = hbar^2 rho^2/8, which is 4x the Popławski-converted '
                  'value S_OK^2 = (hbar c n_f)^2/32; classification D (unresolved micro/source ambiguity). Derivative-spin '
                  'equation remains C.'),
        'evidence': ['research/remediation_v12_1_2026-12-25/validation/normalization_results.json',
                     'research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md'],
    },
    '48': {
        'status_change': 'unchanged',
        'status': 'C',
        'scope': ('Tensor-normalization factor 4 between Popławski s_ij and OK/BHL/PBO S_mu_nu resolved as a conversion '
                  '(B): s_P = 2 S_OK/BHL/PBO, s_P^2 = 4 S_OK^2, kappa s_P^2/4 = kappa S_OK^2. The micro-average 1/8 vs 1/4 '
                  'vs 3/4 remains unresolved (D); OK 1987 Eq. (3.31) dotted-index semantics remain C.'),
        'evidence': ['research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md'],
    },
    '49N': {
        'status_change': 'unchanged',
        'status': 'PASS',
        'scope': ('Formal algebraic result unchanged: Frenkel selection matrix 30x60 rank 30/nullity 30; restricted '
                  '42x60 rank 42/nullity 18. Scope corrected: both matrices are selection/projection matrices (identity '
                  'block up to permutation of free columns); rank and nullity are algebraic counts, NOT physical degrees '
                  'of freedom. The 12 restricted rows set H_{0mu,ij}=0 (mu=0..3, spatial ij) as an ansatz, not a gauge '
                  'reduction; whether those second-derivative directions are dynamically allowed requires the full PDE.'),
        'evidence': ['research/remediation_v12_1_2026-12-25/validation/independent_target_checks_v12_1.json',
                     'research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md'],
    },
    '55': {
        'status_change': 'unchanged',
        'status': 'PASS',
        'scope': ('Formal result S^2 = sigma^2/8 (Definition A) and S^2 = tilde_sigma^2/4 (Definition B) unchanged. '
                  'Convention map adds s_P = 2 S_OK/BHL/PBO; source micro-average remains conditional (D).'),
        'evidence': ['research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md'],
    },
    '58': {
        'status_change': 'unchanged',
        'status': 'PASS',
        'scope': ('Formal FLRW result dot S_ij + H S_ij = 0 unchanged (ideal-tetrad/FLRW scope, both signatures). '
                  'Wording "full Weyssenhoff transport" is withdrawn; the derived identity is scoped to the ideal tetrad '
                  'with D_u sigma=[omega,sigma] and FLRW flow. Missing general terms are listed in v12.1 documentation.'),
        'evidence': ['research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md'],
    },
    '59': {
        'status_change': 'unchanged',
        'status': 'PASS',
        'scope': ('Archived symbolic verification re-executed and matched. Result remains formal and scoped to the '
                  'homogeneous ideal-tetrad FLRW model; it is not a complete torsionful conservation statement.'),
        'evidence': ['research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md'],
    },
    '61': {
        'status_change': 'unchanged',
        'status': 'C',
        'scope': ('Convention bridge: tensor-normalization factor 4 resolved (B, s_P=2S_OK); micro-average 1/8 vs 1/4 vs '
                  '3/4 and source-variable identification remain C/D.'),
        'evidence': ['research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md'],
    },
    '62': {
        'status_change': 'unchanged',
        'status': 'PASS',
        'scope': ('Formal PASS unchanged for definitions and exponents (-1,-5,-6,-3 in both signatures). Normalization '
                  'label corrected: if s_P^2=(hbar c n_f)^2/8 then the OK-normalized project invariant is '
                  'S_proj^2 = sigma_A^2/8 = (hbar c n_f)^2/32, not (hbar c n_f)^2/8. v12.0.0 GAP-7 statement '
                  '"S^2 = s^2 = sigma^2/8 = (hbar c n_f)^2/8" mixed Popławski and OK-normalized scalars and is superseded '
                  'by C-025. Micro-average 1/8 remains conditional (D).'),
        'evidence': ['research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md',
                     'research/remediation_v12_1_2026-12-25/validation/normalization_results.json'],
    },
}

rows_out = []
for row in audit['rows']:
    r = dict(row)
    upd = UPDATES.get(str(row['canonical_phase']))
    if upd:
        r['v12_1_update'] = upd
    rows_out.append(r)

phase_register = {
    'register_id': 'V12_1_PHASE_REGISTER_UPDATE_2026-12-25',
    'basis': 'research/remediation_integrity_2026-12-25/validation/phase_audit_final.json (85-entry audit, v12.0.0)',
    'status_counts_unchanged': audit['status_counts'],
    'phase_count': audit['phase_count'],
    'updated_phases': sorted(UPDATES.keys(), key=lambda x: (len(x), x)),
    'update_policy': ('Historical v12.0.0 phase audit retained unchanged in the payload; v12.1 adds scope corrections only '
                      'where v12.1 evidence requires them. Status counts are unchanged (12 PASS, 28 PARTIAL, 32 C, 6 FAIL, '
                      '7 UNRESOLVED). No historical report or original artifact was rewritten.'),
    'limitations_document': 'research/remediation_v12_1_2026-12-25/PHASE_AUDIT_LIMITATIONS_85.md',
    'rows': rows_out,
}
with open(os.path.join(WORK, 'PHASE_REGISTER_V12_1.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(phase_register, fh, indent=1, ensure_ascii=False)

# Markdown summary of updated rows + counts (full 85-row audit is carried in the v12.0.0 CSV/MD).
lines = []
lines.append('# Updated phase register - v12.1 (based on the 85-entry 2026-12-25 audit)')
lines.append('')
lines.append('Baseline: `research/remediation_integrity_2026-12-25/validation/phase_audit_final.json` (85 entries; '
             'PASS 12, PARTIAL 28, C 32, FAIL 6, UNRESOLVED 7). The v12.1 update keeps all 85 baseline rows and status '
             'counts unchanged; it adds scope corrections to the rows below. Machine-readable full register: '
             '`PHASE_REGISTER_V12_1.json`. Audit limitations: `PHASE_AUDIT_LIMITATIONS_85.md`.')
lines.append('')
lines.append('| Phase | Baseline status | v12.1 scope correction |')
lines.append('| --- | --- | --- |')
for row in rows_out:
    upd = row.get('v12_1_update')
    if upd:
        lines.append('| %s | %s | %s |' % (row['canonical_phase'], row['final_status'], upd['scope'].replace('|', '/')))
lines.append('')
lines.append('All other rows are unchanged from the baseline audit; see the carried-over `PHASE_AUDIT_15_75.md/.csv` '
             'and `validation/phase_audit_final.json`. Corrections C-025..C-031 and dependencies DEP-08..DEP-14 record '
             'the propagation.')
with open(os.path.join(WORK, 'PHASE_REGISTER_V12_1.md'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(lines) + '\n')

# ---------------------------------------------------------------------------
# Dependency propagation register: carry DEP-01..DEP-07, add DEP-08..DEP-14
# ---------------------------------------------------------------------------
NEW_DEPS = [
    {
        'id': 'DEP-08',
        'change': ('Spin-normalization factor 4: Popławski s_ij vs OK 1987 / BHL 2007 / PBO 2017 S_mu_nu. '
                   'Resolved as normalization conversion (B): s_P = 2 S_OK, s_P^2 = 4 S_OK^2, kappa s_P^2/4 = kappa S_OK^2. '
                   'v12.0.0 GAP-7 scalar identification S^2 = s^2 = sigma^2/8 = (hbar c n_f)^2/8 mixed conventions and is '
                   'superseded.'),
        'corrected_in': ['v12.1 normalization audit', 'C-025', 'C-026'],
        'affected_phases': ['42', '43', '48', '54', '55', '61', '62'],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gap 1, Gap 7)',
            'research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-024)',
            'research/remediation_integrity_2026-12-25/validation/theoretical_gap_checks.json (GAP-07)',
            'research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 2, 4, 7, 9)',
        ],
        'recalculated': [
            's_P = -2 S_OK (c=1: s_P = -2 S_OK; sign is index-order convention; magnitude factor 2)',
            'q_Pop = kappa s_P^2/4 = kappa S_OK^2 = q_BHL/PBO',
            'With s_P^2 = (hbar c n_f)^2/8: S_OK^2 = (hbar c n_f)^2/32, sigma_A^2 = 8 S_OK^2 = (hbar c n_f)^2/4, alpha = kappa (hbar c)^2/32',
        ],
        'outdated_docs_retained': [
            'research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md',
            'research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md',
        ],
        'authoritative_successors': [
            'research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md',
            'research/remediation_v12_1_2026-12-25/validation/normalization_results.json',
            'research/remediation_v12_1_2026-12-25/scripts/normalization_audit.py',
        ],
        'register_ref': 'C-025 / C-026',
    },
    {
        'id': 'DEP-09',
        'change': ('Microscopic average 1/8 vs 1/4 vs 3/4: not derived from first principles in accessible sources and '
                   'not explained by random orientation averaging (which preserves <|s|^2>). Classified D (unresolved). '
                   'Representative conventions: Popławski 2016 / Cubero-Popławski 2020 s_P^2=(hbar c n_f)^2/8 (alpha=kappa/32); '
                   'fixed-magnitude spin-1/2 (hbar/2)^2 -> s_P^2=(hbar c n_f)^2/4 (2x); PBO 2017 printed S_OK^2=(hbar n)^2/8 '
                   '(4x after conversion); unpolarized quantum spin-1/2 3/4 (6x); Dirac spinor branch alpha=9kappa/16 (18x, '
                   'different pressure sign/thermodynamics).'),
        'corrected_in': ['v12.1 normalization audit', 'v12.1 cosmology models', 'C-027'],
        'affected_phases': ['42', '43', '47', '48', '55', '61', '62'],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gaps 1, 7, 11-12)',
            'research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-023, C-024)',
            'research/remediation_integrity_2026-12-25/validation/theoretical_gap_checks.json (GAP-07, GAP-11_12)',
        ],
        'recalculated': [
            'a_b = sqrt(q0/rho_r0) at fixed n0 gives 0.2, 0.282843, 0.4, 0.489898 for alpha = kappa/32, kappa/16, kappa/8, 3kappa/16',
            't_b = 0.185097, 0.192440, 0.201631, 0.206171; a_ddot = 1047.198, 370.240, 130.900, 71.253',
            'NEC/SEC/WEC/DEC violated at every bounce; constraint preserved in every model',
            'Dirac branch raw radiation continuity residual = 6 H q_D != 0; no bounce numbers claimed without its thermodynamics',
        ],
        'outdated_docs_retained': ['research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md'],
        'authoritative_successors': [
            'research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md',
            'research/remediation_v12_1_2026-12-25/validation/cosmology_models_results.json',
            'research/remediation_v12_1_2026-12-25/scripts/cosmology_models_v12_1.py',
        ],
        'register_ref': 'C-027',
    },
    {
        'id': 'DEP-10',
        'change': ('H-sector description: 30x60 and 42x60 matrices are algebraic selection/projection matrices (identity '
                   'block up to permutation). Rank 30/42 and nullity 30/18 are algebraic counts, not physical degrees of '
                   'freedom. The 12 restricted rows impose H_{0mu,ij}=0 (mu=0..3, spatial ij) as a second-derivative '
                   'ansatz; they are not a gauge reduction. Withdraw any "physical DOF" or "12 physical modes removed" '
                   'interpretation.'),
        'corrected_in': ['v12.1 scientific documentation corrections', 'C-028'],
        'affected_phases': ['49F', '49G', '49N', '49O', '49P', '49V', '73'],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/validation/independent_target_checks.json (T-HSECTOR dof_interpretation)',
            'research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 4, 9)',
            'research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md (49N row)',
        ],
        'recalculated': [
            '30x60 Frenkel matrix has exactly one 1 per row in distinct columns (selection/projection)',
            '42x60 restricted matrix adds 12 rows H_{(0,mu),(ij)}=0; rank=42, nullity=18; free columns are exactly spatial H_{ij,kl}',
        ],
        'outdated_docs_retained': ['research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md'],
        'authoritative_successors': [
            'research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md',
            'research/remediation_v12_1_2026-12-25/validation/independent_target_checks_v12_1.json',
        ],
        'register_ref': 'C-028',
    },
    {
        'id': 'DEP-11',
        'change': ('Spin-transport description: withdraw "full Weyssenhoff transport". The derived identities '
                   'D_u S^{mu nu} = 2 u^{[mu} S^{nu]rho} a_rho - theta S^{mu nu} and '
                   'nabla_lambda(u^lambda S^{mu nu}) = 2 u^{[mu} S^{nu]rho} a_rho are scoped to an ideal orthonormal '
                   'tetrad with D_u sigma=[omega,sigma], zero/neglected torsion coupling in the material derivative, and '
                   'FLRW comoving flow (a=0, theta=3H). Missing for a full Weyssenhoff/torsionful transport law: '
                   'torsion/contortion contributions to D_u and to the connection; general acceleration/expansion/'
                   'shear/vorticity beyond the ideal tetrad frame; evolution of spin density/temperature; lower-order '
                   'derivative-stress tensor b_(mu alpha)beta; conservation of total (metric+spin+torsion) vs spin current; '
                   'inhomogeneous dynamics.'),
        'corrected_in': ['v12.1 scientific documentation corrections', 'C-029'],
        'affected_phases': ['29', '50', '51', '52', '58', '59', '65', '70', '73'],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-021)',
            'research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gaps 2, 8)',
            'research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 2, 9)',
        ],
        'recalculated': [
            'FLRW ideal-tetrad identities unchanged: dot S_ij + H S_ij = 0; S_ij~a^-1, S^ij~a^-5, S^2~a^-6, sigma~a^-3',
            'Affine (non-ideal) tetrad terms D_u b_i != omega b_j - A_i u produce additional terms and are NOT covered',
        ],
        'outdated_docs_retained': ['research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md'],
        'authoritative_successors': [
            'research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md',
            'research/remediation_v12_1_2026-12-25/validation/independent_target_checks_v12_1.json (T-SPIN, T-52)',
        ],
        'register_ref': 'C-029',
    },
    {
        'id': 'DEP-12',
        'change': ('Bounce description: the homogeneous result is an effective homogeneous fluid truncation (perfect '
                   'fluid + algebraic spin-spin correction q=alpha n_f^2 with n_f~a^-3, spin tensor assumed ideal/Frenkel '
                   'and random-averaged; flat k=0, Lambda=0 radiation benchmark for the numeric table). Assumptions: '
                   'q = alpha n_f^2, rho_eff=rho-q, p_eff=p-q, continuity of the effective fluid, positive alpha. '
                   'At the bounce NEC, SEC, WEC and DEC are all violated (NEC=-2 rho_b/3<0, SEC=-2 rho_b<0); the minimum '
                   'scale factor, bounce time, curvature invariants and acceleration are convention-dependent. This is not '
                   'a complete torsionful Einstein-Cartan bounce, not an inhomogeneous regularity proof, and not evidence '
                   'of a black-hole interior universe.'),
        'corrected_in': ['v12.1 scientific documentation corrections', 'v12.1 cosmology models', 'C-030'],
        'affected_phases': ['42', '43', '47', '48', '73', '75'],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gaps 3, 10, 11-12, 13)',
            'research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 5, 7, 9)',
            'research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-023)',
        ],
        'recalculated': [
            'Bounce condition at H=0, Lambda=0: 4q > rho_tot + 3p_tot (unchanged); flat radiation: a_b=sqrt(q0/rho_r0), q_b=rho_b',
            'Curvature at bounce: R=-2 kappa q_b, Ric^2=Kretschmann=12 (a_ddot/a)^2, Weyl^2=0 (flat FLRW)',
            'a_ddot/a = kappa q_b/3; a_ddot = kappa q_b a_b/3',
        ],
        'outdated_docs_retained': ['research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md'],
        'authoritative_successors': [
            'research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md',
            'research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md',
            'research/remediation_v12_1_2026-12-25/validation/cosmology_models_results.json',
        ],
        'register_ref': 'C-030',
    },
    {
        'id': 'DEP-13',
        'change': ('Archive reproducibility repair: v12.0.0 extracted-archive validation failed because T-62 and the '
                   'regression test read corrupt Phase 62 originals excluded from the public archive. v12.1 removes that '
                   'dependency: originals are described only by PHASE62_QUARANTINE_RECORD.json (hashes/sizes); if present '
                   'they are verified against the recorded hashes, if absent the absence is expected; successor-based '
                   're-derivation is authoritative. v12.0.0 validation claims (T-62 pass, 6/6 targets, 7/7 tests) were not '
                   'reproducible from clean extraction and are superseded by v12.1 clean-room results.'),
        'corrected_in': ['v12.1 test/target harness', 'v12.1 candidate archive', 'C-031'],
        'affected_phases': ['62'],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/scripts/independent_target_checks.py (T-62)',
            'research/remediation_integrity_2026-12-25/tests/test_remediation_regressions.py',
            'research/remediation_integrity_2026-12-25/validation/independent_target_checks.json',
            'research/remediation_integrity_2026-12-25/validation/validation_summary.json',
            'research/publication/release_2026-12-25_v12_candidate/ (preserved unchanged)',
        ],
        'recalculated': [
            'T-62 successor-based check passes in extracted candidate with corrupt originals absent',
            'V12.1 regression tests pass in fresh extraction with pinned dependencies only',
            'Archive manifest and SHA256SUMS verified for every payload file in clean room',
        ],
        'outdated_docs_retained': ['research/publication/release_2026-12-25_v12_candidate/'],
        'authoritative_successors': [
            'research/remediation_v12_1_2026-12-25/PHASE62_QUARANTINE_RECORD.json',
            'research/remediation_v12_1_2026-12-25/scripts/independent_target_checks_v12_1.py',
            'research/remediation_v12_1_2026-12-25/tests/test_v12_1_regressions.py',
            'research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py',
        ],
        'register_ref': 'C-031',
    },
    {
        'id': 'DEP-14',
        'change': ('Phases 15-28 source provenance and 85-entry audit scope: v12.1 payload includes the historical v10 '
                   'release-candidate archive BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip (39 payload files, SHA-256 '
                   'ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c; Zenodo record 25448271, DOI '
                   '10.5281/zenodo.25448271) under research/archive_history/v10_phases_15_28/. The 85-entry audit is a '
                   'document/report-level audit plus targeted re-derivations, not a fresh execution of all 85 phases; '
                   'limitations are stated explicitly.'),
        'corrected_in': ['v12.1 archive history', 'v12.1 phase audit limitations', 'C-032'],
        'affected_phases': [str(i) for i in range(15, 29)],
        'affected_v12_0_artifacts': [
            'research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md',
            'research/remediation_integrity_2026-12-25/README.md',
        ],
        'recalculated': [
            'v10 archive SHA-256 verified: ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c',
            '39 payload files include research/v15..v28; 85 audit entries counted; limitations documented',
        ],
        'outdated_docs_retained': ['research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md'],
        'authoritative_successors': [
            'research/archive_history/v10_phases_15_28/README.md',
            'research/remediation_v12_1_2026-12-25/PHASE_AUDIT_LIMITATIONS_85.md',
        ],
        'register_ref': 'C-032',
    },
]

all_entries = [dict(e) for e in deps['entries']] + NEW_DEPS
dep_register = {
    'register_id': 'V12_1_DEPENDENCY_PROPAGATION_2026-12-25',
    'description': ('Dependency propagation register for the v12.1 spin-normalization, cosmology and archive '
                    'reproducibility remediation. DEP-01..DEP-07 are carried forward unchanged from the v12.0.0 '
                    'register; DEP-08..DEP-14 record v12.1 additions and supersessions.'),
    'carried_forward': [e['id'] for e in deps['entries']],
    'new_in_v12_1': [e['id'] for e in NEW_DEPS],
    'entry_count': len(all_entries),
    'entries': all_entries,
}
with open(os.path.join(WORK, 'DEPENDENCY_PROPAGATION_V12_1.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(dep_register, fh, indent=1, ensure_ascii=False)

dlines = []
dlines.append('# Dependency propagation register - v12.1')
dlines.append('')
dlines.append('DEP-01..DEP-07 are carried forward unchanged from `research/remediation_integrity_2026-12-25/validation/'
              'dependency_propagation.json` (the 2026-12-25 v12.0.0 register). The entries below are added or superseded '
              'by v12.1. Machine-readable: `DEPENDENCY_PROPAGATION_V12_1.json`.')
dlines.append('')
for e in all_entries:
    dlines.append('## %s' % e['id'])
    dlines.append('')
    dlines.append('- **Change:** %s' % e['change'])
    dlines.append('- **Corrected in:** %s' % ', '.join(e.get('corrected_in', [])))
    dlines.append('- **Affected phases:** %s' % ', '.join(e.get('affected_phases', [])))
    if e.get('affected_v12_0_artifacts'):
        dlines.append('- **Affected v12.0.0 artifacts (retained unchanged):** %s' % '; '.join(e['affected_v12_0_artifacts']))
    dlines.append('- **Recalculated/verified:** %s' % '; '.join(e.get('recalculated', [])))
    if e.get('outdated_docs_retained'):
        dlines.append('- **Outdated docs retained (not rewritten):** %s' % '; '.join(e['outdated_docs_retained']))
    if e.get('authoritative_successors'):
        dlines.append('- **Authoritative successors:** %s' % '; '.join(e['authoritative_successors']))
    dlines.append('- **Register ref:** %s' % e.get('register_ref', ''))
    dlines.append('')
with open(os.path.join(WORK, 'DEPENDENCY_PROPAGATION_V12_1.md'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('\n'.join(dlines) + '\n')

summary = {
    'phase_register_rows': len(rows_out),
    'phase_status_counts': audit['status_counts'],
    'updated_phases': phase_register['updated_phases'],
    'dependency_entries': len(all_entries),
    'new_dependency_ids': [e['id'] for e in NEW_DEPS],
}
with open(os.path.join(OUT, 'registers_summary.json'), 'w', encoding='utf-8', newline='\n') as fh:
    json.dump(summary, fh, indent=1)
print('wrote', os.path.join(WORK, 'PHASE_REGISTER_V12_1.json'))
print('wrote', os.path.join(WORK, 'DEPENDENCY_PROPAGATION_V12_1.json'))
print(summary)
