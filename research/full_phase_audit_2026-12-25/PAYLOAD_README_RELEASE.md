# BLACKHOLE COSMOLOGY LAB research archive: full phase-by-phase integrity, reconstruction and zero-issue audit (v13.0.0 candidate)

This archive is a **proposed successor** (designated `13.0.0`) to published version `11.0.0` (Zenodo record `25608046`, DOI `10.5281/zenodo.25608046`, concept DOI `10.5281/zenodo.25312341`). It stacks the preserved v12.2.0 candidate payload (Phases 30-75, v12.0.0 historical remediation workspace, v12.1 remediation, v12.2 resolutions, historical v10 phases 15-28 archive) with the root production application/tests (Phase 1), Phase 2-14F sources, Phase 15-28 sources, and the additive v13 full-phase audit workspace.

**Status: local release candidate only - NOT uploaded, NOT published, no DOI reserved, no git push.** Earlier candidates (v12.0.0 BLOCKED; v12.1.0 and v12.2.0 superseded) remain preserved unchanged outside this payload. Historical originals remain in the repository and emergency preservation archive. Historical phase originals (v2-v28) and root application/Phase-1 files are included byte-identically to preserve archived manifests (retaining documented local-path text as archival content, D-010); added v13 workspace files are sanitized copies (local paths replaced by `<HOME>`, `<REPOSITORY>`, `<TEMPORARY>`, `<BACKUP_ARCHIVE>`), while original repository files are untouched.

## What is new in v13

- **Complete phase register:** 104 canonical rows (phases 1-75, 14B-14F, 49A-49Y) with explicit disposition for every phase: PASS 1, PASS_WITH_LIMITATIONS 20, RECONSTRUCTED_AND_VERIFIED 3 (52, 54, 62), PARTIAL 68, BLOCKED 2 (6, 8 solver gates), NOT_COMPLETED 6 (49A, 49B, 49H, 49K, 49L, 49M), NOT_FOUND 1 (29), UNRESOLVED 3 (14, 14E, 14F). Non-phase notes: 2A, 14A, 51A-51J.
- **Phase 49A correction:** v12.2 misclassified 49A as NOT_A_PHASE_R5; primary session export msgs 1493->1494 shows attempted/refused with no files. v13 disposition NOT_COMPLETED; D-008/C-037; archived evidence at `research/full_phase_audit_2026-12-25/reconstructed/phase49a_primary_evidence.md`.
- **Defect and repair register:** 24 defects discovered, 20 repaired, 3 confirmed limitations, 1 policy-resolved, 0 remaining actionable engineering defects. Includes Phase 52/54/62 reconstructions, 49S/49X/56/57 corrections, legacy validator local-path/git coupling, PNG media-hash volatility, two dependency profiles, 49A conflict, stale 54-directory register, and root-test working-tree database mutation incident restored from preservation archive (D-024; run root tests only in isolated copies).
- **Independent mathematical verification:** 11 checks (normalization conversion + Dirac spinor/PBO inconsistency, FLRW transport scaling, H-sector selection/projection ranks, 49S arbitrary-connection projection, 49X Hessian, spin-fluid M1-M4 bounces, Dirac temperature-law/cusp, Phase 46 counterexample, causal-bound incompatibility, closed-turn inequality, Phase 49A primary evidence) all PASS.
- **Reconstructed legacy validation:** Phases 7, 9, 10, 11, 12, 13 verified 6/6 PASS using archived manifests and repo-local v7 Zenodo baseline (replaces local-temp/git-dependent historical runners).
- **Tests:** root production/Phase 1 suite 24/24 in declared app environment; legacy phase suites all pass; v12.2 12/12; v12.1 archive tests 11/11 in extracted archive; v13 audit tests 12/12.
- **Two declared clean-room environments:** research profile (sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0) and application profile from `requirements.txt` (numpy 2.2.3, scipy 1.15.2, sympy 1.13.3, matplotlib 3.10.1, PySide6 6.8.2.1, pyqtgraph 0.13.7, pytest 8.3.5).

## Reproduce from this archive

Research profile (fresh venv from `research/full_phase_audit_2026-12-25/requirements_manifest.json`):

```text
python -B -X utf8 research/full_phase_audit_2026-12-25/scripts/run_full_audit.py
python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py
```

Application profile (fresh venv from root `requirements.txt`, for Phase 1 root suite incl. offscreen GUI):

```text
python -B -X utf8 -m pytest -q -p no:cacheprovider tests
```

No network, database, or original workspace is required. Database (`data/database/lab.sqlite3`) and generated app experiment data are excluded by policy and preserved in the emergency preservation archive.

## Scientific non-claims

No complete torsionful Einstein-Cartan action/solution, first-principles 1/8 spin-average derivation, full torsionful/non-ideal transport or total Noether conservation, physical degrees-of-freedom count, strong hyperbolicity/constraint propagation, smooth regular Dirac or inhomogeneous bounce, black-hole interior universe, baby universe, horizon or junction-condition result is claimed. Spin-fluid bounce models are effective homogeneous fluid truncations violating NEC/SEC/WEC/DEC at bounce; Dirac branch bounce is a cusp with distributional curvature; H-sector matrices are algebraic selection/projection matrices. Open theoretical programmes U-05..U-08 are explicitly NOT_RESOLVED. Most phases remain PARTIAL or C; not peer-reviewed; no novelty/priority claim. Previous published versions remain the archival record.
