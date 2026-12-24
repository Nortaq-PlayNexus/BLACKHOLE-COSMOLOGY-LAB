# Publication readiness report - v13.0.0 candidate

**Post-publication status:** PUBLISHED on Zenodo on 2026-12-25 as version `13.0.0`, DOI `10.5281/zenodo.25614183` (record `25614183`, concept DOI `10.5281/zenodo.25312341`), after explicit researcher publication instruction. See `PUBLISHED.md` and `publication_receipt.json`. The assessment below records the pre-publication readiness review.

**Verdict: PASSES engineering zero-issue criteria and independent clean-room validation; READY FOR HUMAN REVIEW, NOT AUTHORIZED FOR PUBLICATION.** Scientific completeness remains partial/conditional: U-05..U-08 are genuine open theoretical programmes, explicitly NOT_RESOLVED. Before publication, no upload, DOI reservation, Zenodo change or git push occurred; the subsequent explicitly authorized publication is documented above and in `PUBLISHED.md`.

| Item | Result |
| --- | --- |
| v12.0.0 candidate | BLOCKED / superseded; preserved unchanged (`2285d997…`) |
| v12.1.0, v12.2.0 candidates | Superseded; preserved unchanged (`9b2bcaa4…`, `d051bc13…`) |
| v13.0.0 candidate archive | `BLACKHOLE-COSMOLOGY-LAB-research-v13-full-phase-audit.zip`, 15,537,940 bytes, SHA-256 `a3d221dc17565d0b57427cc00da8350d5168e479dd2040824f18184f97ee1de8`, 871 files |
| Fresh extraction | PASS 871/871; 0 missing/mismatch/extra; SHA256SUMS 871 entries match; no database/caches/corrupt originals |
| Clean-room validation | PASS: research profile v13 12/12 tests, math 11/11, legacy 6/6; v12.2 12/12; v12.1 6/6 targets & 11/11 tests; app profile root 24/24 incl PySide6 GUI; 35 regenerated JSONs match archived (volatile fields excluded); independent re-derivations PASS |
| Preservation | PASS: v11, v10, v12.0, v12.1, v12.2 archives/candidates, emergency archive, database (`6e979cc0…`) unchanged |

## Audit counts

- Canonical phases: 104 (phases 1-75 plus 14B-14F and 49A-49Y).
- Individually audited: 104.
- Reconstructed and verified: 3 (Phases 52, 54, 62); reconstructed legacy clean validation for 6 phases (7, 9, 10, 11, 12, 13).
- Dispositions: PASS 1; PASS_WITH_LIMITATIONS 20; RECONSTRUCTED_AND_VERIFIED 3; PARTIAL 68; BLOCKED 2; NOT_COMPLETED 6; NOT_FOUND 1; UNRESOLVED 3.
- Defects: 24 discovered, 20 repaired, 3 confirmed limitations, 1 policy-resolved, **0 remaining actionable engineering defects**.
- Tests: root 24/24 (app profile); legacy phase suites v3-v15 all pass; v12.2 12/12; v12.1 archive tests 11/11; v13 audit 12/12.
- Independent math checks: 11/11 PASS.

## Engineering defects resolved (highlights)

- Phase 62 corrupt NUL JSON/hard-coded script → clean successor + independent verification (D-001).
- Phase 52 3H/a^-3, Phase 54 a^4 invariant, 49S projection placement, 49X gradient-vs-Hessian, 56/57 superseded premise → corrected successors independently verified (D-002..D-006).
- Phase 29 missing report/status claim → NOT_FOUND with reassessment (D-007).
- Phase 49A v12.2 misclassification → NOT_COMPLETED using primary export msgs 1493->1494; archived evidence (D-008/C-037).
- Legacy validation runners local-temp/git dependence → reconstructed clean validators 6/6 PASS; originals preserved (D-009, D-014).
- Local absolute paths in historical files → documented (D-010); v13 harness/workspace path-free; originals preserved byte-identically.
- PNG/env artifact hash volatility → documented; numeric artifacts identical (D-011).
- Two dependency profiles declared/validated (D-012); archive-layout tests applicability documented (D-013); 51 sub-deliverables missing recorded (D-015); 2A non-phase note (D-016); 14C test-quality defect captured (D-017); H-sector selection-matrix interpretation corrected (D-018); normalization mixing/micro-average resolved (D-019); stale 54-directory register consolidated into 104-row register (D-020); root/Phase 1 sources added to payload (D-021); open theoretical programmes explicitly NOT_RESOLVED (D-022); database policy (D-023); root-test working-tree DB mutation incident restored exact original bytes from preservation archive and test isolation documented (D-024).

## Remaining limitations (not actionable engineering defects)

- U-05 first-principles torsion elimination/complete EC action (open theoretical programme).
- U-06 full torsionful/non-ideal spin transport/conservation (open).
- U-07 physical DOF/strong hyperbolicity/constraint propagation (open).
- U-08 inhomogeneous collapse/bounce, black-hole interior, horizons/junctions (open; GAP-13 UNRESOLVED).
- Independent human mathematical peer review not performed (external requirement).
- Spin-fluid bounce models are effective homogeneous fluid truncations violating NEC/SEC/WEC/DEC at bounce; Dirac branch bounce is a cusp with distributional curvature, not smooth regular; micro-average 1/8 is a source convention/assumption (baseline alpha=kappa/32 retained by convention; alternatives M2/M3/M4 derived/conditional).
- 33 historical phase files retain documented local-path text (archival preservation); 51A-51J sub-deliverables not found; Phase 29 report does not exist; PNG byte hashes vary with matplotlib version.
- Database and generated experiment data excluded by policy; database restored to exact preserved hash after D-024 incident.

## Conditions before publication

1. Explicit researcher authorization for a new Zenodo version.
2. Independent human review of derivations, audit dispositions and metadata.
3. Convention decision on spin micro-average (baseline alpha=kappa(ℏc)^2/32 vs M2/M3/M4/Dirac) and confirmation of non-claims/open items.
4. Confirmation of proposed metadata/version label 13.0.0.
5. Upload only as new version of concept DOI `10.5281/zenodo.25312341`, verify checksums, never modify v11 record `25608046` or earlier versions.

## Zenodo status (not executed)

Concept DOI `10.5281/zenodo.25312341`; published versions preserved: v9 record `25445214`, v10 record `25448271`, v11 record `25608046` (latest published). Local candidates v12.0.0 (BLOCKED), v12.1.0, v12.2.0, v13.0.0 never uploaded. Proposed v13.0.0: `isNewVersionOf` `10.5281/zenodo.25608046`; upload archive + manifest.json + metadata.json after authorization.
