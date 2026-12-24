# Publication readiness report - v12.1.0 candidate

**Verdict: PASSES internal reproducibility and clean-room validation; READY FOR HUMAN REVIEW, NOT AUTHORIZED FOR PUBLICATION.** Any upload or publication requires new explicit authorization from the researcher. No upload, DOI reservation, Zenodo change, publication or git push occurred in this pass.

| Item | Result |
| --- | --- |
| v12.0.0 candidate | **BLOCKED / superseded** by adversarial audit; preserved byte-for-byte as historical evidence |
| v12.1.0 candidate archive | `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-1.zip`, 2,333,776 bytes, SHA-256 `9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc`, 188 files |
| Fresh extraction | **PASS** - 188/188 files; 0 missing/mismatch/extra; SHA256SUMS 188 entries match manifest; excluded originals/caches absent |
| Clean-room validation | **PASS** - fresh venv, declared dependencies only (Python 3.12.10, sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0, mpmath 1.3.0, etc.); targets 6/6; regression tests 11/11; independent re-derivations PASS; regenerated outputs match archived |
| Preservation | **PASS** - v11 archive, v12.0.0 candidate (10 files), v10 archive, emergency preservation archive and database unchanged |

## 1. Adversarial-audit blockers resolved

| Audit blocker | v12.1 status | Evidence |
| --- | --- | --- |
| Extracted-archive T-62 failed because corrupt Phase 62 originals are excluded; clean tests failed 2; stale 6/6 and 7/7 claims | **Resolved.** Quarantine record + successor-based T-62 + 11-test suite with no dependency on originals; validation rebuilt from exact extracted candidate and clean room; reported counts match execution (targets 6/6, tests 11/11) | `clean_room_validation.json`; `clean_room_validation_report.md`; `research/remediation_v12_1_2026-12-25/validation/*` |
| GAP-7 normalization chain inconsistent: factor 4 between PBO `q=κc²S²` and project `q=κs²/4`; 1/8 vs 1/4 unresolved and orientation-averaging explanation unjustified | **Resolved/classified.** Factor 4 = Class B conversion `s_P = 2S_OK`; GAP-7 mixed label corrected to `S_proj²=(ℏcn)²/32`, `α=κ(ℏc)²/32` unchanged (C-025); micro-average 1/8 vs 1/4 vs 3/4 = Class D unresolved, not explained by random orientation averaging; four convention models computed | `SPIN_NORMALIZATION_DERIVATION.md`; `COSMOLOGY_MODELS_V12_1.md`; `normalization_results.json`; `cosmology_models_results.json` |
| "Full Weyssenhoff transport" over-scoped | **Resolved.** Scoped to ideal-tetrad/FLRW kinematics; missing terms listed; wording withdrawn additively (C-029) | `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md` §2 |
| H-sector rank interpreted as physical modes | **Resolved.** Selection/projection matrices; rank/nullity algebraic, not physical DOF; 12 restricted rows are the ansatz `H_{(0μ),(ij)}=0` (C-028) | `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md` §1; T-HSECTOR |
| Missing requirements manifest, audit harness, dependency manifest; broken references | **Resolved.** `requirements_manifest.json` exact versions; `run_validation_v12_1.py` entry point; updated phase/dependency registers; new docs use archive-relative paths; clean-room reproduction from fresh extraction | payload files; `clean_room_validation.json` |
| Phases 15-28 sources missing; 85-entry audit limitations unstated | **Resolved.** Historical v10 archive included (`ba99212f…`, 39 files, record 25448271) with manifest/README; `PHASE_AUDIT_LIMITATIONS_85.md`; counts unchanged PASS 12/PARTIAL 28/C 32/FAIL 6/UNRESOLVED 7 | `research/archive_history/v10_phases_15_28/`; `PHASE_AUDIT_LIMITATIONS_85.md` |
| Stale checksums/verification; 159-file payload base | **Resolved.** v12.0.0 payload retained byte-identically except root README_RELEASE.md (158 identical + 1 replaced + 29 added = 188); new manifest/SHA256SUMS; 188/188 verified from fresh extraction | `manifest.json`; `SHA256SUMS.txt`; `extraction_verification.json`; `preservation_verification.json` |

## 2. Verification executed (evidence in this directory)

1. **Independent fresh extraction (`extraction_verification.json`):** archive SHA-256 and bytes match manifest; `testzip` clean; 188 zip members = 188 manifest files = 188 extracted files; total payload 3,852,204 bytes; missing/mismatch/extra empty; SHA256SUMS 188 entries match manifest; no `__pycache__`, `.pyc`, database or corrupt Phase 62 originals.
2. **Independent clean-room validation (`clean_room_validation_report.md`, `clean_room_validation.json`):** fresh venv with declared packages only; archive re-extracted by the validator itself; runtime versions and `pip freeze` match manifest; advertised validation run from extracted root exits 0 (targets 6/6 PASS; pytest 11 passed, 0 failed); no caches created; regenerated validation JSONs match archived outputs (ignoring `generated_utc`); registers identical; T-62 records corrupt originals absent and successor check passes.
3. **Independent re-derivations (no payload-script imports):**
   - normalization: `s = −2S` (c=1), `(κ/4)s² = κS²`, ratios 1/2/4/6/18, Class B and D confirmed;
   - bounce models: M1-M4 independent analytic/quadrature/ODE results match archived (e.g. M1 `a_b=0.2`, `t_b=0.185097309662`, `ä_b=1047.197551`, `R_b=−31415.93`, `NEC_b=−416.667`; M4 `a_b=0.489897948557`, `t_b=0.206171437778`); NEC/SEC < 0 for all; distinct `a_b`; constraint residuals < 1e-7;
   - Phase 62: exponents `(-1,-5,-6,-3)` in both signatures; `a⁶S²=σ_A²/8`; clean successor;
   - H-sector: 42×60 selection matrix rank 42/nullity 18, 42 unit rows/distinct fixed columns;
   - v10 history archive SHA-256/bytes/39 members; corrupt originals absent.
4. **Preservation (`preservation_verification.json`):** v11 archive SHA-256 `a3a02582…` unchanged; v12.0.0 candidate archive `2285d997…` and all 10 candidate files unchanged; v10 archive `ba99212f…` unchanged; emergency preservation archive `e5c3261e…` unchanged; database `6e979cc0…` unchanged. Payload relationships: 141 v11 files byte-identical + root README replaced; 17 v12.0.0 workspace files byte-identical; 158 of 159 v12.0.0 payload files byte-identical; 29 new files (26 v12.1 workspace + 3 v10 history).

## 3. Remaining scientific limitations (not archive blockers)

- **Class D:** micro-average `1/8` vs `1/4` vs `3/4` and PBO's printed `S²=ℏ²ρ²/8` are not derived from first principles; results using the micro-average are conditional. Baseline `α=κ(ℏc)²/32` is a project convention choice.
- **Class C:** complete torsionful Einstein–Cartan action/field equations and torsion elimination; physical degree-of-freedom count; strong hyperbolicity/constraint propagation; full Weyssenhoff transport/conservation including derivative-stress `b_{(μα)β}`; Dirac-branch thermodynamics/continuity closure.
- **UNRESOLVED:** inhomogeneous collapse/bounce, black-hole interior, horizon/junction conditions; missing historical phases 29, 49A, 49B, 49H, 49K, 49L, 49M; database baseline difference (excluded).
- **Audit/peer review:** 85-entry audit is document/report-level plus targeted re-derivations (not fresh execution of all phases) and no independent human mathematical peer review has been performed. Not peer-reviewed. No novelty or priority claim.

## 4. Conditions required before any upload/publication

1. **Explicit researcher authorization** for a new Zenodo version (this pass is local-only).
2. **Independent human review** of the new derivations, scope corrections and candidate metadata/description.
3. **Convention decision:** confirm retaining baseline `α = κ(ℏ c)²/32` and the conditional treatment of micro-average alternatives (M2-M4, Dirac branch), or direct otherwise.
4. **Final metadata/description confirmation** (proposed `metadata.json`; version label `12.1.0`; title/notes/related identifiers).
5. **Upload only as a new version** of the concept record; verify uploaded file checksums against this manifest; never modify v11 record `25608046` or prior versions.

## 5. Zenodo identification, history and proposed action (not executed)

- **Concept record/DOI:** `10.5281/zenodo.25312341` (the shared concept DOI for the version chain).
- **Published version history (preserved, untouched):**
  - v9.0.0 - record `25445214`, DOI `10.5281/zenodo.25445214` (per v10 publication receipt);
  - v10.0.0 - record `25448271`, DOI `10.5281/zenodo.25448271` (published 2026-12-20; phases 15-28 archive SHA-256 `ba99212f…` matches local copy);
  - v11.0.0 - record `25608046`, DOI `10.5281/zenodo.25608046` (published 2026-12-25; local archive SHA-256 `a3a02582…`; MD5 match verified by audit).
- **v12.0.0:** never published; local candidate only, now BLOCKED/superseded and preserved unchanged.
- **Proposed v12.1.0:** new version of concept DOI `10.5281/zenodo.25312341`, `isNewVersionOf` `10.5281/zenodo.25608046`; title, description, keywords and notes in `metadata.json`; upload assets: candidate archive + `manifest.json` + `metadata.json` (and optionally `manifest.csv`, `SHA256SUMS.txt` per final metadata decision). Proposed publication date 2026-12-25.
- **Action after authorization (not performed here):** create a new version in Zenodo (web or API `deposit` on the concept's latest record / new version endpoint), replace metadata with `metadata.json`, upload the candidate files, verify uploaded MD5/SHA-256 against local `manifest.json`/`RELEASE_ASSETS_SHA256SUMS.txt`, then publish. Preserve all earlier versions.
