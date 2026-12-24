# v12.1 remediation report (2026-12-25)

**Repository:** BLACKHOLE COSMOLOGY LAB
**Branch:** `research/v12.1-remediation-2026-12-25` (isolated from `6c0c10a`; no push)
**Workspace:** `research/remediation_v12_1_2026-12-25/`
**Candidate:** `research/publication/release_2026-12-25_v12_1_candidate/` (**local candidate only; NOT uploaded, NOT published, no DOI reserved**)

## 0. Status and preservation

- **v12.0.0 candidate status: BLOCKED / superseded.** The adversarial audit found that the v12.0.0 archive was not reproducible from clean extraction (T-62 and its dependent regression tests failed because the corrupt Phase 62 originals are excluded from the public archive while a test required them), that its GAP-7 normalization chain mixed conventions (`S² = s² = σ²/8 = (ℏcn_f)²/8`), that "full Weyssenhoff transport" and the H-sector degree-of-freedom wording were over-scoped, and that requirements manifest, audit harness, phase 15–28 sources and several references were missing. v12.0.0 is retained byte-for-byte as historical evidence; its validation claims are superseded.
- **Published records preserved:** v11.0.0 Zenodo record `25608046`, DOI `10.5281/zenodo.25608046` (concept DOI `10.5281/zenodo.25312341`) and v10.0.0 record `25448271`, DOI `10.5281/zenodo.25448271`; the external emergency preservation archive (SHA-256 `e5c3261e53b7b7917aa18c130c0e684694d40412cda080720fe1adb9b51e3471`, 22,537 files) and local database (SHA-256 `6e979cc066aadebbf672cf8016b10e3ac8a170aa740d55222358c3de982b7385`) are untouched. The v12.0.0 candidate directory files (including archive SHA-256 `2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb`) are verified unchanged after the v12.1 build.
- All v12.1 work is additive on a new branch; defects are corrected in successor documents/harnesses, never by rewriting historical artifacts.

## 1. v12.0.0 audit defects → v12.1 repairs

| v12.0.0 defect (adversarial audit) | v12.1 repair | Evidence |
| --- | --- | --- |
| Extracted-archive T-62 failed (`FileNotFoundError …phase62_symbolic_results.json`); clean tests failed 2, target suite 5/6; archived 6/6 and 7/7 claims stale | T-62 rewritten to use `PHASE62_QUARANTINE_RECORD.json` (recorded hashes/sizes; verifies originals only if present, treats absence from public archive as expected) and the clean successor; new regression suite avoids excluded originals; validation rebuilt from the exact extracted candidate with pinned dependencies | `scripts/independent_target_checks_v12_1.py`; `tests/test_v12_1_regressions.py` (11 tests); `validation/independent_target_checks_v12_1.json` (6/6); `validation/validation_summary_v12_1.json`; candidate `clean_room_validation_report.md` |
| GAP-7 claimed `S² = s² = σ²/8 = (ℏcn_f)²/8`, conflicting with PBO `q=κc²S²` vs project `q=κs²/4`; factor 4 unresolved; 1/8 vs 1/4 assumed explained by orientation averaging | Factor 4 resolved as **Class B normalization conversion** (`s_P = 2S_OK`, `s_P²=4S_OK²`, `q_Pop=q_BHL=q_PBO`); v12.0.0 GAP-7 scalar equation corrected (C-025): `S_proj²=σ_A²/8=(ℏcn_f)²/32`, `σ_A²=(ℏcn_f)²/4`, `α=κ(ℏc)²/32` unchanged. Micro-average 1/8 vs 1/4 vs 3/4 and PBO printed value separated and classified **D unresolved**; random orientation averaging shown not to explain 1/8 | `SPIN_NORMALIZATION_DERIVATION.md`; `validation/normalization_results.json`; C-025/C-026/C-027 |
| "Full Weyssenhoff transport" over-scoped | Corrected to **ideal-tetrad/FLRW-scoped** identities; missing torsion/contortion, non-ideal tetrad, derivative-stress, spin-density/temperature and total-conservation terms listed | `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md` §2; C-029; DEP-11 |
| H-sector rank read as physical modes (12 modes removed) | Corrected: 30×60 and 42×60 are **selection/projection matrices** (identity block up to permutation); rank/nullity algebraic, **not physical degrees of freedom**; 12 restricted rows are the ansatz `H_{(0μ),(ij)}=0` | `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md` §1; C-028; DEP-10; T-HSECTOR |
| Bounce presented without full scope/NEC/SEC/normalization caveats | Corrected: **effective homogeneous fluid truncation**; assumptions listed; `a_b=√(q0/ρ_r0)` derived per convention; NEC/SEC/WEC/DEC violated at bounce; sensitivity table; non-claims explicit | `COSMOLOGY_MODELS_V12_1.md`; C-030; DEP-12 |
| Missing requirements manifest, audit entry point, dependency manifest | Added `requirements_manifest.json` (exact Python 3.12.10, sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0 + transitive versions), `scripts/run_validation_v12_1.py`, `DEPENDENCY_PROPAGATION_V12_1.*`, `PHASE_REGISTER_V12_1.*` | payload files |
| Phases 15–28 sources missing; 85-entry audit limitations unstated; broken references | Historical v10 archive for phases 15–28 included under `research/archive_history/v10_phases_15_28/` (byte-identical zip SHA-256 `ba99212f…`, 39 payload files, record 25448271); `PHASE_AUDIT_LIMITATIONS_85.md` states scope/limits; new docs use archive-relative paths and verify references | C-032; DEP-14; tests `test_v10_archive_history_present_and_intact`, `test_required_documentation_statements` |
| Stale claims/checksums; v12.0.0 archive 159 files | v11 payload (142 files) + v12.0.0 workspace (17 files) retained byte-identically; v12.1 adds workspace files + v10 history; new archive manifest/SHA256SUMS generated and verified in clean room; exact v12.1 counts/hash recorded in the candidate `README.md`, `manifest.json`, `extraction_verification.json`, `clean_room_validation_report.md` | candidate directory |

## 2. Priority 1 — spin normalization and convention comparison

Primary sources inspected (hashes in `SOURCE_EVIDENCE_AND_HASHES.md`): OK 1987 (PDF + OCR), BHL 2007 arXiv:0706.2367v1, PBO 2017 book PDF (pp. 58–61, 74–75; Eq. (4.6)/(4.7) visually cross-checked), Popławski 2012/2016, Cubero–Popławski 2020.

- OK 1987 Eq. (3.23): `S^{αβ} = −(1/2) ρ b b μ^{ij}`; PBO 2017 Eq. (4.6) p. 61: `S_{μν} = (1/2) ρ μ^{ij} b b`; both carry explicit 1/2.
- BHL 2007 Eq. (21) / PBO: `Q^λ_{μν} = κc u^λ S_{μν}` with `Q^λ_{μν}=Γ^λ_{[μν]}`. Popławski 2012 Eq. (1): torsion `∝ −(κ/2) s^j_{ik}` with `s_{ijk}=s_{ij}u_k`, Frenkel trace zero. Same torsion ⇒ `s_P = −2 S_OK` (magnitude 2; sign = index order).
- Therefore `s_P² = 4 S_OK²` and `(κ/4)s_P² = κ S_OK²` identically (symbolic check true).
- **Classification:** factor 4 = **Class B (normalization conversion)**; v12.0.0 GAP-7 `S²=s²` equation = **Class C (transcription/mixed-convention error in remediation text, C-025)**; micro-average factor = **Class D (unresolved)**. No Class A error was found in the source conversion.
- **1/8 vs 1/4:** Popławski 2016 Eq. (8) `s_P²=(1/8)(ℏcn_f)²`; PBO p. 75 Eq. (4.43) `S_OK²=(1/8)ℏ²ρ²` (particle density), which is 4× the Popławski-converted `S_OK²=(ℏcn_f)²/32`; fixed-magnitude spin-1/2 gives `(ℏcn_f)²/4` (2× baseline, `α=κ/16`); unpolarized quantum Casimir `3/4` gives 6× (`α=3κ/16`); Dirac branch `α=9κ/16` (18×, separate thermodynamics). Random orientation averaging preserves `⟨|s|²⟩=ℏ²/4` per particle and cannot turn 1/4 into 1/8. Baseline `α=κ(ℏc)²/32` retained as a convention choice, not a derivation.

## 3. Priority 2 — cosmological models per convention

Full derivations/table in `COSMOLOGY_MODELS_V12_1.md` and `validation/cosmology_models_results.json`. All are **effective homogeneous fluid truncations** (`ρ_eff=ρ−q`, `p_eff=p−q`, `q=αn0²a⁻⁶`), not complete torsionful EC solutions. Flat radiation benchmark: `κ=8π`, `ρ_r0=1`, `n0²` fixed (`=0.04/(κ/32)`), so `q0=0.04, 0.08, 0.16, 0.24`; `a_b=√(q0/ρ_r0)` computed, never assumed.

| Model | `α/(κ(ℏc)²)` | ratio | `q0` | `a_b` | `t_b` (quadrature = ODE) | `ä_b` | `R_b` | `Ric²=K_b` | NEC_b | SEC_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 Popławski/Cubero baseline | 1/32 | 1 | 0.04 | 0.2 | 0.185097309662 | 1047.19755 | −31415.93 | 3.28987e8 | −416.667 | −1250 |
| M2 fixed-magnitude spin-1/2 | 1/16 | 2 | 0.08 | 0.282842712475 | 0.192439718294 | 370.24024 | −7853.98 | 2.05617e7 | −104.167 | −312.5 |
| M3 PBO printed | 1/8 | 4 | 0.16 | 0.4 | 0.201630906793 | 130.89969 | −1963.50 | 1.28510e6 | −26.0417 | −78.125 |
| M4 quantum spin-1/2 Casimir | 3/16 | 6 | 0.24 | 0.489897948557 | 0.206171437778 | 71.25277 | −872.66 | 2.53848e5 | −11.5741 | −34.7222 |

- Symbolic: `H²=κρ_eff/3−k/a²+Λ/3`; `ä/a=−κ(ρ+3p−4q)/6+Λ/3`; effective continuity residual exactly 0; `lim_{a→0} a⁶H²=−ακn0²/3<0`; bounce condition at `H=0, Λ=0`: `4q>ρ+3p` (with `Λ`: `4q>ρ+3p−2Λ/κ`).
- At every bounce: `ρ_eff=0`, `p_eff=−2ρ_b/3`; NEC, SEC, WEC, DEC all violated. Constraint preservation: analytic `Ċ=0`; ODE residuals max `7.6e-9`, `2.1e-9`, `2.6e-10`, `2.6e-11`.
- Curvature: `R=−2κq_b`, `Ric²=K=12(ä/a)²`, `Weyl²=0` (flat FLRW at `H=0`); finite at every bounce.
- Baseline M1 reproduces the known reference `(a_b=0.2, t_b=0.1850973096622, ä=1047.1975512)` for these specific benchmark parameters only. Other conventions give different `a_b` and curvature; normalization sensitivity is strong (`a_b ∝ √r`, curvature/energy-condition magnitudes drop steeply with `r`).
- Dirac branch: `p_eff=p+q_D`, raw radiation continuity residual `6Hq_D ≠ 0`; requires Cubero–Popławski thermodynamics; **no bounce numbers claimed**.

## 4. Priority 3 — archive reproducibility repair

- **Corrupt Phase 62 originals:** hash/size/policy recorded in `PHASE62_QUARANTINE_RECORD.json`; originals remain in the repository working tree and emergency preservation archive; they are excluded from release archives. v12.1 validation never reads them: if present they are hashed and checked, if absent that is expected. Successor re-derivation gives normalization flags true and exponents `(-1,-5,-6,-3)` in both signatures.
- **Independent target suite (fresh implementations):** 6/6 PASS — T-HSECTOR (selection/projection matrices; ranks 30 and 42), T-62 (quarantine/successor-based), T-49S, T-52, T-SPIN (symbolic + 12 randomized numeric trials, max residual < 1e-10), T-54.
- **Regression suite:** `tests/test_v12_1_regressions.py` contains 11 tests covering environment/version pinning, v10 archive integrity, quarantine handling, target checks, normalization results, cosmology models, updated phase/dependency registers, required documentation statements, local-path hygiene and absence of excluded originals/caches. `scripts/run_validation_v12_1.py` runs all scripts and pytest, checks the target results, verifies that pytest reports zero failures, and writes `validation/validation_summary_v12_1.json` and `validation/pytest_v12_1.log`; reported counts equal executed counts (11 passed).
- **Archive rebuild:** payload = 141 published v11 files byte-identical + root `README_RELEASE.md` replaced for v12.1 + v12.0.0 remediation workspace (17 files, byte-identical) + v12.1 workspace (26 files) + historical v10 archive history (3 files) = 188 files. Manifest/SHA256SUMS regenerated; every payload file verified from fresh extraction; candidate-level clean-room validation run in a fresh virtual environment with only the pinned dependencies (details in candidate `clean_room_validation_report.md` and `extraction_verification.json`).
- **Dependencies:** `requirements_manifest.json` lists exact direct and transitive versions, install commands, stdlib modules, and states that no network/database/original workspace/original corrupt files are required.
- **Phases 15–28:** historical v10 archive (`BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip`, 773,910 bytes, SHA-256 `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c`, 39 payload files, Zenodo record 25448271) included under `research/archive_history/v10_phases_15_28/` with manifest, README and hash test.
- **85-entry audit limitations:** `PHASE_AUDIT_LIMITATIONS_85.md` documents composition (85 entries; 7 missing directories 29/49A/49B/49H/49K/49L/49M), execution scope (15 scripts re-run in isolated copies; not fresh execution of 85 phases), non-peer-review status, manual dependency propagation, v12.0.0 reproducibility gap, source-access limits and non-claims. Status counts unchanged: PASS 12, PARTIAL 28, C 32, FAIL 6, UNRESOLVED 7.

## 5. Priority 4 — corrected scientific descriptions

- **H-sector:** algebraic selection/projection matrices; rank/nullity not physical DOF; 12 restricted directions are second-derivative components `H_{(0μ),(ij)}=0` from the flat ideal-transport ansatz, not gauge modes; full dynamics/constraint propagation C.
- **Spin transport:** ideal-tetrad/FLRW-scoped identities: `D_u S^{μν}=2u^{[μ}S^{ν]ρ}a_ρ−θS^{μν}`, `∇_λ(u^λS^{μν})=2u^{[μ}S^{ν]ρ}a_ρ`; FLRW scalings `S_ij~a⁻¹`, `S^ij~a⁻⁵`, `S²~a⁻⁶`, `σ~a⁻³`. Required additional terms for full Weyssenhoff/torsionful transport enumerated (torsion/contortion, non-ideal tetrad, spin magnitude/temperature evolution, derivative-stress `b_{(μα)β}`, total Noether conservation, general accelerated/inhomogeneous flow). "Full Weyssenhoff transport" withdrawn.
- **Bounce:** effective homogeneous fluid truncation; explicit assumptions; derived `a_b=√(q0/ρ_r0)`; NEC/SEC/WEC/DEC violation at bounce; normalization sensitivity; no complete torsionful EC bounce, no inhomogeneous regularity, no black-hole interior universe, no horizon/junction result.
- **Supersession map:** `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md` §5 lists the retained v12.0.0 artifacts and their v12.1 successors.

## 6. Priority 5 — dependency propagation and updated registers

- `PHASE_REGISTER_V12_1.json/.md`: 85 rows retained, counts unchanged; scope updates for phases 42, 43, 48, 49N, 55, 58, 59, 61, 62.
- `DEPENDENCY_PROPAGATION_V12_1.json/.md`: DEP-01..DEP-07 carried forward unchanged; DEP-08 (factor-4 conversion/GAP-7), DEP-09 (micro-average and bounce normalization), DEP-10 (H-sector scope), DEP-11 (transport scope), DEP-12 (bounce scope/energy conditions), DEP-13 (T-62/tests/archive repair), DEP-14 (v10 archive + audit limitations). 14 entries in total.
- `CORRECTIONS_AND_RECALCULATION_REGISTER_V12_1.md`: C-025..C-032 plus confirmed carried-forward corrections.

## 7. Verification summary

| Check | Result | Evidence |
| --- | --- | --- |
| Normalization audit (symbolic) | PASS: conversion B, q equality, micro ratios 1/2/4/6/18, Class D micro discrepancy | `validation/normalization_results.json` |
| Cosmology models | PASS: 4 models, analytic vs ODE `a_b`/`t_b` agree, bounce condition, energy conditions, continuity exact, constraints < 1e-8, Dirac obstruction 6Hq_D | `validation/cosmology_models_results.json` |
| Independent targets | 6/6 PASS in repo, payload staging and clean-room extraction | `validation/independent_target_checks_v12_1.json` |
| Regression tests | 11/11 PASS (pinned environment; clean extraction) | `validation/pytest_v12_1.log`, `validation/validation_summary_v12_1.json` |
| Registers/doc statements | checked by tests | `PHASE_REGISTER_V12_1.*`, `DEPENDENCY_PROPAGATION_V12_1.*` |
| v10 history archive | SHA-256 `ba99212f…` and 39-member list match published v10 archive; 35/39 members match v10 manifest byte-for-byte, 4 documented sanitized members (`<HOME>` substitution, −12 bytes) verified by recorded hashes | `test_v10_archive_history_present_and_intact`; `research/archive_history/v10_phases_15_28/README.md` |
| Archive extraction/checksums | PASS; all payload files verified; no missing/mismatch/extra | candidate `extraction_verification.json`, `clean_room_validation.json` |
| Clean-room validation | fresh venv + pinned deps; extraction-only; independent bounce/normalization re-derivation; PASS | candidate `clean_room_validation_report.md` |
| Preservation | v11 archive, v12.0.0 candidate files/archive, emergency archive, database unchanged | candidate `preservation_verification.json` |

## 8. Remaining unresolved items (C/D) and limits

1. **D:** micro-average `1/8` vs `1/4` vs `3/4` (and PBO printed factor-4 vs Popławski-converted S²) not derived from first principles; all results depending on it are conditional. Baseline α=κ(ℏc)²/32 is a convention choice.
2. **C:** first-principles torsion elimination and complete torsionful Einstein–Cartan action/field equations; no physical DOF count; strong hyperbolicity/principal symbol, constraint propagation and symmetriser remain open.
3. **C:** full transport/conservation including torsion/contortion, non-ideal tetrad terms, derivative-stress `b_{(μα)β}` and total Noether identity; current identities are ideal-tetrad/FLRW-scoped.
4. **C:** Dirac-spinor branch thermodynamics/continuity closure; no bounce numbers claimed.
5. **UNRESOLVED:** inhomogeneous collapse/bounce, black-hole interior, junctions/horizons; missing phase records (29, 49A, 49B, 49H, 49K, 49L, 49M); database baseline difference (excluded).
6. **Limits:** 85-entry audit is document/report-level + targeted re-derivations, not fresh execution of all phases and not peer review; local database excluded; no human mathematical peer review yet.
7. **Operational:** no upload/publish/push performed; Zenodo metadata is proposed only.

## 9. Publication-readiness verdict

- **v12.0.0 candidate:** **BLOCKED / superseded** by the adversarial audit; do not publish it.
- **v12.1.0 candidate:** **PASSES internal reproducibility and clean-room validation; READY FOR HUMAN REVIEW, NOT AUTHORIZED FOR PUBLICATION.** All archive-reproducibility blockers identified in the adversarial audit are resolved: T-62 and tests run from clean extraction with pinned dependencies only (6/6 targets, 11/11 tests), normalization factor-4 and micro-average status are correctly classified, over-scoped H-sector/transport/bounce descriptions are corrected additively, the dependency manifest and v10 archive history are included, 85-entry audit limitations are stated, and every payload file and checksum is verified.
- **Remaining blockers before any upload:** (1) explicit researcher authorization to create a new Zenodo version; (2) independent human review of the new derivations and the v12.1 scope corrections; (3) explicit convention decision on the spin micro-average (baseline α=κ(ℏc)²/32 retained unless the researcher chooses otherwise); (4) confirmation that public metadata/description/non-claims are acceptable. No upload, DOI reservation, publication or git push was performed.

## 10. Zenodo proposal (not executed)

- Concept record/DOI: `10.5281/zenodo.25312341`; latest published version v11.0.0: record `25608046`, DOI `10.5281/zenodo.25608046`; previous v10.0.0: record `25448271`, DOI `10.5281/zenodo.25448271` (all preserved).
- Proposed new version: `12.1.0`, publication date `2026-12-25`, title and description in candidate `metadata.json`, related identifiers `isVersionOf` concept DOI and `isNewVersionOf` v11 DOI; notes include archive name, byte size, SHA-256, payload file count (exact values in candidate metadata/manifest). Upload only after explicit authorization; create as a new version of the concept record, never overwrite v11 or v12.0.0 candidate artifacts.
