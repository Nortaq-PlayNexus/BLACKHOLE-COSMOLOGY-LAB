# Dependency propagation register (2026-12-25)

## DEP-01

- **Change:** Phase 52: dot S_ij + 3H S_ij = 0 -> dot S_ij + H S_ij = 0; S_ij ~ a^-3 -> S_ij ~ a^-1 (upper S^ij ~ a^-5, S^2 ~ a^-6, material sigma_ij ~ a^-3 unchanged).
- **Corrected in:** 58, 59, 62
- **Affected phases:** 52, 53, 56, 57, 58, 59, 62, 65, 66, 73
- **Recalculated/verified:** 58 derivation; 59 symbolic verification script re-executed and matched archived JSON; 62 successor exponents -1,-5,-6,-3 reproduced; 65 upper-index D_u S=-3H S consistent; 66 FLRW scaling consistent
- **Outdated originals retained (not rewritten):** research/v52_expanding_cosmological_spin_compatibility/phase52_report.md; research/v56_spin_transport_consistency/phase56_report.md; research/v57_spin_transport_provenance/phase57_report.md
- **Authoritative successors:** research/v58_covariant_divergence_reconstruction/phase58_report.md; research/v59_homogeneous_conservation_audit/phase59_report.md; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json
- **Register ref:** C-012 / C-011

## DEP-02

- **Change:** Phase 54: S^2 = (a^4/2) sigma^2 -> S^2 = sigma^2/8 (Def A) / tilde_sigma^2/4 (Def B); a^4 cancels.
- **Corrected in:** 55, 62
- **Affected phases:** 53, 54, 55, 61, 62
- **Recalculated/verified:** 55 archived JSON checked by MATH-05; 62 successor reproduced both signatures; independent T-62/T-54 re-derivation
- **Outdated originals retained (not rewritten):** research/v54_spin_variable_reconciliation/phase54_report.md
- **Authoritative successors:** research/v55_source_convention_lock/phase55_report.md; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json
- **Register ref:** C-010

## DEP-03

- **Change:** Phase 49S curvature-source placement contradicted; antisymmetric in (mu,alpha); symmetric projection zero for any connection including torsion.
- **Corrected in:** 49T, 49U
- **Affected phases:** 49S, 49T, 49U, 49V, 49N, 49F, 73
- **Recalculated/verified:** independent symbolic projection test T-49S; alternate contraction enumeration shows only different index pairing gives nonzero symmetric part; 49N rank 30 unaffected
- **Outdated originals retained (not rewritten):** research/v49s_explicit_curvature_source/phase49s_report.md
- **Authoritative successors:** research/v49t_ordered_symmetric_identity_audit/phase49t_report.md; research/v49u_antisymmetric_identity_verification/phase49u_report.md
- **Register ref:** C-007

## DEP-04

- **Change:** Phase 49X stationarity wording: A.K=0 is Hessian-level condition; fixed-magnitude forces K=0.
- **Corrected in:** 49Y
- **Affected phases:** 49W, 49X, 49Y
- **Recalculated/verified:** MATH-02 Hessian identity 4 A.K (prior remediation) and independent H-sector audit
- **Outdated originals retained (not rewritten):** research/v49x_exact_local_realizability_audit/phase49x_report.md
- **Authoritative successors:** research/v49y_spin_invariant_transport_audit/phase49y_report.md
- **Register ref:** C-009

## DEP-05

- **Change:** Phase 29: acceleration-cancellation claim false for unprojected D_u S^{mu nu}; produces Frenkel-preserving Weyssenhoff term; dotted index remains C; research/v29 not created.
- **Corrected in:** remediation reassessment (not a new phase 29 report)
- **Affected phases:** 29, 30, 31, 32, 61, 62, 66, 68, 69, 70, 71, 72
- **Recalculated/verified:** independent target T-SPIN symbolic + 25 randomized numeric trials; Phase 29 reassessment 7/7 checks and remediation math suite MATH-01..08
- **Outdated originals retained (not rewritten):** historical session msg 1389 status only (no report file)
- **Authoritative successors:** research/reconciliation/repository_remediation_2026-12-21/PHASE29_SOURCE_REASSESSMENT.md; research/remediation_integrity_2026-12-25/validation/independent_target_checks.json
- **Register ref:** C-017

## DEP-06

- **Change:** Phase 62: corrupt 301-NUL JSON and hard-coded if-False exponent superseded by additive successor deriving both normalizations and exponents symbolically.
- **Corrected in:** 62 successor artifacts (2026-12-21)
- **Affected phases:** 62, release v11
- **Recalculated/verified:** successor re-executed 2026-12-25: output equals archived JSON; T-62 independent re-derivation; original hashes unchanged 1386bff1... / 2cceebe8...
- **Outdated originals retained (not rewritten):** research/v62_spin_normalization_audit/phase62_symbolic_results.json (301 NUL bytes, preserved); research/v62_spin_normalization_audit/phase62_symbolic_verification.py (hard-coded, preserved)
- **Authoritative successors:** research/v62_spin_normalization_audit/phase62_symbolic_verification_successor_2026-12-21.py; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json; research/v62_spin_normalization_audit/phase62_recovery_report_2026-12-21.md
- **Register ref:** C-018

## DEP-07

- **Change:** Phase 56 conditional contradiction premise S_ij~a^-3 withdrawn; Phase 57 a^-3 lower-index branch withdrawn.
- **Corrected in:** 58, 59
- **Affected phases:** 56, 57, 58, 59
- **Recalculated/verified:** corrected scaling consistent; no contradiction remains with corrected transport
- **Outdated originals retained (not rewritten):** research/v56_spin_transport_consistency/phase56_report.md; research/v57_spin_transport_provenance/phase57_report.md
- **Authoritative successors:** research/v58_covariant_divergence_reconstruction/phase58_report.md; research/v59_homogeneous_conservation_audit/phase59_report.md
- **Register ref:** C-011 / C-012

