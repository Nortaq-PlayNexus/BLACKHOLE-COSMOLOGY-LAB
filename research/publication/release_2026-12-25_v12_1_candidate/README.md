# Release package: BLACKHOLE COSMOLOGY LAB research record - v12.1.0 CANDIDATE (NOT published)

**Status:** local release candidate only. **NOT uploaded, NOT published, no DOI reserved, no git push, no change to any Zenodo record.**

| Field | Value |
| --- | --- |
| Basis (published) | `11.0.0` - DOI `10.5281/zenodo.25608046` (record `25608046`), concept DOI `10.5281/zenodo.25312341` |
| Previous published version | `10.0.0` - DOI `10.5281/zenodo.25448271` (record `25448271`); its phases 15-28 archive is included unmodified under `research/archive_history/v10_phases_15_28/` |
| Supersedes candidate | `12.0.0` (BLOCKED by adversarial audit; candidate directory preserved byte-for-byte, archive SHA-256 `2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb`) |
| Proposed version | `12.1.0` |
| Proposed date | 2026-12-25 |
| Archive | `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-1.zip` |
| Archive bytes | 2,333,776 |
| Archive SHA-256 | `9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc` |
| Payload files | 188 (uncompressed 3,852,204 bytes) |
| Payload composition | 141 v11.0.0 files byte-identical + root `README_RELEASE.md` replaced + 17 v12.0.0 workspace files byte-identical + 26 v12.1 workspace files + 3 historical v10 archive files (all v12.0.0 payload files other than `README_RELEASE.md` remain byte-identical: 158 identical, 1 replaced, 29 added) |
| Independent extraction | **PASS** - 188/188 files verified against manifest and SHA256SUMS; 0 missing/mismatch/extra; no excluded originals/caches |
| Clean-room validation | **PASS** - fresh venv with declared dependencies only; fresh extraction; targets 6/6; regression tests 11/11; independent normalization, bounce, Phase 62 and H-sector re-derivations passed |
| Preservation | v11 archive, v12.0.0 candidate (10 files), emergency preservation archive and database hashes verified unchanged |

## Files in this candidate directory

| File | Purpose |
| --- | --- |
| `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-1.zip` | Release candidate payload |
| `manifest.json` / `manifest.csv` | Per-file payload manifest (bytes + SHA-256), archive metadata, payload relationships |
| `SHA256SUMS.txt` | Per-file payload checksums (188 entries) |
| `extraction_verification.json` | Independent fresh-extraction verification result |
| `clean_room_validation.json` / `clean_room_validation_report.md` | Independent clean-room validation evidence and report |
| `clean_room_validator.py` | Clean-room validator script (candidate-level evidence; not in payload) |
| `preservation_verification.json` | Verification that v11, v12.0.0 candidate, v10 archive, emergency archive and database are unchanged and that payload relationships hold |
| `metadata.json` | Proposed v12.1.0 Zenodo metadata |
| `release_notes.md` | Version notes |
| `publication_readiness_report.md` | Readiness verdict, resolved blockers, remaining conditions, exact publish action (not executed) |
| `RELEASE_ASSETS_SHA256SUMS.txt` | Checksums of all files in this candidate directory (except itself) |
| `README.md` | This file |

## Contents added over the v12.0.0 payload

- `research/remediation_v12_1_2026-12-25/` (26 files): spin-normalization derivation and convention table (factor 4 = Class B conversion; GAP-7 mixed-convention error corrected in C-025; micro-average 1/8 vs 1/4 vs 3/4 Class D unresolved), four per-convention cosmology models (M1-M4) with derived bounce values, corrected H-sector/spin-transport/bounce documentation, updated phase register (85 entries, counts unchanged) and dependency register (DEP-08..DEP-14), corrections C-025..C-032, `PHASE62_QUARANTINE_RECORD.json`, `requirements_manifest.json`, source hashes, 5 scripts, 11 regression tests, validation outputs, and the v12.1 remediation report.
- `research/archive_history/v10_phases_15_28/` (3 files): historical v10 archive `BLACKHOLE-COSMOLOGY-LAB-research-v15-v28.zip` (773,910 bytes, SHA-256 `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c`, 39 payload files, record 25448271), its release-candidate manifest and a provenance README documenting four post-manifest sanitized members.
- Root `README_RELEASE.md` updated for v12.1.
- The complete v12.0.0 remediation workspace (`research/remediation_integrity_2026-12-25/`, 17 files) is retained byte-identically as historical evidence; its validation claims are superseded by the v12.1 harness.

## Verification in one command

From an extracted archive root with the pinned dependencies from `research/remediation_v12_1_2026-12-25/requirements_manifest.json`:

```text
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py
```

Expected: exit 0; targets 6/6 PASS; pytest 11 passed. See `clean_room_validation_report.md` for the full independent clean-room run.

## Scientific non-claims

No complete torsionful Einstein-Cartan cosmological solution, first-principles derivation of the 1/8 spin average, full Weyssenhoff transport/conservation law, physical degree-of-freedom count from the H-sector matrices, strong hyperbolicity, regular inhomogeneous bounce, black-hole interior universe, baby universe, horizon or junction-condition result, canonical-to-metric bridge, or torsionful Belinfante-Rosenfeld reconstruction is claimed. The bounce models are effective homogeneous fluid truncations and violate NEC/SEC/WEC/DEC at the bounce; most phases remain PARTIAL or C, seven entries are UNRESOLVED, and the 85-entry audit is not a fresh execution of all phases and not peer review. Not peer-reviewed. Database excluded (preserved as found in the emergency preservation archive). Previous published versions remain the archival record. See `publication_readiness_report.md`.
