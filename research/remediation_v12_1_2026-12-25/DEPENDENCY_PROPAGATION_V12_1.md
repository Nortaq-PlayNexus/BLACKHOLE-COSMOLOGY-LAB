# Dependency propagation register - v12.1

DEP-01..DEP-07 are carried forward unchanged from `research/remediation_integrity_2026-12-25/validation/dependency_propagation.json` (the 2026-12-25 v12.0.0 register). The entries below are added or superseded by v12.1. Machine-readable: `DEPENDENCY_PROPAGATION_V12_1.json`.

## DEP-01

- **Change:** Phase 52: dot S_ij + 3H S_ij = 0 -> dot S_ij + H S_ij = 0; S_ij ~ a^-3 -> S_ij ~ a^-1 (upper S^ij ~ a^-5, S^2 ~ a^-6, material sigma_ij ~ a^-3 unchanged).
- **Corrected in:** 58, 59, 62
- **Affected phases:** 52, 53, 56, 57, 58, 59, 62, 65, 66, 73
- **Recalculated/verified:** 58 derivation; 59 symbolic verification script re-executed and matched archived JSON; 62 successor exponents -1,-5,-6,-3 reproduced; 65 upper-index D_u S=-3H S consistent; 66 FLRW scaling consistent
- **Outdated docs retained (not rewritten):** research/v52_expanding_cosmological_spin_compatibility/phase52_report.md; research/v56_spin_transport_consistency/phase56_report.md; research/v57_spin_transport_provenance/phase57_report.md
- **Authoritative successors:** research/v58_covariant_divergence_reconstruction/phase58_report.md; research/v59_homogeneous_conservation_audit/phase59_report.md; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json
- **Register ref:** C-012 / C-011

## DEP-02

- **Change:** Phase 54: S^2 = (a^4/2) sigma^2 -> S^2 = sigma^2/8 (Def A) / tilde_sigma^2/4 (Def B); a^4 cancels.
- **Corrected in:** 55, 62
- **Affected phases:** 53, 54, 55, 61, 62
- **Recalculated/verified:** 55 archived JSON checked by MATH-05; 62 successor reproduced both signatures; independent T-62/T-54 re-derivation
- **Outdated docs retained (not rewritten):** research/v54_spin_variable_reconciliation/phase54_report.md
- **Authoritative successors:** research/v55_source_convention_lock/phase55_report.md; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json
- **Register ref:** C-010

## DEP-03

- **Change:** Phase 49S curvature-source placement contradicted; antisymmetric in (mu,alpha); symmetric projection zero for any connection including torsion.
- **Corrected in:** 49T, 49U
- **Affected phases:** 49S, 49T, 49U, 49V, 49N, 49F, 73
- **Recalculated/verified:** independent symbolic projection test T-49S; alternate contraction enumeration shows only different index pairing gives nonzero symmetric part; 49N rank 30 unaffected
- **Outdated docs retained (not rewritten):** research/v49s_explicit_curvature_source/phase49s_report.md
- **Authoritative successors:** research/v49t_ordered_symmetric_identity_audit/phase49t_report.md; research/v49u_antisymmetric_identity_verification/phase49u_report.md
- **Register ref:** C-007

## DEP-04

- **Change:** Phase 49X stationarity wording: A.K=0 is Hessian-level condition; fixed-magnitude forces K=0.
- **Corrected in:** 49Y
- **Affected phases:** 49W, 49X, 49Y
- **Recalculated/verified:** MATH-02 Hessian identity 4 A.K (prior remediation) and independent H-sector audit
- **Outdated docs retained (not rewritten):** research/v49x_exact_local_realizability_audit/phase49x_report.md
- **Authoritative successors:** research/v49y_spin_invariant_transport_audit/phase49y_report.md
- **Register ref:** C-009

## DEP-05

- **Change:** Phase 29: acceleration-cancellation claim false for unprojected D_u S^{mu nu}; produces Frenkel-preserving Weyssenhoff term; dotted index remains C; research/v29 not created.
- **Corrected in:** remediation reassessment (not a new phase 29 report)
- **Affected phases:** 29, 30, 31, 32, 61, 62, 66, 68, 69, 70, 71, 72
- **Recalculated/verified:** independent target T-SPIN symbolic + 25 randomized numeric trials; Phase 29 reassessment 7/7 checks and remediation math suite MATH-01..08
- **Outdated docs retained (not rewritten):** historical session msg 1389 status only (no report file)
- **Authoritative successors:** research/reconciliation/repository_remediation_2026-12-21/PHASE29_SOURCE_REASSESSMENT.md; research/remediation_integrity_2026-12-25/validation/independent_target_checks.json
- **Register ref:** C-017

## DEP-06

- **Change:** Phase 62: corrupt 301-NUL JSON and hard-coded if-False exponent superseded by additive successor deriving both normalizations and exponents symbolically.
- **Corrected in:** 62 successor artifacts (2026-12-21)
- **Affected phases:** 62, release v11
- **Recalculated/verified:** successor re-executed 2026-12-25: output equals archived JSON; T-62 independent re-derivation; original hashes unchanged 1386bff1... / 2cceebe8...
- **Outdated docs retained (not rewritten):** research/v62_spin_normalization_audit/phase62_symbolic_results.json (301 NUL bytes, preserved); research/v62_spin_normalization_audit/phase62_symbolic_verification.py (hard-coded, preserved)
- **Authoritative successors:** research/v62_spin_normalization_audit/phase62_symbolic_verification_successor_2026-12-21.py; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json; research/v62_spin_normalization_audit/phase62_recovery_report_2026-12-21.md
- **Register ref:** C-018

## DEP-07

- **Change:** Phase 56 conditional contradiction premise S_ij~a^-3 withdrawn; Phase 57 a^-3 lower-index branch withdrawn.
- **Corrected in:** 58, 59
- **Affected phases:** 56, 57, 58, 59
- **Recalculated/verified:** corrected scaling consistent; no contradiction remains with corrected transport
- **Outdated docs retained (not rewritten):** research/v56_spin_transport_consistency/phase56_report.md; research/v57_spin_transport_provenance/phase57_report.md
- **Authoritative successors:** research/v58_covariant_divergence_reconstruction/phase58_report.md; research/v59_homogeneous_conservation_audit/phase59_report.md
- **Register ref:** C-011 / C-012

## DEP-08

- **Change:** Spin-normalization factor 4: Popławski s_ij vs OK 1987 / BHL 2007 / PBO 2017 S_mu_nu. Resolved as normalization conversion (B): s_P = 2 S_OK, s_P^2 = 4 S_OK^2, kappa s_P^2/4 = kappa S_OK^2. v12.0.0 GAP-7 scalar identification S^2 = s^2 = sigma^2/8 = (hbar c n_f)^2/8 mixed conventions and is superseded.
- **Corrected in:** v12.1 normalization audit, C-025, C-026
- **Affected phases:** 42, 43, 48, 54, 55, 61, 62
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gap 1, Gap 7); research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-024); research/remediation_integrity_2026-12-25/validation/theoretical_gap_checks.json (GAP-07); research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 2, 4, 7, 9)
- **Recalculated/verified:** s_P = -2 S_OK (c=1: s_P = -2 S_OK; sign is index-order convention; magnitude factor 2); q_Pop = kappa s_P^2/4 = kappa S_OK^2 = q_BHL/PBO; With s_P^2 = (hbar c n_f)^2/8: S_OK^2 = (hbar c n_f)^2/32, sigma_A^2 = 8 S_OK^2 = (hbar c n_f)^2/4, alpha = kappa (hbar c)^2/32
- **Outdated docs retained (not rewritten):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md; research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md
- **Authoritative successors:** research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md; research/remediation_v12_1_2026-12-25/validation/normalization_results.json; research/remediation_v12_1_2026-12-25/scripts/normalization_audit.py
- **Register ref:** C-025 / C-026

## DEP-09

- **Change:** Microscopic average 1/8 vs 1/4 vs 3/4: not derived from first principles in accessible sources and not explained by random orientation averaging (which preserves <|s|^2>). Classified D (unresolved). Representative conventions: Popławski 2016 / Cubero-Popławski 2020 s_P^2=(hbar c n_f)^2/8 (alpha=kappa/32); fixed-magnitude spin-1/2 (hbar/2)^2 -> s_P^2=(hbar c n_f)^2/4 (2x); PBO 2017 printed S_OK^2=(hbar n)^2/8 (4x after conversion); unpolarized quantum spin-1/2 3/4 (6x); Dirac spinor branch alpha=9kappa/16 (18x, different pressure sign/thermodynamics).
- **Corrected in:** v12.1 normalization audit, v12.1 cosmology models, C-027
- **Affected phases:** 42, 43, 47, 48, 55, 61, 62
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gaps 1, 7, 11-12); research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-023, C-024); research/remediation_integrity_2026-12-25/validation/theoretical_gap_checks.json (GAP-07, GAP-11_12)
- **Recalculated/verified:** a_b = sqrt(q0/rho_r0) at fixed n0 gives 0.2, 0.282843, 0.4, 0.489898 for alpha = kappa/32, kappa/16, kappa/8, 3kappa/16; t_b = 0.185097, 0.192440, 0.201631, 0.206171; a_ddot = 1047.198, 370.240, 130.900, 71.253; NEC/SEC/WEC/DEC violated at every bounce; constraint preserved in every model; Dirac branch raw radiation continuity residual = 6 H q_D != 0; no bounce numbers claimed without its thermodynamics
- **Outdated docs retained (not rewritten):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md
- **Authoritative successors:** research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md; research/remediation_v12_1_2026-12-25/validation/cosmology_models_results.json; research/remediation_v12_1_2026-12-25/scripts/cosmology_models_v12_1.py
- **Register ref:** C-027

## DEP-10

- **Change:** H-sector description: 30x60 and 42x60 matrices are algebraic selection/projection matrices (identity block up to permutation). Rank 30/42 and nullity 30/18 are algebraic counts, not physical degrees of freedom. The 12 restricted rows impose H_{0mu,ij}=0 (mu=0..3, spatial ij) as a second-derivative ansatz; they are not a gauge reduction. Withdraw any "physical DOF" or "12 physical modes removed" interpretation.
- **Corrected in:** v12.1 scientific documentation corrections, C-028
- **Affected phases:** 49F, 49G, 49N, 49O, 49P, 49V, 73
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/validation/independent_target_checks.json (T-HSECTOR dof_interpretation); research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 4, 9); research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md (49N row)
- **Recalculated/verified:** 30x60 Frenkel matrix has exactly one 1 per row in distinct columns (selection/projection); 42x60 restricted matrix adds 12 rows H_{(0,mu),(ij)}=0; rank=42, nullity=18; free columns are exactly spatial H_{ij,kl}
- **Outdated docs retained (not rewritten):** research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md
- **Authoritative successors:** research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md; research/remediation_v12_1_2026-12-25/validation/independent_target_checks_v12_1.json
- **Register ref:** C-028

## DEP-11

- **Change:** Spin-transport description: withdraw "full Weyssenhoff transport". The derived identities D_u S^{mu nu} = 2 u^{[mu} S^{nu]rho} a_rho - theta S^{mu nu} and nabla_lambda(u^lambda S^{mu nu}) = 2 u^{[mu} S^{nu]rho} a_rho are scoped to an ideal orthonormal tetrad with D_u sigma=[omega,sigma], zero/neglected torsion coupling in the material derivative, and FLRW comoving flow (a=0, theta=3H). Missing for a full Weyssenhoff/torsionful transport law: torsion/contortion contributions to D_u and to the connection; general acceleration/expansion/shear/vorticity beyond the ideal tetrad frame; evolution of spin density/temperature; lower-order derivative-stress tensor b_(mu alpha)beta; conservation of total (metric+spin+torsion) vs spin current; inhomogeneous dynamics.
- **Corrected in:** v12.1 scientific documentation corrections, C-029
- **Affected phases:** 29, 50, 51, 52, 58, 59, 65, 70, 73
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-021); research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gaps 2, 8); research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 2, 9)
- **Recalculated/verified:** FLRW ideal-tetrad identities unchanged: dot S_ij + H S_ij = 0; S_ij~a^-1, S^ij~a^-5, S^2~a^-6, sigma~a^-3; Affine (non-ideal) tetrad terms D_u b_i != omega b_j - A_i u produce additional terms and are NOT covered
- **Outdated docs retained (not rewritten):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md
- **Authoritative successors:** research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md; research/remediation_v12_1_2026-12-25/validation/independent_target_checks_v12_1.json (T-SPIN, T-52)
- **Register ref:** C-029

## DEP-12

- **Change:** Bounce description: the homogeneous result is an effective homogeneous fluid truncation (perfect fluid + algebraic spin-spin correction q=alpha n_f^2 with n_f~a^-3, spin tensor assumed ideal/Frenkel and random-averaged; flat k=0, Lambda=0 radiation benchmark for the numeric table). Assumptions: q = alpha n_f^2, rho_eff=rho-q, p_eff=p-q, continuity of the effective fluid, positive alpha. At the bounce NEC, SEC, WEC and DEC are all violated (NEC=-2 rho_b/3<0, SEC=-2 rho_b<0); the minimum scale factor, bounce time, curvature invariants and acceleration are convention-dependent. This is not a complete torsionful Einstein-Cartan bounce, not an inhomogeneous regularity proof, and not evidence of a black-hole interior universe.
- **Corrected in:** v12.1 scientific documentation corrections, v12.1 cosmology models, C-030
- **Affected phases:** 42, 43, 47, 48, 73, 75
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md (Gaps 3, 10, 11-12, 13); research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md (sections 5, 7, 9); research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md (C-023)
- **Recalculated/verified:** Bounce condition at H=0, Lambda=0: 4q > rho_tot + 3p_tot (unchanged); flat radiation: a_b=sqrt(q0/rho_r0), q_b=rho_b; Curvature at bounce: R=-2 kappa q_b, Ric^2=Kretschmann=12 (a_ddot/a)^2, Weyl^2=0 (flat FLRW); a_ddot/a = kappa q_b/3; a_ddot = kappa q_b a_b/3
- **Outdated docs retained (not rewritten):** research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md
- **Authoritative successors:** research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md; research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md; research/remediation_v12_1_2026-12-25/validation/cosmology_models_results.json
- **Register ref:** C-030

## DEP-13

- **Change:** Archive reproducibility repair: v12.0.0 extracted-archive validation failed because T-62 and the regression test read corrupt Phase 62 originals excluded from the public archive. v12.1 removes that dependency: originals are described only by PHASE62_QUARANTINE_RECORD.json (hashes/sizes); if present they are verified against the recorded hashes, if absent the absence is expected; successor-based re-derivation is authoritative. v12.0.0 validation claims (T-62 pass, 6/6 targets, 7/7 tests) were not reproducible from clean extraction and are superseded by v12.1 clean-room results.
- **Corrected in:** v12.1 test/target harness, v12.1 candidate archive, C-031
- **Affected phases:** 62
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/scripts/independent_target_checks.py (T-62); research/remediation_integrity_2026-12-25/tests/test_remediation_regressions.py; research/remediation_integrity_2026-12-25/validation/independent_target_checks.json; research/remediation_integrity_2026-12-25/validation/validation_summary.json; research/publication/release_2026-12-25_v12_candidate/ (preserved unchanged)
- **Recalculated/verified:** T-62 successor-based check passes in extracted candidate with corrupt originals absent; V12.1 regression tests pass in fresh extraction with pinned dependencies only; Archive manifest and SHA256SUMS verified for every payload file in clean room
- **Outdated docs retained (not rewritten):** research/publication/release_2026-12-25_v12_candidate/
- **Authoritative successors:** research/remediation_v12_1_2026-12-25/PHASE62_QUARANTINE_RECORD.json; research/remediation_v12_1_2026-12-25/scripts/independent_target_checks_v12_1.py; research/remediation_v12_1_2026-12-25/tests/test_v12_1_regressions.py; research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py
- **Register ref:** C-031

## DEP-14

- **Change:** Phases 15-28 source provenance and 85-entry audit scope: v12.1 payload includes the historical v10 release-candidate archive BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip (39 payload files, SHA-256 ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c; Zenodo record 25448271, DOI 10.5281/zenodo.25448271) under research/archive_history/v10_phases_15_28/. The 85-entry audit is a document/report-level audit plus targeted re-derivations, not a fresh execution of all 85 phases; limitations are stated explicitly.
- **Corrected in:** v12.1 archive history, v12.1 phase audit limitations, C-032
- **Affected phases:** 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28
- **Affected v12.0.0 artifacts (retained unchanged):** research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md; research/remediation_integrity_2026-12-25/README.md
- **Recalculated/verified:** v10 archive SHA-256 verified: ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c; 39 payload files include research/v15..v28; 85 audit entries counted; limitations documented
- **Outdated docs retained (not rewritten):** research/remediation_integrity_2026-12-25/PHASE_AUDIT_15_75.md
- **Authoritative successors:** research/archive_history/v10_phases_15_28/README.md; research/remediation_v12_1_2026-12-25/PHASE_AUDIT_LIMITATIONS_85.md
- **Register ref:** C-032

