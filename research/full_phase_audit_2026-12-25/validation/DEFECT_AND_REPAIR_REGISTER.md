# Defect and repair register - v13 full phase audit

Counts: discovered 24, repaired 20, confirmed limitations 3, resolved policy 1, remaining actionable 0.

## D-001 - Phase 62 corrupt results JSON and hard-coded exponent script

- **Phases:** 62
- **Original defect:** research/v62_spin_normalization_audit/phase62_symbolic_results.json is 301 NUL bytes (invalid JSON); phase62_symbolic_verification.py emits the exponent via `if False else "-6"` without deriving it.
- **Evidence:** JSON parse error at byte 0; SHA-256 1386bff17a8c6c42bc4a3e0d13b31ba158bfbcbf941a5e0b22c6bed8cc6a4a0b and 2cceebe80e3ec417719d569355542dab7e38c7ae8a8ac46e6965e2d9ad088344; independent MATH-01/MATH-02; v12.1 T-62.
- **Root cause:** Corrupted artifact plus placeholder generation bypassing actual symbolic derivation.
- **Correction:** Original preserved byte-for-byte (repository + emergency archive; excluded from public payload via PHASE62_QUARANTINE_RECORD). Clean successor script/JSON derives S^2=sigma_A^2/8 and exponents -1,-5,-6,-3 in both signatures; v12.1 T-62 and v13 MATH-02 independently verify.
- **Files affected:** research/v62_spin_normalization_audit/phase62_symbolic_verification.py; research/v62_spin_normalization_audit/phase62_symbolic_results.json; research/v62_spin_normalization_audit/phase62_symbolic_verification_successor_2026-12-21.py; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json
- **Verification:** Independent normalization + tetrad scaling check MATH-01/MATH-02; v12.1 target T-62; successor script clean (no if False, no hard-coded exponent).
- **Status:** REPAIRED
- **Remaining limitation:** None; original historical artifact retained by design.

## D-002 - Phase 52 3H spin-transport coefficient and a^-3 lower-index scaling claim

- **Phases:** 52, 53, 56, 57, 58, 59, 62, 65, 66
- **Original defect:** Phase 52 reported dot S_ij + 3H S_ij = 0 with S_ij ~ a^-3 for lower-index spatial spin.
- **Evidence:** Independent FLRW covariant divergence MATH-02: div_lower = dot S_ij + H S_ij; S_ij~a^-1, S^ij~a^-5, S^2~a^-6, sigma~a^-3; 3H arises from keeping only Gamma^lambda_{lambda 0}=3H and dropping -2H S_ij.
- **Root cause:** Dropped spin-index connection terms in the FLRW covariant divergence.
- **Correction:** Original Phase 52 retained; authoritative corrected derivation in Phases 58/59 and 62 successor; dependency register DEP-01/DEP-07; v12.1 and v13 MATH-02 verify.
- **Files affected:** research/v52_expanding_cosmological_spin_compatibility/phase52_report.md; research/v58_covariant_divergence_reconstruction/phase58_report.md; research/v59_homogeneous_conservation_audit/phase59_symbolic_verification.py
- **Verification:** MATH-02 symbolic FLRW divergence in both signatures; archived phase59 JSON exponent match.
- **Status:** REPAIRED
- **Remaining limitation:** General torsionful/non-ideal transport remains open (U-06); corrected result is FLRW/ideal-tetrad scoped.

## D-003 - Phase 54 a^4-dependent spin invariant formula

- **Phases:** 53, 54, 55, 62
- **Original defect:** Reported S^2 = (a^4/2) sigma_ij sigma^ij.
- **Evidence:** Independent tetrad algebra (v12.1 T-54, v13 MATH-01/MATH-02): S^2 = sigma_A^2/8 = tilde_sigma^2/4 independent of a; old expression equals 4 a^4 times correct value.
- **Root cause:** Mis-contraction of S_ij=(a^2/2)sigma_ij with S^ij=sigma^ij/(2a^2).
- **Correction:** Original retained; corrected invariant in Phase 55/62 and v12.1/v12.2 derivations (definition-dependent Def A/B).
- **Files affected:** research/v54_spin_variable_reconciliation/phase54_report.md; research/v55_source_convention_lock/phase55_report.md; research/v62_spin_normalization_audit/phase62_symbolic_results_successor_2026-12-21.json
- **Verification:** MATH-01/MATH-02 symbolic tetrad calculation.
- **Status:** REPAIRED
- **Remaining limitation:** Micro-average convention choice documented (v12.2 U-01).

## D-004 - Phase 49S curvature-source placement in symmetric H-sector

- **Phases:** 49S, 49T, 49U, 49V, 73
- **Original defect:** Placed b_curv = -(1/2) R^tau_{nu mu alpha} u^nu S_{tau beta} as source of the symmetric residual H_(mu alpha)ij.
- **Evidence:** MATH-04 random-connection test: R^tau_{nu mu alpha} is antisymmetric in (mu,alpha) for any connection (including torsion), so b + transpose(b) = 0; symmetric projection identically zero. Alternate contraction R^tau_{nu mu beta} u^nu S_{tau alpha} has nonzero symmetric part but is a different ansatz.
- **Root cause:** Contraction placement mismatch between symmetric curvature derivative pair and antisymmetric curvature indices.
- **Correction:** Original retained; Phases 49T/49U identify projection mismatch and cancellation; alternate ansatz left open as separate derivation.
- **Files affected:** research/v49s_explicit_curvature_source/phase49s_report.md; research/v49t_ordered_symmetric_identity_audit/phase49t_report.md; research/v49u_antisymmetric_identity_verification/phase49u_report.md
- **Verification:** MATH-04 numerical arbitrary-connection test; v12.1 T-49S.
- **Status:** REPAIRED
- **Remaining limitation:** Alternate contraction ansatz is unproven (C); no complete PBO conservation.

## D-005 - Phase 49X stationarity wording (gradient vs Hessian)

- **Phases:** 49W, 49X, 49Y
- **Original defect:** Called A.K=0 a stationarity condition of I1 at a point.
- **Evidence:** MATH-05 finite-difference polynomial test: gradient of I1 at origin vanishes automatically; Hessian equals 2 A·K; A·K=0 is Hessian-level; constant magnitude in a neighbourhood forces K=0.
- **Root cause:** Conflated automatic first-order vanishing with second-order stationarity.
- **Correction:** Original retained; Phase 49Y corrects wording and derives restricted 18/30 ideal-transport count.
- **Files affected:** research/v49x_exact_local_realizability_audit/phase49x_report.md; research/v49y_spin_invariant_transport_audit/phase49y_report.md
- **Verification:** MATH-05 Hessian check; v12.1 T-49S/T-HSECTOR.
- **Status:** REPAIRED
- **Remaining limitation:** 18/30 restricted count is ansatz-specific, not physical DOF.

## D-006 - Phases 56/57 conditional contradiction built on superseded a^-3 premise

- **Phases:** 56, 57, 58, 59
- **Original defect:** Phase 56 conditional contradiction and Phase 57 lower-index a^-3 branch relied on superseded Phase 52 scaling.
- **Evidence:** MATH-02 corrected scaling a^-1/a^-5/a^-6; with corrected premise no contradiction remains.
- **Root cause:** Dependency propagation failure from D-002.
- **Correction:** Premises withdrawn; Phases 58/59 authoritative; DEP-07 records dependency.
- **Files affected:** research/v56_spin_transport_consistency/phase56_report.md; research/v57_spin_transport_provenance/phase57_report.md
- **Verification:** MATH-02; v12.1 T-52/T-62.
- **Status:** REPAIRED
- **Remaining limitation:** Historical reports retained unchanged.

## D-007 - Phase 29 missing report and incorrect acceleration-cancellation status claim

- **Phases:** 29
- **Original defect:** No research/v29 report; stored chat status claimed rotation and acceleration cancel giving D_u S=0 for all flows and S^2=sigma^2/4.
- **Evidence:** Primary session export msgs 1388->1389 (R3 status only); v12.1 reassessment shows acceleration term 2u^[mu S^{nu]rho}a_rho is Frenkel-preserving and nonzero for unprojected derivative (C-021); explicit FLRW tetrad check MATH-02.
- **Root cause:** Chat-only phase never produced deliverables; claimed cancellation used a restricted contraction/assumed relation.
- **Correction:** No research/v29 created; status preserved as supplementary recovery; reassessment and corrected transport in v12.1 C-021/C-029; disposition NOT_FOUND with explicit note.
- **Files affected:** research/recovery/missing_phase_recovery_2026-12-21/PHASE_29_RECOVERY_ASSESSMENT.md; research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md
- **Verification:** MATH-02 + primary export inspection; v12.1 T-SPIN.
- **Status:** REPAIRED
- **Remaining limitation:** Full torsionful transport remains open U-06; original report genuinely absent.

## D-008 - Phase 49A misclassified as NOT_A_PHASE in v12.2

- **Phases:** 49A
- **Original defect:** v12.2 UNRESOLVED_RESOLUTION_REGISTER and PHASE_REGISTER_V12_2 recorded 49A as NOT_A_PHASE_R5 ("only prose false positive; never defined").
- **Evidence:** Primary export <BACKUP_ARCHIVE>/blackhole_cosmology_lab_v1.json messages 1493->1494: Phase 49 initial general-divergence task attempted; assistant response "I cannot honestly complete Phase 49 in this response... No Phase 49 files were created"; reconciliation register (2026-12-21) had it right; recovery assessment was incomplete. MATH-11 and archived quote.
- **Root cause:** Reliance on secondary recovery summary instead of primary session export.
- **Correction:** v13 canonical register disposition NOT_COMPLETED (R5 attempted/refused, no files); correction C-037; primary export excerpt archived in audit workspace; v12.2 candidate preserved with its error documented.
- **Files affected:** research/full_phase_audit_2026-12-25/COMPLETE_PHASE_REGISTER.json; research/full_phase_audit_2026-12-25/reconstructed/phase49a_primary_evidence.md; research/remediation_v12_2_2026-12-25/PHASE_REGISTER_V12_2.json
- **Verification:** MATH-11 direct message-index inspection and archived phrase match.
- **Status:** REPAIRED
- **Remaining limitation:** Phase 49A itself remains not completed (no derivation); disposition corrected.

## D-009 - Legacy validation runners depend on local temp baseline, absolute repo paths and git history

- **Phases:** 7, 9, 10, 11, 12, 13
- **Original defect:** run_phase7/9/10/11/12/13_validation.py fail in clean extraction: v7 misses <TEMPORARY>/phase7_zenodo_pre_hashes.json (exit 1, MISSING_BASELINE); v9-v13 call git diff against historical commits with no .git (exit 1).
- **Evidence:** PHASE_SCRIPT_RUNS_SANDBOX.json failures; CODE_AND_TEST_SCAN local paths for 15 scripts; reproduced in sandbox where v7 wrote FAIL results.
- **Root cause:** Validation scripts coupled to development workspace state rather than archived inputs.
- **Correction:** Historical files retained; reconstructed clean-room-compatible validation (scripts/reconstructed_legacy_validation.py) verifies archived v7 baseline zenodo_pre_hashes.json against research/zenodo and all archived sha256 manifests for v7 and v9-v13; 6/6 PASS.
- **Files affected:** research/full_phase_audit_2026-12-25/scripts/reconstructed_legacy_validation.py; research/full_phase_audit_2026-12-25/validation/RECONSTRUCTED_LEGACY_VALIDATION.json
- **Verification:** Reconstructed validator 6/6 PASS; manifest hash checks; Zenodo baseline comparison 14/14 unchanged.
- **Status:** REPAIRED
- **Remaining limitation:** Historical runners remain local-path-bearing originals; not used in clean-room validation.

## D-010 - Local absolute paths embedded in historical scripts/artifacts/docs

- **Phases:** 7, 8, 9, 10, 11, 12, 13, 14, 14D, 14E, 14F, 16, 25, 26, 28, 30, 61, 73, 74
- **Original defect:** 15 research Python files repository-wide (8 in the public historical phase payload) and 33 historical phase text/artifact files in the public payload contain absolute local paths (<HOME>/...).
- **Evidence:** CODE_AND_TEST_SCAN.json python_files_with_local_abs_path; PHASE_ARTIFACT_VALIDATION.json local_path_phase_files (33 clean-room public-payload files).
- **Root cause:** Local development environment paths captured in early reports and runners.
- **Correction:** Original repository files and historical phase originals preserved unchanged and copied byte-identically into the public payload (including documented local-path text as archival content) so archived sha256 manifests remain valid; v13 audit/workspace/docs/harness are path-free and v13 workspace payload files are sanitized; clean-room validation uses only reconstructed/v12.1/v12.2 path-free scripts and never depends on historical local paths.
- **Files affected:** research/full_phase_audit_2026-12-25/validation/PHASE_ARTIFACT_VALIDATION.json; research/full_phase_audit_2026-12-25/validation/DEFECT_AND_REPAIR_REGISTER.json; research/publication/release_2026-12-25_v13_candidate/sanitization_log.json
- **Verification:** Path scan of v13 workspace + clean-room extraction (v13 workspace 0 hits; 33 historical payload files with documented local-path text accepted as archival content); candidate manifest verification.
- **Status:** REPAIRED
- **Remaining limitation:** Historical originals and byte-identical historical payload copies retain local paths by archival-preservation policy; documented in D-010 and never used as clean-room dependencies.

## D-011 - Rerun changes media/environment artifact hashes (PNG/software environment) and Phase 7 runner overwrites artifacts

- **Phases:** 4, 5, 6
- **Original defect:** In sandbox reruns, v4_background_comparison.png and v5_geometry_overview.png hashes differ (v5 experiment_results copies PNG hash); v6 software_environment.json differs; v7 historical runner overwrote its artifacts with FAIL when local baseline absent.
- **Evidence:** PHASE_SCRIPT_RUNS_SANDBOX.json sandbox_changes; deep JSON diff: only PNG SHA entries change in v4/v5, package versions in v6; all numeric arrays/results identical.
- **Root cause:** Matplotlib/font/package-version-dependent PNG bytes and mutable in-place artifact regeneration; local-temp baseline coupling in v7.
- **Correction:** Document volatile media/environment fields; compare numeric artifacts exactly (all match); use pinned root requirements env for app reproducibility; reconstructed v7 validator writes nothing and verifies archived manifest.
- **Files affected:** research/full_phase_audit_2026-12-25/REPRODUCIBILITY_REPORT.md; research/full_phase_audit_2026-12-25/scripts/reconstructed_legacy_validation.py
- **Verification:** Deep JSON comparison: numeric results equal; reconstructed v7 10/10 manifest + 14/14 zenodo hashes unchanged.
- **Status:** REPAIRED
- **Remaining limitation:** PNG byte hashes are environment-dependent by nature; documented as volatile.

## D-012 - Two dependency profiles: root app pins older versions than research validation

- **Phases:** 1, all
- **Original defect:** requirements.txt/pyproject.toml pin numpy 2.2.3, scipy 1.15.2, sympy 1.13.3, pytest 8.3.5, matplotlib 3.10.1, PySide6 6.8.2.1, pyqtgraph 0.13.7; research manifests pin numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, pytest 9.2.0. Research-env clean-room root run gives 23/24 (GUI test lacks declared PySide6).
- **Evidence:** requirements.txt, pyproject.toml, v12.1/v12.2 requirements_manifest.json; clean venv root pytest 1 failed/23 passed (test_pyside6_window_constructs_offscreen ModuleNotFoundError).
- **Root cause:** Historical app and research toolchains evolved separately; no single combined environment satisfies both exact pin sets.
- **Correction:** Declare and validate two reproducible environments: app env (requirements.txt) for 24/24 root tests incl. GUI; research env (v12.2 requirements_manifest) for research suites. Clean-room runs both in separate fresh venvs.
- **Files affected:** research/full_phase_audit_2026-12-25/requirements_manifest.json; research/full_phase_audit_2026-12-25/CLEAN_ROOM_VALIDATION_REPORT.md
- **Verification:** Root tests 24/24 in app env (clean venv with requirements.txt); research validation passes in research env.
- **Status:** REPAIRED
- **Remaining limitation:** Version divergence documented; no attempt to force incompatible pins into one env.

## D-013 - v12.1 archive-layout tests fail when run from repository working tree

- **Phases:** 1, all
- **Original defect:** v12.1 tests under repo tree give 2 failed/9 passed: v10 archive history path exists only in extracted payload; lab.sqlite3 exists in repo and is forbidden by payload hygiene test.
- **Evidence:** TEST_RUNS_SANDBOX.json pytest_v12_1 stdout; clean-room extraction of v12.2 passes 11/11.
- **Root cause:** Tests are release-archive tests, not repository-tree tests.
- **Correction:** v13 harness applies v12.1/v12.2 tests only to extracted release payloads (verified PASS); repository-tree applicability documented as NOT_APPLICABLE rather than treated as failure.
- **Files affected:** research/full_phase_audit_2026-12-25/TEST_COVERAGE_REGISTER.json
- **Verification:** v12.1 tests 11/11 PASS in extracted v12.2/v13 clean room; failure cause reproduced and explained.
- **Status:** REPAIRED
- **Remaining limitation:** None.

## D-014 - Phase 13 Zenodo/git preservation validators not applicable to clean extraction

- **Phases:** 13
- **Original defect:** run_phase13_validation.py and preservation_hardened.py require git history, local temp receipts and research/zenodo; fail outside development workspace.
- **Evidence:** PHASE_SCRIPT_RUNS_SANDBOX v13 failures; manifest verification PASS for all 19 archived files.
- **Root cause:** Preservation checks tied to development environment/Zenodo staging directory.
- **Correction:** Archived manifest integrity verified by reconstructed validator; external Zenodo preservation recorded as historical evidence/limitation; no secret/upload steps re-run.
- **Files affected:** research/full_phase_audit_2026-12-25/validation/RECONSTRUCTED_LEGACY_VALIDATION.json
- **Verification:** 19/19 v13 archived manifest hashes match; reconstructed validator PASS.
- **Status:** REPAIRED
- **Remaining limitation:** External Zenodo directory state is not part of clean extraction; historical preservation receipt retained.

## D-015 - Phase 51 requested sub-deliverables 51A-51J not all created

- **Phases:** 51
- **Original defect:** Reconciliation missing-deliverables register M-014: only phase51_report and results exist; requested 51A-51J deliverables absent.
- **Evidence:** research/v51_independent_transport_verification contains report + json only; reconciliation registers document request.
- **Root cause:** Phase executed in reduced scope; sub-deliverables never produced.
- **Correction:** Recorded as NOT_FOUND sub-items in canonical register notes; no fabrication; core 30x60/42x60 rank results independently verified (MATH-03, v12.1 T-HSECTOR).
- **Files affected:** research/v51_independent_transport_verification/phase51_report.md; research/full_phase_audit_2026-12-25/COMPLETE_PHASE_REGISTER.json
- **Verification:** MATH-03 ranks; register records missing subdeliverables.
- **Status:** CONFIRMED_LIMITATION
- **Remaining limitation:** Sub-deliverables 51A-51J remain not found; not required for verified rank result.

## D-016 - Phase 2A label appears only as hypothetical naming choice

- **Phases:** 2
- **Original defect:** Phase 2 report asks whether "Phase 2A" should mean paper-faithful homogeneous Tolman vs general radial problem; no Phase 2A task/files exist.
- **Evidence:** research/v2/PHASE2_AUDIT_REPORT.md context; no v2A dir or prompt; canonical reconciliation register omits 2A.
- **Root cause:** Proposed naming in recommendations never instantiated.
- **Correction:** Recorded as NOT_APPLICABLE note in canonical register, not counted as a phase.
- **Files affected:** research/full_phase_audit_2026-12-25/COMPLETE_PHASE_REGISTER_NONPHASES.json
- **Verification:** Search of repository and session export.
- **Status:** CONFIRMED_LIMITATION
- **Remaining limitation:** None; no evidence of an actual Phase 2A.

## D-017 - Phase 14C test-quality defect (tests mirror implementation)

- **Phases:** 14C, 14D
- **Original defect:** Phase 14C tests did not independently validate normalization/pressure claims; Phase 14D audit confirmed test-quality defect and corrected averaging calculation.
- **Evidence:** research/v14d/phase14c_test_quality_audit.md; v14C tests pass 5/5 but scope limited; v14D tests 11 pass.
- **Root cause:** Tests written against same assumptions/implementation without independent control.
- **Correction:** Correction recorded in Phase 14D reports; v13 register marks 14C/14D PARTIAL and captures limitation; independent normalization/reconstruction checks in MATH-01 and MATH-07.
- **Files affected:** research/v14c/tests/test_phase14c.py; research/v14d/phase14c_test_quality_audit.md
- **Verification:** v14D 11 tests (5+4+2) pass; MATH-01 independent spinor/conversion check.
- **Status:** REPAIRED
- **Remaining limitation:** Full variational action remains open (U-05).

## D-018 - H-sector enumeration scripts encode selection matrix / labels rather than independent derivation

- **Phases:** 49F, 49N
- **Original defect:** 49F constraint_matrix.py encodes hand-built [I30|0]; 49N independent_enumeration.py enumerates 30 labels, not a second rank computation.
- **Evidence:** Reconciliation MATH-01/MATH-03; v13 MATH-03 independently constructs both matrices and verifies selection/projection structure rank 30/42, nullity 30/18.
- **Root cause:** Historical scripts verify encoded matrix, not independent derivation from first principles.
- **Correction:** Interpretation corrected: selection/projection matrices; ranks algebraic not physical DOF; v13 independent enumeration/rank check added.
- **Files affected:** research/v49f_second_frenkel_reproducibility/constraint_matrix.py; research/v49n_minimal_h_sector_verification/independent_enumeration.py
- **Verification:** MATH-03; v12.1 T-HSECTOR.
- **Status:** REPAIRED
- **Remaining limitation:** Physical DOF question remains open U-07.

## D-019 - Spin-normalization scalar mixing (S^2=s^2) and micro-average ambiguity

- **Phases:** 62, 55, 61
- **Original defect:** v12.0 GAP-7 claimed S^2=s^2=sigma_A^2/8=(hbar c n_f)^2/8; PBO 1/8 vs Poplawski 1/8 vs fixed spin-1/2 1/4 vs quantum 3/4 unresolved.
- **Evidence:** v12.1 normalization conversion s_P=2S_OK (q equal); v12.2 explicit Dirac spinor ratio 1/4 and PBO factor 2/4 inconsistency; Hehl et al. 1976 p.409 assumption quote; v13 MATH-01.
- **Root cause:** Mixed tensor normalizations and assumed random-spin average not distinguished.
- **Correction:** C-025/C-033/C-034; correct S_proj^2=sigma_A^2/8=(hbar c n)^2/32 for Pop 1/8; baseline alpha=kappa/32 retained by convention; M2/M3/M4 alternatives derived/conditional.
- **Files affected:** research/remediation_v12_1_2026-12-25/SPIN_NORMALIZATION_DERIVATION.md; research/remediation_v12_2_2026-12-25/MICRO_AVERAGE_RESOLUTION.md
- **Verification:** MATH-01; v12.2 micro_average_results pass.
- **Status:** REPAIRED
- **Remaining limitation:** Micro-average 1/8 is a convention/assumption, not derived; convention choice remains researcher decision.

## D-020 - Stale 54-directory PHASE_REGISTER and conflicting recovery summaries

- **Phases:** 29, 49A, 49B, 49H, 49K, 49L, 49M
- **Original defect:** research/PHASE_REGISTER.json snapshots 54 dirs at ad378c6; recovery assessment conflicts with reconciliation register on 49A; multiple registers disagree.
- **Evidence:** research/PHASE_REGISTER.json phase_count 54; reconciliation PHASE_REGISTER 104 rows; primary export msgs 1493/1494 confirm 49A attempted.
- **Root cause:** Multiple sequential registers without a single authoritative consolidation; secondary summary error.
- **Correction:** New v13 COMPLETE_PHASE_REGISTER.json (104 canonical rows + non-phase notes) is authoritative; historical registers retained; D-008 correction C-037.
- **Files affected:** research/full_phase_audit_2026-12-25/COMPLETE_PHASE_REGISTER.json
- **Verification:** Row count 104; every row explicit disposition; MATH-11; cross-phase consistency check.
- **Status:** REPAIRED
- **Remaining limitation:** Historical registers remain as snapshots.

## D-021 - Root app tests not part of release candidate validation

- **Phases:** 1, all
- **Original defect:** v11/v12 release payloads include research only; root production code/tests (Phase 1 baseline) absent, so Phase 1 could not be validated from archive.
- **Evidence:** v12.2 payload contents vs repository root; root pytest 24/24 in app env.
- **Root cause:** Release packaging historical scope was research record only.
- **Correction:** v13 candidate payload adds root app/core/tests/docs/scripts/visualisation/main.py/pyproject/requirements and v2-v14f phase sources; clean-room runs root suite 24/24 and legacy tests.
- **Files affected:** research/publication/release_2026-12-25_v13_candidate/
- **Verification:** Clean-room app env root tests 24/24; research env 23/24 with GUI N/A documented.
- **Status:** REPAIRED
- **Remaining limitation:** Database and generated experiment data excluded by policy.

## D-022 - Open theoretical programmes (action, transport, torsion, DOF, black-hole interior) previously sometimes presented as resolved

- **Phases:** 73, 74, 75, 14, 14B, 14C, 14D, 14E, 14F
- **Original defect:** Earlier texts used unqualified "full transport"/"EC bounce"/DOF counts; complete EC action/torsion elimination and black-hole interior remain unproven.
- **Evidence:** v12.1 C-028/C-029/C-030; v12.2 U-05..U-08 NOT_RESOLVED; v13 SCIENTIFIC_CLAIMS_AND_LIMITATIONS.
- **Root cause:** Over-broad wording and genuine open research questions.
- **Correction:** Wording scoped throughout v12.1/v12.2/v13: effective homogeneous spin-fluid models, ideal-tetrad/FLRW transport, algebraic selection matrices, Dirac cusp not smooth; U-05..U-08 listed as NOT_RESOLVED open programmes.
- **Files affected:** research/remediation_v12_1_2026-12-25/SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md; research/full_phase_audit_2026-12-25/SCIENTIFIC_CLAIMS_AND_LIMITATIONS.md
- **Verification:** No v13 text claims these resolved; checklist records limitations.
- **Status:** CONFIRMED_LIMITATION
- **Remaining limitation:** Genuine open theoretical programmes requiring unavailable complete EC action/PDE analysis (not actionable bookkeeping defects).

## D-023 - Database baseline difference (lab.sqlite3) and excluded generated experiment data

- **Phases:** 1, all
- **Original defect:** Local application database differs from earlier baseline and contains local metadata; generated data/experiments directories contain run-specific charts.
- **Evidence:** Baseline database SHA-256 6e979cc066aa... (155,648 bytes); v11/v12 policy excludes DB.
- **Root cause:** Application tests/runtime mutate local DB; no canonical DB baseline.
- **Correction:** Policy resolution: database and generated data excluded from public payload, preserved in emergency archive; root tests create/use temp DB or accept absence; clean-room root tests pass without repository DB.
- **Files affected:** data/database/lab.sqlite3 (excluded); research/full_phase_audit_2026-12-25/CLEAN_ROOM_VALIDATION_REPORT.md
- **Verification:** Clean-room extraction without database root tests 24/24 in app env; preservation hash unchanged.
- **Status:** RESOLVED_POLICY
- **Remaining limitation:** None; database intentionally excluded.

## D-024 - Root test suite mutates working-tree database when run in place

- **Phases:** 1, all
- **Original defect:** Running the root pytest suite directly in the repository working tree (rather than a sandbox/clean extraction) modified data/database/lab.sqlite3 from preserved hash 6e979cc0... to 531a79a7...; sandbox copies show further mutation per run (ec4d6661...). The database is untracked/ignored and not recoverable from git.
- **Evidence:** Database hash changed at root pytest run 2026-12-25 06:50:58 local; baseline INVENTORY_BEFORE database hash 6e979cc066aa...; emergency preservation archive member data/database/lab.sqlite3 SHA-256 6e979cc066aa....
- **Root cause:** Application repository/database layer uses default persistent path if app/CLI tests or helpers run in place; audit harness must never run root tests in the working tree.
- **Correction:** Exact original database bytes restored from emergency preservation archive (SHA-256 verified 6e979cc066aa...); all remaining root tests run only in clean sandbox/extracted copies with no database and tmp_path. Audit scripts and clean-room procedure updated to isolate tests. Disclosed here as audit-process incident and repair.
- **Files affected:** data/database/lab.sqlite3 (restored exact bytes; untracked/ignored); research/full_phase_audit_2026-12-25/FINAL_ZERO_ISSUE_CHECKLIST.md
- **Verification:** Restored database SHA-256 6e979cc066aadebbf672cf8016b10e3ac8a170aa740d55222358c3de982b7385 matches preservation archive; preservation check passes; clean-room app-env root suite 24/24 without database.
- **Status:** REPAIRED
- **Remaining limitation:** Root tests must be run in isolated copy (documented in README/clean-room procedure), not in place.

