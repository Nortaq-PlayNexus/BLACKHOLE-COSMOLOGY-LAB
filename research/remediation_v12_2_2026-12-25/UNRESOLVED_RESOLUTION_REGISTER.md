# Unresolved-item resolution register - v12.2

Inventory of every item previously marked unresolved, Class D, C-scoped or missing, with its v12.2 disposition. Dispositions: RESOLVED (data/convention/derivation/closure resolved), NOT_RESOLVED (genuine open theoretical programme), RESOLVED_POLICY, EXTERNAL_NOT_PERFORMED.

| ID | Topic | Former status | v12.2 disposition |
| --- | --- | --- | --- |
| U-01 | Spin micro-average 1/8 vs 1/4 vs 3/4 (former Class D) | D unresolved (v12.1) | **RESOLVED** |
| U-02 | PBO 2017 printed micro value factor-4/factor-2 source inconsistency | D unresolved (v12.1) | **RESOLVED** |
| U-03 | Dirac-spinor branch continuity/thermodynamics and bounce | C: raw radiation scaling violates continuity by 6Hq_D; no bounce numbers | **RESOLVED** |
| U-04 | Missing phase records 29, 49A, 49B, 49H, 49K, 49L, 49M | UNRESOLVED (7 entries, v12.1) | **RESOLVED** |
| U-05 | First-principles derivation of torsion elimination / q coefficient from a complete EC action | C | **NOT_RESOLVED** |
| U-06 | Full Weyssenhoff/torsionful spin transport and conservation | C (scoped to ideal-tetrad/FLRW in v12.1) | **NOT_RESOLVED** |
| U-07 | Physical degrees of freedom, strong hyperbolicity, constraint propagation of full EC system | C | **NOT_RESOLVED** |
| U-08 | Inhomogeneous collapse/bounce, black-hole interior, horizons/junction conditions | UNRESOLVED (GAP-13) | **NOT_RESOLVED** |
| U-09 | Local database baseline difference (lab.sqlite3) | excluded/blocked in v12 | **RESOLVED_POLICY** |
| U-10 | Independent human mathematical peer review | not performed | **EXTERNAL_NOT_PERFORMED** |
| U-11 | Archive reproducibility, T-62 and regression tests | BLOCKED in v12.0.0; repaired in v12.1 | **RESOLVED** |

Counts: EXTERNAL_NOT_PERFORMED=1, NOT_RESOLVED=4, RESOLVED=5, RESOLVED_POLICY=1

## U-01 - Spin micro-average 1/8 vs 1/4 vs 3/4 (former Class D)

- **Former status:** D unresolved (v12.1)
- **Disposition:** RESOLVED
- **Resolution:** Resolved as a source convention/assumption, not an open derivation. Explicit Dirac spinor calculation gives fixed-magnitude s_P^2=(hbar n)^2/4 (OK/PBO S^2=(hbar n)^2/16). Unpolarized quantum Casimir gives 3/4. Poplawski printed 1/8 is half the fixed-magnitude value; Hehl et al. (1976) p.409 explicitly state the random-spin inverse-volume scaling is an assumption. PBO printed S^2=hbar^2 rho^2/8 is 2x the fixed-magnitude spin-1/2 value in OK normalization and 4x the Poplawski-converted value. Baseline alpha=kappa/32 is retained by convention; M1-M4 remain conditional alternatives.
- **Evidence:** scripts/micro_average_derivation.py; validation/micro_average_results.json; MICRO_AVERAGE_RESOLUTION.md
- **Remaining:** none for derivation; convention choice remains with researcher

## U-02 - PBO 2017 printed micro value factor-4/factor-2 source inconsistency

- **Former status:** D unresolved (v12.1)
- **Disposition:** RESOLVED
- **Resolution:** Source-level inconsistency identified: PBO Eq. (4.6) with S=(1/2)rho mu and |spin|=hbar/2 implies S^2=hbar^2 rho^2/16, not hbar^2 rho^2/8 as printed in Eq. (4.43); after s_P=2S_OK conversion Poplawski gives hbar^2 rho^2/32. PBO p.75 value therefore requires an unstated convention (mu^2=hbar^2) or is a factor-2 slip. Do not use as independent derivation.
- **Evidence:** validation/micro_average_results.json; SPIN_NORMALIZATION_DERIVATION.md (v12.1)
- **Remaining:** none; PBO-printed convention retained only as conditional model M3

## U-03 - Dirac-spinor branch continuity/thermodynamics and bounce

- **Former status:** C: raw radiation scaling violates continuity by 6Hq_D; no bounce numbers
- **Disposition:** RESOLVED
- **Resolution:** Closed within Poplawski 2012 Eqs. (11)-(26): epsilon=h*T^4, n=h_n T^3, a(T)=(a_r T_r/T)exp(3 alpha h_n^2 T^2/(4h*)), T_cr=sqrt(2h*/(3 alpha h_n^2)), a_cr=(a_r T_r)sqrt(3e alpha h_n^2/(2h*)); continuity exact; Friedmann + temperature law give velocity jump v=sqrt(32e/243)(h*/h_n)a_rT_r (Eq. 24) verified symbolically/numerically. Bounce is a cusp: da/dt jumps -v to +v, d^2a/dt^2 has 2v delta(t); curvature is distributional at the bounce, so NOT a smooth regular bounce. NEC/SEC hold (attractive); DEC violated at bounce.
- **Evidence:** scripts/dirac_branch_closure.py; validation/dirac_branch_results.json; DIRAC_BRANCH_CLOSURE.md
- **Remaining:** no complete PDE/stability claim; cusp is not smooth regularity

## U-04 - Missing phase records 29, 49A, 49B, 49H, 49K, 49L, 49M

- **Former status:** UNRESOLVED (7 entries, v12.1)
- **Disposition:** RESOLVED
- **Resolution:** Recovery investigation evidence included (curated, unmodified): Phase 29 complete status recovered (R3), no report exists; 49B/H/K/L/M complete agent responses recovered (R3) showing attempted-not-completed with no files created; 49A has no record (R5) and no evidence it was ever a phase. No original report exists; no phase was completed and lost. Later phases 49N and v12.1 supersede.
- **Evidence:** evidence/missing_phase_recovery_2026-12-21/; scripts/missing_phase_disposition.py; validation/missing_phase_disposition_results.json; MISSING_PHASE_DISPOSITION.md
- **Remaining:** historical scientific claims of attempted phases remain superseded/C as recorded

## U-05 - First-principles derivation of torsion elimination / q coefficient from a complete EC action

- **Former status:** C
- **Disposition:** NOT_RESOLVED
- **Resolution:** Not resolved in this pass. The tensor-normalization factor 4 is resolved (s_P=2S_OK, q=kappa S_OK^2=kappa s_P^2/4) and the effective coefficient alpha=kappa(hbar c)^2/32 is consistent across Poplawski/Cubero-Poplawski; a complete derivation of the torsion-eliminated effective action for the project matter model (including derivative-stress b_(mu alpha)beta and total Noether identity) remains open.
- **Evidence:** SPIN_NORMALIZATION_DERIVATION.md (v12.1)
- **Remaining:** requires full Einstein-Cartan action/field-equation derivation; not a data gap

## U-06 - Full Weyssenhoff/torsionful spin transport and conservation

- **Former status:** C (scoped to ideal-tetrad/FLRW in v12.1)
- **Disposition:** NOT_RESOLVED
- **Resolution:** Not resolved. Ideal-tetrad/FLRW identities remain verified; missing torsion/contortion, non-ideal tetrad, spin-density/temperature evolution, derivative-stress b_(mu alpha)beta, total Noether conservation and inhomogeneous terms are listed in v12.1 documentation.
- **Evidence:** SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md (v12.1); DEPENDENCY_PROPAGATION_V12_1.json DEP-11
- **Remaining:** open theoretical programme

## U-07 - Physical degrees of freedom, strong hyperbolicity, constraint propagation of full EC system

- **Former status:** C
- **Disposition:** NOT_RESOLVED
- **Resolution:** Not resolved. H-sector matrices are algebraic selection/projection matrices (ranks 30 and 42; nullities 30 and 18) and not physical DOF counts. No complete principal symbol, symmetriser or constraint propagation exists.
- **Evidence:** validation/independent_target_checks_v12_1.json T-HSECTOR; SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md (v12.1)
- **Remaining:** requires full PDE analysis

## U-08 - Inhomogeneous collapse/bounce, black-hole interior, horizons/junction conditions

- **Former status:** UNRESOLVED (GAP-13)
- **Disposition:** NOT_RESOLVED
- **Resolution:** Not resolved. No inhomogeneous solution, viability proof, horizon formation or Riemann-Cartan junction conditions exist; Phase 6/7/8 gate remains NO-GO/blocked.
- **Evidence:** THEORETICAL_GAPS_ASSESSMENT.md (v12.1) GAP-13
- **Remaining:** open research programme; no black-hole interior or baby-universe claim

## U-09 - Local database baseline difference (lab.sqlite3)

- **Former status:** excluded/blocked in v12
- **Disposition:** RESOLVED_POLICY
- **Resolution:** Intentional exclusion: database preserved as found in emergency preservation archive (SHA-256 e5c3261e...); no substitute DB; not a scientific defect.
- **Evidence:** preservation_verification.json (v12.1); DATABASE_HANDLING.md
- **Remaining:** none; remains excluded from all public archives

## U-10 - Independent human mathematical peer review

- **Former status:** not performed
- **Disposition:** EXTERNAL_NOT_PERFORMED
- **Resolution:** Cannot be performed by the AI agent; remains an external requirement before publication.
- **Evidence:** publication_readiness_report.md (v12.1)
- **Remaining:** requires human reviewer(s) and explicit publication authorization

## U-11 - Archive reproducibility, T-62 and regression tests

- **Former status:** BLOCKED in v12.0.0; repaired in v12.1
- **Disposition:** RESOLVED
- **Resolution:** Resolved in v12.1: quarantine record, successor-based T-62, 11-test suite independent of excluded originals, clean-room PASS (6/6 targets, 11/11 tests).
- **Evidence:** research/remediation_v12_1_2026-12-25/; research/publication/release_2026-12-25_v12_1_candidate/clean_room_validation_report.md
- **Remaining:** none

