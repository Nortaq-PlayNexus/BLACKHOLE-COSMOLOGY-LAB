# Release package: BLACKHOLE COSMOLOGY LAB research record - v13.0.0 (PUBLISHED)

**Status:** **PUBLISHED on Zenodo on 2026-12-25** - version DOI `10.5281/zenodo.25614183`, record `25614183`, concept DOI `10.5281/zenodo.25312341`. See `PUBLISHED.md` and `publication_receipt.json`. Previous published versions remain unchanged; no git push was performed.

| Field | Value |
| --- | --- |
| Published version | `13.0.0` - DOI `10.5281/zenodo.25614183` (record `25614183`) |
| Publication date | 2026-12-25 |
| Concept DOI | `10.5281/zenodo.25312341` |
| Previous published version (unchanged) | `11.0.0` - DOI `10.5281/zenodo.25608046` (record `25608046`) |
| Earlier published version | `10.0.0` - DOI `10.5281/zenodo.25448271` (record `25448271`) |
| Superseded local candidates (preserved unchanged) | `12.2.0` (`d051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0`), `12.1.0` (`9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc`), `12.0.0` BLOCKED (`2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb`) |
| Archive | `BLACKHOLE-COSMOLOGY-LAB-research-v13-full-phase-audit.zip` |
| Archive bytes | 15,537,940 |
| Archive SHA-256 | `a3d221dc17565d0b57427cc00da8350d5168e479dd2040824f18184f97ee1de8` |
| Payload files | 871 (uncompressed 33,443,446 bytes) |
| Payload composition | 233 v12.2.0 payload files byte-identical + root `README_RELEASE.md` replaced + 637 added files (root application/Phase 1: 80; Phase 2-28 sources: 505; v13 audit workspace: 52) = 871 |
| Independent extraction | **PASS** - 871/871 files verified against manifest and SHA256SUMS; 0 missing/mismatch/extra; no excluded originals/caches/database |
| Clean-room validation | **PASS** - research profile v13 audit 12/12 tests + math 11/11 + legacy 6/6; v12.2 12/12; v12.1 targets 6/6 + tests 11/11; application profile root tests 24/24 incl. PySide6 GUI; regenerated outputs match archived; independent re-derivations PASS |
| Preservation | v11, v10, v12.0, v12.1, v12.2 archives/candidates, emergency preservation archive and database verified unchanged |

## Files in this candidate directory

| File | Purpose |
| --- | --- |
| `BLACKHOLE-COSMOLOGY-LAB-research-v13-full-phase-audit.zip` | Published release payload |
| `manifest.json` / `manifest.csv` | Per-file payload manifest (bytes + SHA-256), archive metadata, payload relationships |
| `SHA256SUMS.txt` | Per-file payload checksums (871 entries) |
| `extraction_verification.json` | Independent fresh-extraction verification result |
| `clean_room_validation.json` / `clean_room_validation_report.md` | Independent clean-room validation evidence and report |
| `clean_room_validator.py` | Clean-room validator script (candidate-level evidence) |
| `preservation_verification.json` | Prior archives/candidates, emergency archive and database preservation evidence |
| `sanitization_log.json` | Per-file local-path sanitization log for added v13 workspace payload files |
| `metadata.json` | Published v13.0.0 Zenodo metadata |
| `release_notes.md` | Version notes |
| `publication_readiness_report.md` | Pre-publication readiness assessment and remaining limitations |
| `HUMAN_REVIEW_CHECKLIST.md` | Human review checklist |
| `PUBLISHED.md` | Publication record: DOI, record URL, published file hashes, post-publication verification |
| `publication_receipt.json` | Machine-readable publication receipt |
| `RELEASE_ASSETS_SHA256SUMS.txt` | Checksums of all files in this release directory (except itself) |
| `README.md` | This file |

## What is new in v13

- **Complete phase audit workspace** `research/full_phase_audit_2026-12-25/`: complete 104-row phase register (phases 1-75, 14B-14F, 49A-49Y) with explicit dispositions (PASS 1, PASS_WITH_LIMITATIONS 20, RECONSTRUCTED_AND_VERIFIED 3, PARTIAL 68, BLOCKED 2, NOT_COMPLETED 6, NOT_FOUND 1, UNRESOLVED 3); phase-by-phase audit; reconstruction log; 11 independent math checks; source verification register; defect/repair register (24 discovered, 20 repaired, 3 confirmed limitations, 1 policy, 0 remaining actionable); test coverage register; cross-phase dependency audit; scientific claims/limitations; reproducibility report; zero-issue checklist; baseline inventory and sandbox run evidence; path-free audit scripts/tests; reconstructed Phase 49A primary-export evidence.
- **Phase 49A correction:** v12.2 `NOT_A_PHASE_R5` label corrected to `NOT_COMPLETED` (attempted/refused, primary export msgs 1493->1494, no files; D-008/C-037).
- **Complete project sources added:** root application (app/core/database/docs/scripts/tests/visualisation/main.py/pyproject/requirements/README/LICENSE/etc), Phase 2-14F and Phase 15-28 working sources; v12.2 payload retained byte-identically except README.
- **Reconstructed clean validation** for legacy phases 7, 9-13 (manifest + repo-local v7 Zenodo baseline) replacing local-temp/git-coupled historical runners; historical originals preserved.
- **Known limitations explicit:** U-05..U-08 open theoretical programmes NOT_RESOLVED; historical local-path text in preserved phase originals documented (D-010); PNG hashes vary with matplotlib version (numeric results identical); database and generated experiment data excluded by policy.

## Verification from extracted archive

Research profile (fresh venv from `research/full_phase_audit_2026-12-25/requirements_manifest.json` research_profile):

```text
python -B -X utf8 research/full_phase_audit_2026-12-25/scripts/run_full_audit.py
```

Application profile (fresh venv from root `requirements.txt`):

```text
python -B -X utf8 -m pytest -q -p no:cacheprovider tests
```

Expected: v13 audit 12/12 tests + math 11/11 + legacy 6/6; root tests 24/24. See `clean_room_validation_report.md` and `research/full_phase_audit_2026-12-25/README.md`.

## Scientific non-claims

No complete torsionful Einstein-Cartan action/solution, first-principles 1/8 spin-average derivation, full torsionful/non-ideal transport/conservation, physical degree-of-freedom count, strong hyperbolicity/constraint propagation, smooth regular Dirac or inhomogeneous bounce, black-hole interior universe, baby universe, horizon or junction-condition result is claimed. Spin-fluid bounce models are effective homogeneous fluid truncations violating NEC/SEC/WEC/DEC at bounce; Dirac branch bounce is a cusp with distributional curvature; H-sector matrices are algebraic selection/projection matrices, not physical DOF. Most phases remain PARTIAL/C; not peer-reviewed; no novelty/priority claim. Previous published versions remain the archival record.
