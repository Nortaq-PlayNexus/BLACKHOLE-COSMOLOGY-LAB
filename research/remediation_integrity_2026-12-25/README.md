# BLACKHOLE COSMOLOGY LAB - full integrity remediation workspace (2026-12-25)

## Status context

- **Last published Zenodo version:** `11.0.0` - DOI `10.5281/zenodo.25608046` (record `25608046`), published on 2026-12-25 on concept DOI `10.5281/zenodo.25312341`; previous version `10.0.0` = `10.5281/zenodo.25448271` preserved. The v11.0.0 archive contains Phases 30-75 + the 2026-12-21 remediation package.
- **This workspace** is the 2026-12-25 full integrity remediation pass requested "in preparation for release v11.0.0". Because v11.0.0 is already published and immutable, this pass prepares a **successor candidate designated v12.0.0**; it is **NOT uploaded or published** and requires explicit publication authorization.
- **Emergency preservation archive:** exists unchanged outside the repository (SHA-256 `e5c3261e53b7b7917aa18c130c0e684694d40412cda080720fe1adb9b51e3471`, 22,537 files); no original research artifact was modified or deleted in this pass. All work is additive.

## Contents

| Path | Purpose |
| --- | --- |
| `baseline/INVENTORY_2026-12-25.json` | Pre-change repository inventory, key artifact hashes, published-record snapshot (local workspace record; not in public archive) |
| `scripts/independent_target_checks.py` | Independent SymPy/numeric verification of H-sector, Phase 62, 49S, 52, spin transport, 54 |
| `scripts/theoretical_gap_checks.py` | Gap analyses GAP-01..GAP-13 (closure, transport, hyperbolicity, Belinfante, normalization, conservation, torsion/EC, bounce, black-hole interior) |
| `tests/test_remediation_regressions.py` | Automated regression tests (read-only; no database access) |
| `validation/phase_audit_execution_results.json` | Raw per-phase execution/JSON/CSV audit (85 register entries, isolated copies) |
| `validation/phase_audit_final.json` | Final phase-by-phase status register with evidence |
| `validation/independent_target_checks.json` | Target re-derivations and negative controls |
| `validation/theoretical_gap_checks.json` | Gap analyses results |
| `validation/dependency_propagation.json` | Dependency propagation register |
| `validation/validation_summary.json` | Machine-readable summary |
| `PHASE_AUDIT_15_75.md` / `.csv` | Human-readable phase audit 15-75 |
| `DEPENDENCY_PROPAGATION.md` | Downstream recalculation/outdated-doc mapping |
| `THEORETICAL_GAPS_ASSESSMENT.md` | Answers/derivations for the 13 theoretical gaps |
| `CORRECTIONS_AND_RECALCULATION_REGISTER.md` | Addendum to C-001..C-018: confirmed corrections and new derived findings |
| `ASSUMPTIONS_AND_CONVENTIONS.md` | Conventions used in all scripts |
| `FINAL_REMEDIATION_REPORT_2026-12-25.md` | Final report answering the 10 required questions |
| `../publication/release_2026-12-25_v12_candidate/` | Proposed v12.0.0 release candidate (archive, manifest, notes, readiness) - NOT published |

## Reproduce

```text
python research/remediation_integrity_2026-12-25/scripts/independent_target_checks.py
python research/remediation_integrity_2026-12-25/scripts/theoretical_gap_checks.py
python -m pytest -q -p no:cacheprovider research/remediation_integrity_2026-12-25/tests/test_remediation_regressions.py
```

Test runs never touch the original `data/database/lab.sqlite3`.
