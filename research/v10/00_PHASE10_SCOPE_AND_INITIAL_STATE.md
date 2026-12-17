# Phase 10 — scope and initial state

## 1. Repository identity

```text
working directory: C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB
repository:        BLACKHOLE-COSMOLOGY-LAB
starting branch:   research/v9-causal-bounce-investigation
starting HEAD:     b4ee633
new branch:        research/full-retrospective-audit-v10
```

The Phase 9 commit exists and is the starting tip. Its parent is `874d8a8`, whose parent is the Phase 8 final commit `5c7a13a`.

## 2. Starting working tree

```text
## research/v9-causal-bounce-investigation
?? research/zenodo/
```

The only untracked material is the pre-existing `research/zenodo/` directory. No tracked file is modified.

## 3. Historical branches found

```text
development/v1-implementation
research/v2-independent-validation
research/v3-source-reconciliation
research/v4-homogeneous-tolman-prototype
research/v5-inhomogeneous-ec-collapse
research/v6-dynamical-ec-collapse
research/v7-spin-fluid-closure
research/v8-dynamical-collapse
research/v9-causal-bounce-investigation
```

They form the historical sequence recorded in `01_COMPLETE_PHASE_CHRONOLOGY.md`.

## 4. Inventory at the start

| Item | Location |
|---|---|
| Production code | `core/`, `app/`, `database/`, `visualisation/` |
| Root tests | `tests/` |
| Phase 2 audit | `research/v2/` |
| Phases 3–9 reports, scripts, tests, artifacts | `research/v3/`–`research/v9/` |
| Zenodo material | `research/zenodo/` |
| Phase 8 manifest | `research/v8/artifacts/sha256_manifest.json` |
| Phase 9 manifest | `research/v9/artifacts/sha256_manifest.json` |
| Zenodo preservation receipt | `C:/Users/PlayNexus/AppData/Local/Temp/opencode/phase7_zenodo_pre_hashes.json` |

## 5. Scope

Phase 10 is an adversarial retrospective audit of Phases 1–9. It asks whether the significant mathematical, physical, numerical and scientific conclusions are correct.

It is:

* an independent reconstruction of the key equations and inequalities;
* a check of historical numerical claims against saved data;
* an audit of the scope and interpretation of each phase;
* a source and preservation audit;
* a record of corrections and qualifications.

It is not:

* a new collapse solver;
* a continuation of the bounce model;
* a defence of the baby-universe hypothesis;
* a refutation of every possible Einstein–Cartan or quantum-gravity model.

## 6. Preservation rules followed

* No historical report was rewritten.
* No production code was modified.
* No historical artifact was deleted, renamed, or overwritten.
* Zenodo files were not changed.
* Branches were not reset or amended.
* Nothing was pushed or published.
* All Phase 10 files are under `research/v10/`.
* Corrections are documented here, not silently applied to earlier phases.

## 7. Preservation references

Before the investigation:

* the Phase 8 manifest verified 31 files with no hash failure;
* the Phase 9 manifest verified 35 files with no hash failure;
* the Zenodo receipt verified 14 files with no hash failure.

After the investigation, `validation/run_phase10_validation.py` re-verifies all three and records a `preservation_receipt.json`. The Phase 8/9 manifest blobs are compared to their committed `b4ee633` identities using Git's line-ending-aware blob IDs.

## 8. Independent audit principle

Where practical, Phase 10 re-derives the result instead of running a historical validation script as the sole evidence. Historical scripts are inspected for intent, but the Phase 10 symbolic audit (`verification/independent_phase10_audit.py`) and the Phase 10 calculation engine (`engine/retrospective_calculations.py`) are written separately and import no historical research implementation.

The Phase 5 trapped-slice count is an exception in method but not in independence: it is recomputed from the saved CSV columns using the defining formulas `chi=U^2-V^2` and `theta_{out,in}=2(V±U)/R`, not by calling the Phase 5 code.

## 9. Decision standard

The final decision uses the requested framework:

* A CONFIRMED;
* B CONFIRMED WITH QUALIFICATIONS;
* C CORRECTION REQUIRED;
* D NEW RESEARCH LEAD.

A negative result is acceptable. A correction is acceptable. A fabricated positive result is not.
