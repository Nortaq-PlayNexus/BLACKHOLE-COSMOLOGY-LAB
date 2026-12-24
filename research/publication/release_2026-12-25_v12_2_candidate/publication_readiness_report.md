# Publication readiness report - v12.2.0 candidate

**Verdict: PASSES internal reproducibility and independent clean-room validation; READY FOR HUMAN REVIEW, NOT AUTHORIZED FOR PUBLICATION.** Any upload or publication requires new explicit authorization. No upload, DOI reservation, Zenodo change, publication or git push occurred in this pass.

| Item | Result |
| --- | --- |
| v12.0.0 candidate | **BLOCKED / superseded**; preserved unchanged |
| v12.1.0 candidate | Validated local candidate; **superseded** by v12.2; preserved unchanged (archive SHA-256 `9b2bcaa4…`, 14 files) |
| v12.2.0 candidate archive | `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-2.zip`, 2,455,252 bytes, SHA-256 `d051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0`, 234 files |
| Fresh extraction | **PASS** - 234/234 files; 0 missing/mismatch/extra; SHA256SUMS 234 entries match manifest; excluded originals/caches absent |
| Clean-room validation | **PASS** - fresh venv, declared dependencies only; v12.2: 12/12 tests + resolution checks; preserved v12.1: targets 6/6, tests 11/11; independent re-derivations PASS; regenerated outputs match archived |
| Preservation | **PASS** - v11 archive, v12.1 candidate (git clean vs commit `efc7f50`), v12.0.0 candidate (10 files), v10 archive, emergency preservation archive and database unchanged |

## 1. What v12.2 resolves

| Item | Former status | v12.2 disposition | Evidence |
| --- | --- | --- | --- |
| U-01 spin micro-average 1/8 vs 1/4 vs 3/4 | Class D unresolved | **RESOLVED as source convention/assumption**: Dirac spinor gives `1/4` (Pop) / `1/16` (OK/PBO); quantum Casimir `3/4`; `1/8` is explicitly assumed (Hehl et al. 1976 p.409), half of fixed magnitude | `MICRO_AVERAGE_RESOLUTION.md`; `validation/micro_average_results.json` |
| U-02 PBO printed `S²=ℏ²ρ²/8` | Class D | **RESOLVED as source inconsistency**: 2× PBO's own spin-1/2 value, 4× Popławski-converted; conditional M3 only | same |
| U-03 Dirac branch | C (continuity residual 6Hq_D) | **RESOLVED within Popławski 2012 Eqs. 11–26**: exact continuity, `T_cr`, `a_cr`, `v` Eq. 24; **cusp** with distributional curvature; NEC/SEC/WEC hold, DEC violated | `DIRAC_BRANCH_CLOSURE.md`; `validation/dirac_branch_results.json` |
| U-04 missing phases 29, 49A, 49B, 49H, 49K, 49L, 49M | 7× UNRESOLVED | **RESOLVED provenance/disposition**: no original report exists; 29 status R3; 49B/H/K/L/M attempted-not-completed R3; 49A never a phase R5; curated evidence included | `MISSING_PHASE_DISPOSITION.md`; `evidence/missing_phase_recovery_2026-12-21/` |
| U-11 archive reproducibility/T-62/tests | BLOCKED in v12.0 | **RESOLVED** in v12.1; re-validated in v12.2 clean room | v12.1 validation PASS |

## 2. What remains genuinely open (NOT_RESOLVED; stated as limitations, not archive blockers)

- **U-05** first-principles torsion elimination / complete EC action including derivative-stress `b_{(μα)β}` and torsionful Belinfante/Noether; factor-4 conversion and effective coefficient are already settled.
- **U-06** full torsionful/non-ideal spin transport and conservation beyond the verified ideal-tetrad/FLRW identities.
- **U-07** physical degrees of freedom, strong hyperbolicity, constraint propagation of the full EC system (H-sector matrices are selection/projection only).
- **U-08** inhomogeneous collapse/bounce, black-hole interior, horizons/junction conditions (GAP-13 remains UNRESOLVED).
- **U-10** independent human mathematical peer review (external; not performed by AI).
- **U-09** database baseline difference: RESOLVED_POLICY (preserved/excluded; not a defect).

No complete torsionful EC solution, derived 1/8 spin average, full transport law, physical DOF count, strong hyperbolicity, smooth regular Dirac-branch or inhomogeneous bounce, black-hole interior, baby universe, horizon or junction result is claimed. Spin-fluid bounce models are effective homogeneous fluid truncations violating NEC/SEC/WEC/DEC at the bounce; Dirac branch bounce is a cusp with distributional curvature. Most phases remain PARTIAL/C; 85-entry audit is not a fresh execution of all phases and not peer review. Not peer-reviewed.

## 3. Verification executed (evidence in this directory)

1. **Fresh extraction (`extraction_verification.json`):** archive SHA-256/bytes match manifest; 234 zip members = 234 manifest files = 234 extracted; total payload 4,173,169 bytes; missing/mismatch/extra empty; SHA256SUMS 234 entries match; no caches/database/corrupt originals.
2. **Independent clean-room (`clean_room_validation_report.md`, `clean_room_validation.json`):** fresh venv (Python 3.12.10, sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0, mpmath 1.3.0; `pip freeze` exact); fresh extraction by validator; runtime versions match manifest; **v12.2** entry point exit 0, 12 passed, resolution checks PASS; **v12.1** entry point exit 0, targets 6/6, 11 passed; regenerated outputs match archived; no caches.
3. **Independent re-derivations (no payload-script imports):** v12.1 normalization `s=-2S`/q equality, bounce M1–M4, Phase 62 exponents/normalization, H-sector rank 42, v10 archive; v12.2 Dirac-spinor `s_vec²/n²=1/4`, Dirac-branch continuity=0 and `T_cr=0.7847606893`, `a_cr/A=2.1009223490`, `v/A=2.5558561876`, 18-file evidence manifest hashes and 7/7 dispositions — all PASS.
4. **Preservation (`preservation_verification.json`):** v11 archive `a3a02582…` unchanged; v12.0 candidate archive `2285d997…` and 10 files unchanged; v12.1 candidate archive `9b2bcaa4…`, 14 files, git clean vs commit `efc7f50`; v10 archive `ba99212f…`; emergency archive `e5c3261e…`; database `6e979cc0…`; payload relationships 187 v12.1 files byte-identical + README replaced + 46 new = 234.

## 4. Conditions required before any upload/publication

1. Explicit researcher authorization for a new Zenodo version (this pass is local-only).
2. Independent human review of the new derivations, scope corrections and metadata.
3. Convention decision: confirm retaining baseline `α = κ(ℏc)²/32` (M1) with M2 (`κ/16`), M3 (`κ/8`), M4 (`3κ/16`) and the Dirac branch treated as derived/conditional alternatives according to U-01.
4. Confirmation of proposed metadata (`metadata.json`; version label `12.2.0`; non-claims and open items U-05..U-08/U-10 stated).
5. Upload only as a new version of the concept record; verify uploaded checksums against this manifest; never modify v11 record `25608046` or prior versions. The open research items U-05..U-08 remain limitations of the record, not blockers to archiving a candid working paper, but they must not be presented as resolved.

## 5. Zenodo identification and proposed action (not executed)

- **Concept record/DOI:** `10.5281/zenodo.25312341`.
- **Published history (preserved, untouched):** v9.0.0 record `25445214` (DOI `10.5281/zenodo.25445214`); v10.0.0 record `25448271` (DOI `10.5281/zenodo.25448271`, published 2026-12-20); v11.0.0 record `25608046` (DOI `10.5281/zenodo.25608046`, published 2026-12-25).
- **Candidates:** v12.0.0 never published (BLOCKED); v12.1.0 never published (superseded, local); v12.2.0 proposed local candidate.
- **Proposed v12.2.0:** new version of concept DOI `10.5281/zenodo.25312341`, `isNewVersionOf` v11 DOI `10.5281/zenodo.25608046`; upload assets: archive + `manifest.json` + `metadata.json` (optionally `manifest.csv`, `SHA256SUMS.txt`). After explicit authorization: create new version, apply metadata, upload, verify MD5/SHA-256, publish; preserve all earlier versions.
