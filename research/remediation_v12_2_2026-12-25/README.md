# v12.2 unresolved-resolution workspace (2026-12-25)

Additive follow-up to the v12.1 remediation: resolves the items that remained marked unresolved (Class D, C-scoped or missing) where data, derivation or source evidence can settle them, and records the genuine open research items explicitly. Everything is additive; no historical file, published record, v12.0.0 candidate or v12.1 candidate was modified, uploaded, published or pushed.

## What v12.2 resolves

| Former item | v12.2 status | Key result | Evidence |
| --- | --- | --- | --- |
| U-01 micro-average `1/8` vs `1/4` vs `3/4` (Class D) | **RESOLVED as source convention/assumption** | Explicit Dirac spinor gives fixed-magnitude `s_P²=(ℏn)²/4` (`α=κ/16`) and `S_OK²=(ℏn)²/16`; quantum Casimir `3/4` (`α=3κ/16`); Popławski `1/8` is half the fixed-magnitude value and is explicitly an *assumed* scaling (Hehl et al. 1976 p.409). Baseline `α=κ/32` retained by convention. | `MICRO_AVERAGE_RESOLUTION.md`, `validation/micro_average_results.json` |
| U-02 PBO printed `S²=ℏ²ρ²/8` | **RESOLVED as source inconsistency** | With PBO Eq. (4.6) and `|spin|=ℏ/2`, `S²=ℏ²ρ²/16`; printed `ℏ²ρ²/8` is 2× too large in PBO normalization and 4× the Popławski-converted value. Retained only as conditional M3. | `MICRO_AVERAGE_RESOLUTION.md` §2 |
| U-03 Dirac branch continuity/bounce (C) | **RESOLVED within Popławski 2012 Eqs. 11–26** | Temperature law makes continuity exact; `T_cr`, `a_cr>0`, velocity jump `v` (Eq. 24) verified; bounce is a **cusp** (`ȧ` jumps, curvature distributional), not a smooth regular bounce; NEC/SEC/WEC hold, DEC violated at bounce. | `DIRAC_BRANCH_CLOSURE.md`, `validation/dirac_branch_results.json` |
| U-04 missing phases 29, 49A, 49B, 49H, 49K, 49L, 49M (`UNRESOLVED`) | **RESOLVED provenance/disposition** | No original report exists for any; Phase 29 status recovered (R3); 49B/H/K/L/M attempted-not-completed responses recovered (R3, no files); 49A never a phase (R5). Curated evidence (18 files, hashes verified) included; counts unchanged; no fabrication. | `MISSING_PHASE_DISPOSITION.md`, `evidence/missing_phase_recovery_2026-12-21/`, `validation/missing_phase_disposition_results.json` |

## What remains genuinely open (not data/convention gaps)

| ID | Item | Disposition |
| --- | --- | --- |
| U-05 | First-principles torsion elimination / complete EC action | **NOT_RESOLVED** — open theoretical programme (factor-4 conversion and effective coefficient already resolved) |
| U-06 | Full torsionful/non-ideal spin transport and conservation | **NOT_RESOLVED** — ideal-tetrad/FLRW scope stands; missing terms listed |
| U-07 | Physical DOF count, strong hyperbolicity, constraint propagation | **NOT_RESOLVED** — H-sector algebraic only |
| U-08 | Inhomogeneous collapse/bounce, black-hole interior, horizons/junctions | **NOT_RESOLVED** — no solution |
| U-10 | Independent human peer review | **EXTERNAL_NOT_PERFORMED** — external requirement |
| U-09 | Database baseline difference | **RESOLVED_POLICY** — intentional exclusion |

## Contents

| Path | Purpose |
| --- | --- |
| `V12_2_RESOLUTION_REPORT.md` | Final v12.2 report and remaining-open-items statement |
| `MICRO_AVERAGE_RESOLUTION.md` | Explicit derivation, PBO inconsistency, Hehl 1976 assumption quote |
| `DIRAC_BRANCH_CLOSURE.md` | Temperature-law closure, bounce table, cusp caveat, energy conditions |
| `MISSING_PHASE_DISPOSITION.md` | Dispositions and curated recovery evidence |
| `UNRESOLVED_RESOLUTION_REGISTER.json` / `.md` | U-01..U-11 with dispositions/evidence |
| `PHASE_REGISTER_V12_2.json` / `.md` | 85 rows with v12.2 resolution/disposition fields |
| `DEPENDENCY_PROPAGATION_V12_2.json` / `.md` | DEP-01..DEP-14 carried + DEP-15..DEP-17 new |
| `CORRECTIONS_AND_RECALCULATION_REGISTER_V12_2.md` | C-033..C-036 |
| `SOURCE_EVIDENCE_V12_2.md` | Hehl et al. (1976) hash/quote and Popławski 2012 Dirac equations |
| `requirements_manifest.json` | Exact pinned dependencies |
| `evidence/missing_phase_recovery_2026-12-21/` | Curated, unmodified recovery evidence + manifest |
| `scripts/` | `micro_average_derivation.py`, `dirac_branch_closure.py`, `build_v12_2_registers.py`, `missing_phase_disposition.py`, `run_validation_v12_2.py` |
| `tests/test_v12_2_resolutions.py` | 12 regression tests |
| `validation/` | JSON outputs, `pytest_v12_2.log`, `validation_summary_v12_2.json` |

## Reproduce

From the extracted archive root with the pinned dependencies (`requirements_manifest.json`):

```text
python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py
```

No network, database, original workspace or corrupt Phase 62 originals are required. See the candidate-level `clean_room_validation_report.md` for the independent clean-room run.
