# Release package — BLACKHOLE COSMOLOGY LAB research record v14.0.0 (PUBLISHED increment)

**Status: PUBLISHED on Zenodo on 2026-12-25** as version `14.0.0`, DOI `10.5281/zenodo.25617486`, record `25617486`, concept DOI `10.5281/zenodo.25312341`. Previous published version `13.0.0` (DOI `10.5281/zenodo.25614183`, record `25614183`) remains unchanged and is now `is_last: false`. See `PUBLISHED.md` and `publication_receipt.json`.

| Field | Value |
| --- | --- |
| Published version | `14.0.0` — DOI `10.5281/zenodo.25617486` (record `25617486`) |
| Publication date | 2026-12-25 |
| Concept DOI | `10.5281/zenodo.25312341` |
| Previous published version (unchanged) | `13.0.0` — `10.5281/zenodo.25614183` |
| Archive | `BLACKHOLE-COSMOLOGY-LAB-research-v14-holst-transport-programme.zip` |
| Archive bytes | 111,228 |
| Archive SHA-256 | `5fd8935348f631a75306cc6d44de6f868396c1e8a211fcfdd26c423f3d00d916` |
| Payload files | 53 (283,257 uncompressed bytes) |
| Independent extraction | **PASS** — 53/53 files, zero missing/mismatch/extra, SHA256SUMS matches manifest, no caches/database/local paths |
| Clean-room validation | **PASS** — seven verification scripts exit 0; 70/70 tests pass in fresh extraction |
| Preservation | v13 archive, v12.2/v11 archives, emergency archive, database and v13 Zenodo record unchanged |

## Workspaces in the increment

- `research/v14_u05_holst_torsion_elimination/` — U-05a
- `research/v15_u05b_holst_cosmology/` — U-05b
- `research/v16_u05c_nieh_yan_boundary/` — U-05c
- `research/v17_u07a_principal_symbol/` — U-07a
- `research/v18_u06a_torsionful_transport/` — U-06a
- `research/v19_u05d_belinfante_bridge/` — U-05d
- `research/v20_u08a_scalar_perturbations/` — U-08a

## Files in this candidate directory

| File | Purpose |
| --- | --- |
| `BLACKHOLE-COSMOLOGY-LAB-research-v14-holst-transport-programme.zip` | Increment payload archive |
| `manifest.json` / `manifest.csv` | Per-file payload manifest and archive metadata |
| `SHA256SUMS.txt` | Per-file payload hashes |
| `extraction_verification.json` | Independent extraction check |
| `clean_room_validation.json` / `clean_room_validation_report.md` | Fresh-extraction validation evidence |
| `preservation_verification.json` | Preservation and previous-record checks |
| `metadata.json` | Proposed v14.0.0 Zenodo metadata |
| `release_notes.md` | Version notes |
| `publication_readiness_report.md` | Readiness verdict and limitations |
| `HUMAN_REVIEW_CHECKLIST.md` | Pre-publication review checklist |
| `RELEASE_ASSETS_SHA256SUMS.txt` | Checksums of candidate-directory files |
| `PUBLISHED.md` | Publication record and post-publication verification |
| `publication_receipt.json` | Machine-readable publication receipt |
| `README.md` | This file |

## Reproduce from the extracted archive

```text
python -B -X utf8 research/v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py
python -B -X utf8 research/v15_u05b_holst_cosmology/scripts/holst_cosmology_scaling.py
python -B -X utf8 research/v16_u05c_nieh_yan_boundary/scripts/verify_nieh_yan_boundary.py
python -B -X utf8 research/v17_u07a_principal_symbol/scripts/principal_symbol_u07a.py
python -B -X utf8 research/v18_u06a_torsionful_transport/scripts/verify_torsionful_transport.py
python -B -X utf8 research/v19_u05d_belinfante_bridge/scripts/verify_belinfante_bridge.py
python -B -X utf8 research/v20_u08a_scalar_perturbations/scripts/scalar_perturbations_u08a.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v14_u05_holst_torsion_elimination/tests research/v15_u05b_holst_cosmology/tests research/v16_u05c_nieh_yan_boundary/tests research/v17_u07a_principal_symbol/tests research/v18_u06a_torsionful_transport/tests research/v19_u05d_belinfante_bridge/tests research/v20_u08a_scalar_perturbations/tests
```

Expected: all scripts exit 0; **70 passed**.

## Scientific non-claims

U-05, U-06, U-07 and U-08 remain partial/open overall. No complete fundamental spin-fluid action, full nonlinear Einstein–Cartan constraint closure, complete non-ideal spin transport, full inhomogeneous Einstein–Cartan bounce solution, horizon or Riemann–Cartan junction-condition solution is claimed. Not peer-reviewed. Earlier published versions remain the archival record.
