# Dependency propagation register - v12.2

DEP-01..DEP-14 are carried forward from `research/remediation_v12_1_2026-12-25/DEPENDENCY_PROPAGATION_V12_1.json`. New entries DEP-15..DEP-17 record the v12.2 resolutions.

## DEP-15

- **Change:** Micro-average 1/8 vs 1/4 vs 3/4 resolved as source convention/assumption (U-01); PBO printed S^2=hbar^2 rho^2/8 resolved as source inconsistency (U-02). Fixed-magnitude spin-1/2 gives s_P^2=(hbar n)^2/4 (alpha=kappa/16); unpolarized quantum Casimir gives 3/4 (alpha=3kappa/16); 1/8 is an assumed continuum scaling; baseline alpha=kappa/32 retained by convention.
- **Corrected in:** v12.2 micro-average derivation, C-033, C-034
- **Affected phases:** 42, 43, 48, 55, 61, 62
- **Recalculated/verified:** Dirac spinor rest-frame calculation |s_vec|=n/2 -> s_P^2=n^2/4; OK/PBO S^2=n^2/16; orientation averaging preserves <|s|^2> (200000 samples, mean sq length 1.0); PBO Eq. (4.43) S^2=hbar^2 rho^2/8 is 2x PBO Eq. (4.6) spin-1/2 value and 4x Poplawski-converted value; Hehl et al. 1976 p.409 states random-spin scaling is assumed
- **Outdated docs retained:** research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md §4 (D unresolved); research/remediation_v12_1_2026-12-25/PHASE_REGISTER_V12_1.json
- **Authoritative successors:** research/remediation_v12_2_2026-12-25/MICRO_AVERAGE_RESOLUTION.md; validation/micro_average_results.json
- **Register ref:** C-033 / C-034 (U-01, U-02)

## DEP-16

- **Change:** Dirac-spinor branch raw-scaling continuity obstruction (6Hq_D) resolved within Poplawski 2012 Eqs. (11)-(26): temperature law a(T)=(a_r T_r/T)exp(3 alpha h_n^2 T^2/(4h_*)) makes continuity exact; T_cr, a_cr>0, cusp velocity jump v (Eq. 24) verified; cusp has distributional curvature (not smooth regular bounce); NEC/SEC/WEC hold, DEC violated at bounce.
- **Corrected in:** v12.2 Dirac branch closure, C-035
- **Affected phases:** 42, 43, 47, 48, 73, 75
- **Recalculated/verified:** symbolic continuity coefficient 0; Eq. (19) Friedmann consistency; Eq. (24) velocity equality; Standard-Model-like example (g_b=28,g_f=90,kappa=1): T_cr=0.7847606893, a_cr/A=2.1009223490, v/A=2.5558561876, p_eff/rho_eff=3 at bounce; cusp series a-a_cr ~ v|t-t_b|; da/dt jumps; d^2a/dt^2 has delta; no smooth curvature regularity
- **Outdated docs retained:** research/remediation_v12_1_2026-12-25/COSMOLOGY_MODELS_V12_1.md §5 (no bounce numbers claimed)
- **Authoritative successors:** research/remediation_v12_2_2026-12-25/DIRAC_BRANCH_CLOSURE.md; validation/dirac_branch_results.json
- **Register ref:** C-035 (U-03)

## DEP-17

- **Change:** Seven missing phase entries (29, 49A, 49B, 49H, 49K, 49L, 49M) dispositioned from the 2026-12-21 recovery evidence: 29 status recovered (R3, no report); 49B/H/K/L/M attempted-not-completed responses recovered (R3, no files); 49A never a phase (R5). Curated local-path-free evidence included; no original report exists or was fabricated; audit counts unchanged.
- **Corrected in:** v12.2 missing-phase disposition, C-036
- **Affected phases:** 29, 49A, 49B, 49H, 49K, 49L, 49M
- **Recalculated/verified:** 18 curated evidence files SHA-256 verified; no local path hits; checks on recovered messages passed; 7/7 missing entries dispositioned; 5 attempted-not-completed + 1 status-only + 1 not-a-phase; phase register 85 rows, status counts unchanged 12/28/32/6/7
- **Outdated docs retained:** research/remediation_v12_1_2026-12-25/PHASE_AUDIT_LIMITATIONS_85.md (UNRESOLVED 7)
- **Authoritative successors:** research/remediation_v12_2_2026-12-25/MISSING_PHASE_DISPOSITION.md; evidence/missing_phase_recovery_2026-12-21/; validation/missing_phase_disposition_results.json
- **Register ref:** C-036 (U-04)

