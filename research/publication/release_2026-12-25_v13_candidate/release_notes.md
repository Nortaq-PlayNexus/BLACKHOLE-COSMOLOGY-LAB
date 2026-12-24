# Release notes - v13.0.0 candidate (NOT published)

- **Status:** local candidate; NOT uploaded, NOT published, no DOI reserved, no git push.
- **Basis:** published v11.0.0 (record 25608046, DOI 10.5281/zenodo.25608046, concept 10.5281/zenodo.25312341); retains complete v12.2.0 candidate payload; supersedes local candidates v12.2.0, v12.1.0 and v12.0.0 (all preserved unchanged).
- **Archive:** `BLACKHOLE-COSMOLOGY-LAB-research-v13-full-phase-audit.zip` (15,537,940 bytes, SHA-256 `a3d221dc17565d0b57427cc00da8350d5168e479dd2040824f18184f97ee1de8`, 871 files).
- **New in v13:**
  - Complete 104-row phase register (phases 1-75, 14B-14F, 49A-49Y) with explicit disposition every phase: PASS 1, PASS_WITH_LIMITATIONS 20, RECONSTRUCTED_AND_VERIFIED 3 (52, 54, 62), PARTIAL 68, BLOCKED 2 (6, 8), NOT_COMPLETED 6 (49A, 49B, 49H, 49K, 49L, 49M), NOT_FOUND 1 (29), UNRESOLVED 3 (14, 14E, 14F); non-phase notes 2A, 14A, 51A-51J.
  - Phase 49A correction: v12.2 `NOT_A_PHASE_R5` was inaccurate; primary export msgs 1493->1494 shows attempted/refused with no files → NOT_COMPLETED (D-008/C-037).
  - Defect/repair register: 24 discovered, 20 repaired, 3 confirmed limitations, 1 policy-resolved, 0 remaining actionable engineering defects.
  - Independent math audit 11/11 PASS: normalization/Dirac/PBO; FLRW transport; H-sector selection ranks; 49S projection; 49X Hessian; spin-fluid M1-M4 bounce; Dirac closure/cusp; Phase 46 counterexample; causal-bound incompatibility; closed-turn inequality; 49A primary evidence.
  - Reconstructed legacy validation 6/6 PASS for Phases 7, 9, 10, 11, 12, 13.
  - Root application/Phase 1 tests 24/24 in app clean-room env (PySide6 offscreen); v3-v15 phase tests pass; v12.2 12/12; v12.1 archive tests 11/11; v13 audit tests 12/12.
  - Two declared clean-room profiles: research (sympy 1.14.0/numpy 2.5.4/scipy 1.18.1/pytest 9.2.0) and application (`requirements.txt`: numpy 2.2.3/scipy 1.15.2/sympy 1.13.3/matplotlib 3.10.1/PySide6 6.8.2.1/pyqtgraph 0.13.7/pytest 8.3.5).
  - Added complete project sources: root application/tests, Phases 2-14F, Phases 15-28; v12.2 payload retained byte-identically except README.
- **Documented limitations retained:** U-05..U-08 open theoretical programmes NOT_RESOLVED; 33 historical phase files contain documented local-path text (originals preserved byte-identically; v13 harness path-free; no clean-room dependency); PNG hashes in Phases 4/5 vary with matplotlib version while numeric results match; database and generated experiment data excluded (database restored exactly after root-test in-place mutation incident D-024 and preserved); historical validation runners with local-temp/git coupling retained as originals and replaced by reconstructed clean validators.
- **Not claimed:** complete torsionful EC action/solution, derived 1/8 spin average, full torsionful/non-ideal transport/conservation, physical DOF count, strong hyperbolicity/constraint propagation, smooth regular Dirac/inhomogeneous bounce, black-hole interior/baby universe/horizon/junction results; not peer-reviewed.
- **Next step:** human review + explicit publication authorization; then create a new version from concept record `10.5281/zenodo.25312341` (latest published v11 `25608046`) using archive, manifest and proposed metadata. No upload/publication performed.
