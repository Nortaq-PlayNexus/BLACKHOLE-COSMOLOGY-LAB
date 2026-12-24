# v12.1 remediation workspace (2026-12-25)

Additive remediation of the v12.0.0 candidate in response to the adversarial archive/math audit. **Nothing was uploaded, published, pushed, or deleted.** The published v11.0.0 record (`25608046`, DOI `10.5281/zenodo.25608046`) and the entire v12.0.0 candidate directory (`research/publication/release_2026-12-25_v12_candidate/`, archive SHA-256 `2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb`) remain byte-for-byte unchanged. The v12.0.0 remediation workspace `research/remediation_integrity_2026-12-25/` is retained in the release payload as superseded historical evidence.

## Deliverables in this workspace

| Path | Purpose |
| --- | --- |
| `V12_1_REMEDIATION_REPORT.md` | Final v12.1 remediation report: v12.0.0 defects, fixes, verification, readiness verdict |
| `SPIN_NORMALIZATION_DERIVATION.md` | Source equations, conversion table, factor-4 classification (A/B/C/D), 1/8 vs 1/4 investigation |
| `COSMOLOGY_MODELS_V12_1.md` | Per-convention homogeneous effective models, bounce table, energy conditions, curvature invariants, sensitivity |
| `SCIENTIFIC_DOCUMENTATION_CORRECTIONS.md` | Corrected H-sector, spin-transport and bounce descriptions with supersession map |
| `PHASE_REGISTER_V12_1.json` / `.md` | 85-entry baseline phase register + v12.1 scope updates (counts unchanged) |
| `PHASE_AUDIT_LIMITATIONS_85.md` | Explicit scope and limitations of the 85-entry audit |
| `DEPENDENCY_PROPAGATION_V12_1.json` / `.md` | DEP-01..DEP-07 carried + DEP-08..DEP-14 new/superseding entries |
| `CORRECTIONS_AND_RECALCULATION_REGISTER_V12_1.md` | Corrections C-025..C-032 |
| `SOURCE_EVIDENCE_AND_HASHES.md` | Primary-source file hashes and equation transcription notes |
| `requirements_manifest.json` | Exact Python/package versions and reproduction commands |
| `PHASE62_QUARANTINE_RECORD.json` | Hashes/sizes/policy for the corrupt Phase 62 originals (preserved in repository + emergency archive; excluded from public archive) |
| `scripts/normalization_audit.py` | Symbolic torsion conversion, invariants, micro-average conventions |
| `scripts/cosmology_models_v12_1.py` | Symbolic equations + four numerical homogeneous bounce models + Dirac continuity obstruction |
| `scripts/independent_target_checks_v12_1.py` | Fresh T-HSECTOR, T-62 (quarantine/successor-based), T-49S, T-52, T-SPIN, T-54 checks |
| `scripts/build_v12_1_registers.py` | Deterministic builder for updated phase/dependency registers |
| `scripts/run_validation_v12_1.py` | Single validation entry point (runs all scripts + pytest, writes summary) |
| `tests/test_v12_1_regressions.py` | Regression tests; no dependency on corrupt originals; runs in extracted archive |
| `validation/normalization_results.json` | Normalization audit output |
| `validation/cosmology_models_results.json` | Cosmology model outputs |
| `validation/independent_target_checks_v12_1.json` | Target checks output (6/6) |
| `validation/registers_summary.json` | Register summary |
| `validation/validation_summary_v12_1.json` | Machine-readable validation summary |
| `validation/pytest_v12_1.log` | Captured pytest output from the exact validation run |

## Dependencies and reproduction

Pinned versions (exact): Python 3.12.10, sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0 (transitive: mpmath 1.3.0, colorama 0.4.6, iniconfig 2.3.1, packaging 26.4, pluggy 1.7.0, Pygments 2.21.1). See `requirements_manifest.json`.

From the **extracted archive root** (or repository root), with only the declared packages installed:

```text
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py
```

or individually:

```text
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/normalization_audit.py
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/cosmology_models_v12_1.py
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/independent_target_checks_v12_1.py
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/build_v12_1_registers.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/remediation_v12_1_2026-12-25/tests/test_v12_1_regressions.py
```

No network access, database, original workspace, or corrupt Phase 62 originals are required. The v12.0.0 remediation tests (`research/remediation_integrity_2026-12-25/tests/test_remediation_regressions.py`) are **superseded historical artifacts** and are not part of v12.1 validation.

## Scope summary

- Factor 4 between Popławski `q=κs_P²/4` and OK/BHL/PBO `q=κS²` is a **Class B normalization conversion** (`s_P = 2S_OK`); v12.0.0 GAP-7's `S²=s²=σ²/8=(ℏcn)²/8` was a mixed-convention transcription error (C-025), corrected to `S_proj²=σ_A²/8=(ℏcn)²/32` with `α=κ(ℏc)²/32` unchanged.
- Micro-average 1/8 vs 1/4 vs 3/4 and PBO's printed `S²=ℏ²ρ²/8` remain **Class D unresolved**; random orientation averaging does not explain 1/8. Four convention models are computed; baseline `a_b=0.2` only for α=κ/32, q0=0.04, ρ_r0=1, k=0, Λ=0.
- H-sector matrices are **selection/projection matrices**; rank/nullity are algebraic, **not physical degrees of freedom**; the 12 restricted rows are the ansatz `H_{(0μ),(ij)}=0`.
- Transport identities are scoped to **ideal-tetrad/FLRW kinematics**, not "full Weyssenhoff transport"; missing terms are listed.
- Bounce results are **effective homogeneous fluid truncation** only; assumptions, NEC/SEC/WEC/DEC violation, normalization sensitivity and non-claims stated.
- Archive reproducibility is repaired: quarantine record + successor-based T-62 + new tests + clean-room validation from the exact extracted release archive.
- Historical v10 archive for phases 15–28 is included under `research/archive_history/v10_phases_15_28/` (SHA-256 `ba99212f…`); 85-entry audit limitations are stated.
