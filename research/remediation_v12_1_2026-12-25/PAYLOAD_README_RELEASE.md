# BLACKHOLE COSMOLOGY LAB research archive: Phases 30-75, remediation, 2026-12-25 integrity audit and v12.1 remediation

This archive is a **proposed successor** (designated `12.1.0`) to the published version `11.0.0` (Zenodo record `25608046`, DOI `10.5281/zenodo.25608046`, concept DOI `10.5281/zenodo.25312341`). It contains the complete v11.0.0 payload (142 files: Phases 30-75 + the 2026-12-21 remediation package; the root `README_RELEASE.md` is replaced by this file), the complete v12.0.0 remediation workspace (17 files) exactly as in the superseded v12.0.0 candidate, and the additive v12.1 remediation workspace, plus the historical v10 archive for phases 15-28.

**Status: local release candidate only - NOT uploaded, NOT published, no DOI reserved, no git push.** The v12.0.0 candidate is BLOCKED/superseded by the adversarial audit; its files are preserved unchanged outside this payload.

## What is new in v12.1 relative to the v12.0.0 payload

- `research/remediation_v12_1_2026-12-25/`:
  - `SPIN_NORMALIZATION_DERIVATION.md`: primary-source inspection (OK 1987, BHL 2007, PBO 2017, Popławski 2012/2016, Cubero-Popławski 2020), conversion table, factor-4 classification (**Class B normalization conversion**: `s_P = 2 S_OK`, `s_P² = 4 S_OK²`, `q_Pop = q_BHL = q_PBO`), v12.0.0 GAP-7 mixed-convention error corrected (C-025: `S_proj² = σ_A²/8 = (ℏ c n_f)²/32`, `α = κ(ℏ c)²/32` unchanged), and separate micro-average investigation (`1/8` vs `1/4` vs `3/4`, PBO printed `S² = ℏ²ρ²/8`, **Class D unresolved**; random orientation averaging does not explain `1/8`).
  - `COSMOLOGY_MODELS_V12_1.md`: four convention-specific homogeneous effective models M1-M4 (`α = κ/32, κ/16, κ/8, 3κ/16`), derived `a_b = sqrt(q0/ρ_r0)` (0.2, 0.282843, 0.4, 0.489898 at fixed `n0²`), `t_b`, `ä`, curvature invariants, NEC/SEC/WEC/DEC violation at every bounce, constraint preservation, normalization sensitivity; Dirac branch continuity obstruction `6Hq_D` with no bounce numbers. Explicitly an effective homogeneous fluid truncation, not a complete torsionful Einstein-Cartan solution.
  - `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md`: corrected H-sector description (selection/projection matrices; rank/nullity not physical degrees of freedom; 12 restricted rows are the ansatz `H_{(0μ),(ij)}=0`), spin-transport description (scoped to ideal-tetrad/FLRW kinematics; "full Weyssenhoff transport" withdrawn; missing terms listed), bounce description (assumptions, energy conditions, normalization caveats, non-claims), with a supersession map for retained v12.0.0 artifacts.
  - `PHASE_REGISTER_V12_1.json/.md`: 85-entry baseline audit retained; counts unchanged (PASS 12, PARTIAL 28, C 32, FAIL 6, UNRESOLVED 7); scope updates for rows 42, 43, 48, 49N, 55, 58, 59, 61, 62.
  - `PHASE_AUDIT_LIMITATIONS_85.md`: explicit scope and limitations of the 85-entry audit.
  - `DEPENDENCY_PROPAGATION_V12_1.json/.md`: DEP-01..DEP-07 carried forward; DEP-08..DEP-14 new (normalization, micro-average/bounce, H-sector, transport, bounce scope, archive reproducibility, v10 history/audit limitations).
  - `CORRECTIONS_AND_RECALCULATION_REGISTER_V12_1.md`: C-025..C-032.
  - `PHASE62_QUARANTINE_RECORD.json`: hashes/sizes/policy for the corrupt Phase 62 originals (preserved in repository + emergency preservation archive; excluded from public archive; no v12.1 validation depends on reading them).
  - `requirements_manifest.json`: exact dependencies (Python 3.12.10, sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0 + transitive packages), install and reproduction commands.
  - `SOURCE_EVIDENCE_AND_HASHES.md`: primary-source hashes and transcription notes (no third-party full texts redistributed).
  - `scripts/`: `normalization_audit.py`, `cosmology_models_v12_1.py`, `independent_target_checks_v12_1.py` (6 fresh checks: T-HSECTOR, T-62 quarantine/successor-based, T-49S, T-52, T-SPIN, T-54), `build_v12_1_registers.py`, `run_validation_v12_1.py` (single validation entry point).
  - `tests/test_v12_1_regressions.py`: 11 regression tests; no dependency on corrupt originals; runnable from the extracted archive.
  - `validation/`: `normalization_results.json`, `cosmology_models_results.json`, `independent_target_checks_v12_1.json` (6/6 PASS), `registers_summary.json`, `validation_summary_v12_1.json`, `pytest_v12_1.log`.
  - `README.md` and `V12_1_REMEDIATION_REPORT.md`.
- `research/archive_history/v10_phases_15_28/`: historical v10 release-candidate archive `BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip` (773,910 bytes, SHA-256 `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c`, 39 payload files covering phases 15-28; Zenodo record `25448271`, DOI `10.5281/zenodo.25448271`), its manifest and a provenance README. This supplies the primary phase 15-28 sources missing from the v11/v12 payloads.

## Retained historical material

- Complete v11.0.0 payload (142 files) byte-identical.
- Complete v12.0.0 remediation workspace `research/remediation_integrity_2026-12-25/` (17 files) byte-identical to the v12.0.0 candidate, including its superseded tests and validation claims. Its T-62/test harness fails from clean extraction because it read the excluded corrupt originals; it is preserved as historical evidence and superseded by the v12.1 harness. Its GAP-7 normalization chain, "full transport" wording, H-sector DOF reading and bounce scope are superseded by v12.1 successors.
- Defective Phase 62 originals (`phase62_symbolic_results.json` 301 NUL bytes; `phase62_symbolic_verification.py` hard-coded) remain in the repository working tree and emergency preservation archive, and are **excluded** from this public archive.

## Reproduction from this archive

Install the pinned dependencies from `requirements_manifest.json` in a fresh environment, extract the archive to a fresh directory, and from that extracted root run:

```text
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py
```

The script runs the four analysis/build scripts and pytest, writes `validation/validation_summary_v12_1.json` and `validation/pytest_v12_1.log`, and exits 0 only if all targets pass (6/6) and all tests pass (11/11). No network, database, original workspace, or corrupt Phase 62 originals are required. See `research/remediation_v12_1_2026-12-25/README.md` for individual commands.

## Scientific status and non-claims

- Spin micro-average `1/8` vs `1/4` vs `3/4` and PBO's printed `S² = ℏ²ρ²/8` remain unresolved (Class D); all results depending on it are conditional. Baseline `α = κ(ℏc)²/32` is a project convention, not a first-principles derivation.
- H-sector ranks/nullities are algebraic selection/projection counts, **not physical degrees of freedom**; 12 restricted rows are an ansatz.
- Transport identities are scoped to ideal-tetrad/FLRW kinematics; a full torsionful Weyssenhoff transport/conservation law is not derived (missing terms listed).
- Bounce models are effective homogeneous fluid truncations (flat radiation benchmark for the numerical table); NEC/SEC/WEC/DEC are violated at the bounce; baseline `a_b = 0.2` holds only for the specified baseline parameters; no complete torsionful Einstein-Cartan bounce, inhomogeneous regularity proof, strong hyperbolicity, black-hole interior universe, baby universe, horizon or junction-condition result is claimed.
- 85-entry phase audit is a document/report-level audit plus targeted re-derivations, not a fresh execution of all phases and not peer review; 7 entries lack primary records (UNRESOLVED); most phases remain PARTIAL or C. Not peer-reviewed. No novelty or priority claim. No upload, publication, DOI reservation or push was performed.

## Database and preservation

`data/database/lab.sqlite3` is excluded (local-path-bearing application metadata; preserved as found in the emergency preservation archive, SHA-256 `e5c3261e53b7b7917aa18c130c0e684694d40412cda080720fe1adb9b51e3471`). No substitute database is used.
