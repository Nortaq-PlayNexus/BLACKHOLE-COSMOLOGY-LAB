# BLACKHOLE COSMOLOGY LAB research archive: Phases 30-75, remediation, v12.1 and v12.2 resolutions

This archive is a **proposed successor** (designated `12.2.0`) to the published version `11.0.0` (Zenodo record `25608046`, DOI `10.5281/zenodo.25608046`, concept DOI `10.5281/zenodo.25312341`). It contains the complete v12.1.0 candidate payload (Phases 30-75, 2026-12-21 remediation package, v12.0.0 remediation workspace retained as historical evidence, v12.1 workspace, historical v10 archive for phases 15-28 and the v12.1 root readme replaced by this file) plus the additive v12.2 unresolved-resolution workspace and curated missing-phase recovery evidence.

**Status: local release candidate only - NOT uploaded, NOT published, no DOI reserved, no git push.** Previous candidates (v12.0.0 BLOCKED; v12.1.0 superseded but preserved) remain unchanged outside this payload.

## What is new in v12.2

`research/remediation_v12_2_2026-12-25/`:

- **U-01/U-02 micro-average resolution (`MICRO_AVERAGE_RESOLUTION.md`):** explicit Dirac rest-frame calculation gives fixed-magnitude `s_P²=(ℏn)²/4` (`α=κ/16`) and `S_OK²=(ℏn)²/16`; unpolarized quantum Casimir `3(ℏn)²/4` (`α=3κ/16`); Popławski `1/8` is an explicitly *assumed* continuum scaling (Hehl et al. 1976 p. 409) and half the fixed-magnitude value; PBO printed `S²=ℏ²ρ²/8` is twice PBO's own spin-1/2 value and four times the Popławski-converted value. Baseline `α=κ(ℏc)²/32` retained by convention; no unresolved derivation remains, only an explicit convention choice.
- **U-03 Dirac branch closure (`DIRAC_BRANCH_CLOSURE.md`):** Popławski 2012 Eqs. (11)–(26) temperature law makes continuity exact (`a(T)=(a_rT_r/T)exp(3α_Dh_n²T²/(4h_*))`); `T_cr=sqrt(2h_*/(3α_Dh_n²))`, `a_cr>0`, velocity jump `v=sqrt(32e/243)(h_*/h_n)a_rT_r` verified symbolically/numerically. The bounce is a **cusp** (`a(t)≈a_cr+v|t|`; `ȧ` jumps; curvature distributional) — not a smooth regular bounce. NEC/SEC/WEC hold, DEC violated at bounce.
- **U-04 missing phases disposition (`MISSING_PHASE_DISPOSITION.md`, `evidence/missing_phase_recovery_2026-12-21/`):** curated unmodified recovery evidence (18 files, SHA-256 verified): Phase 29 status recovered (R3, no report); 49B/H/K/L/M attempted-not-completed responses (R3, no files); 49A never a phase (R5). No original report exists; audit status counts unchanged; no fabrication.
- **Registers:** `UNRESOLVED_RESOLUTION_REGISTER.json/.md` (U-01..U-11: RESOLVED 5, NOT_RESOLVED 4, RESOLVED_POLICY 1, EXTERNAL_NOT_PERFORMED 1); `PHASE_REGISTER_V12_2.json/.md` (85 rows, status counts unchanged, v12.2 resolutions); `DEPENDENCY_PROPAGATION_V12_2.json/.md` (DEP-01..DEP-14 carried + DEP-15..DEP-17); `CORRECTIONS_AND_RECALCULATION_REGISTER_V12_2.md` (C-033..C-036); `SOURCE_EVIDENCE_V12_2.md`.
- **Scripts/tests/validation:** `scripts/{micro_average_derivation,dirac_branch_closure,build_v12_2_registers,missing_phase_disposition,run_validation_v12_2}.py`; `tests/test_v12_2_resolutions.py` (12 tests); `validation/` outputs, pytest log, validation summary; `requirements_manifest.json` exact pinned dependencies.

## Retained historical material (unchanged in payload)

- Complete v12.1.0 payload (v11.0.0 payload, v12.0.0 remediation workspace as historical evidence including its superseded tests/GAP wording, v12.1 remediation workspace, historical v10 archive for phases 15-28) byte-identical except root `README_RELEASE.md`.
- Defective Phase 62 originals remain excluded from the public archive (preserved in repository and emergency preservation archive); v12.1/v12.2 validation does not read them.

## What remains genuinely open (NOT_RESOLVED in U-05..U-08; U-10 external)

First-principles torsion elimination/complete EC action; full torsionful/non-ideal spin transport and conservation; physical DOF count/strong hyperbolicity/constraint propagation; inhomogeneous collapse/bounce, black-hole interior, horizons/junction conditions; independent human peer review. The database is excluded by policy. No complete torsionful EC bounce, smooth Dirac-branch bounce, strong hyperbolicity, or black-hole interior claim is made. Most phases remain PARTIAL or C; not peer-reviewed; no novelty or priority claim. No upload, publication, DOI reservation or push was performed.

## Reproduce from this archive

With the pinned dependencies from `research/remediation_v12_2_2026-12-25/requirements_manifest.json`, from the extracted archive root:

```text
python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py
```

The v12.1 validation command remains available (`research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py`). No network, database, original workspace or corrupt originals are required.
