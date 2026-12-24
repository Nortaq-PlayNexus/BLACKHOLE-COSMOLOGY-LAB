# Release package: BLACKHOLE COSMOLOGY LAB research record - v12.2.0 CANDIDATE (NOT published)

**Status:** local release candidate only. **NOT uploaded, NOT published, no DOI reserved, no git push, no change to any Zenodo record.**

| Field | Value |
| --- | --- |
| Basis (published) | `11.0.0` - DOI `10.5281/zenodo.25608046` (record `25608046`), concept DOI `10.5281/zenodo.25312341` |
| Previous published version | `10.0.0` - DOI `10.5281/zenodo.25448271` (record `25448271`); its phases 15-28 archive is included in the payload |
| Superseded candidates (preserved unchanged) | `12.1.0` (archive SHA-256 `9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc`, directory `release_2026-12-25_v12_1_candidate/`); `12.0.0` (BLOCKED; SHA-256 `2285d9972cd49f6d6279000849b84ff915c3abe594f522ed84bafc174f3eebeb`, directory `release_2026-12-25_v12_candidate/`) |
| Proposed version | `12.2.0` |
| Proposed date | 2026-12-25 |
| Archive | `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-2.zip` |
| Archive bytes | 2,455,252 |
| Archive SHA-256 | `d051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0` |
| Payload files | 234 (uncompressed 4,173,169 bytes) |
| Payload composition | 187 v12.1.0 payload files byte-identical + root `README_RELEASE.md` replaced + 46 v12.2 workspace files = 234 |
| Independent extraction | **PASS** - 234/234 files verified against manifest and SHA256SUMS; 0 missing/mismatch/extra; no excluded originals/caches |
| Clean-room validation | **PASS** - fresh venv with declared dependencies only; fresh extraction; v12.2: 12/12 tests + resolution checks; preserved v12.1: targets 6/6, tests 11/11; independent re-derivations PASS |
| Preservation | v11 archive, v12.1 candidate (14 files), v12.0.0 candidate (10 files), v10 archive, emergency preservation archive and database verified unchanged |

## Files in this candidate directory

| File | Purpose |
| --- | --- |
| `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-2.zip` | Release candidate payload |
| `manifest.json` / `manifest.csv` | Per-file payload manifest (bytes + SHA-256), archive metadata, payload relationships |
| `SHA256SUMS.txt` | Per-file payload checksums (234 entries) |
| `extraction_verification.json` | Independent fresh-extraction verification result |
| `clean_room_validation.json` / `clean_room_validation_report.md` | Independent clean-room validation evidence and report |
| `clean_room_validator.py` | Clean-room validator script (candidate-level evidence; not in payload) |
| `preservation_verification.json` | Verification that prior archives/candidates, v10, emergency archive and database are unchanged and payload relationships hold |
| `metadata.json` | Proposed v12.2.0 Zenodo metadata |
| `release_notes.md` | Version notes |
| `publication_readiness_report.md` | Readiness verdict, resolved/unresolved items, publish conditions (not executed) |
| `RELEASE_ASSETS_SHA256SUMS.txt` | Checksums of all files in this candidate directory (except itself) |
| `README.md` | This file |

## What v12.2 resolves (added over the v12.1 payload)

`research/remediation_v12_2_2026-12-25/` (46 files):

1. **U-01/U-02 micro-average (formerly Class D):** explicit Dirac spinor derivation gives fixed-magnitude `s_P²=(ℏn)²/4` (`α=κ/16`, M2) and `S_OK²=(ℏn)²/16`; unpolarized quantum Casimir `3/4` (`α=3κ/16`, M4); Popławski `1/8` is half the fixed-magnitude value and an explicitly assumed random-spin scaling (Hehl et al. 1976 p. 409); PBO p. 75 Eq. (4.43) printed `S²=ℏ²ρ²/8` is 2× the spin-1/2 value in PBO's own normalization and 4× the Popławski-converted value (source inconsistency/unstated convention). Baseline `α=κ(ℏc)²/32` (M1) retained by convention; random orientation averaging cannot explain 1/8.
2. **U-03 Dirac-spinor branch (formerly C):** Popławski 2012 Eqs. (11)–(26) temperature law makes continuity exact (`a(T)=(a_rT_r/T)exp(3α_Dh_n²T²/(4h_*))`); `T_cr=sqrt(2h_*/(3α_Dh_n²))`, `a_cr>0`, `v=sqrt(32e/243)(h_*/h_n)a_rT_r` verified symbolically/numerically. The bounce is a **cusp** (`a(t)≈a_cr+v|t|`; `ȧ` jumps; curvature distributional), not a smooth regular bounce; NEC/SEC/WEC hold, DEC violated at bounce.
3. **U-04 missing phases 29, 49A, 49B, 49H, 49K, 49L, 49M (formerly UNRESOLVED):** curated unmodified recovery evidence (18 files, SHA-256 verified, local-path-free): Phase 29 status only (R3, no report); 49B/H/K/L/M attempted-not-completed responses (R3, no files); 49A never a phase (R5). No original report exists; status counts unchanged; nothing fabricated.
4. **Registers/docs:** `UNRESOLVED_RESOLUTION_REGISTER.json/.md` (U-01..U-11: RESOLVED 5, NOT_RESOLVED 4, RESOLVED_POLICY 1, EXTERNAL_NOT_PERFORMED 1); `PHASE_REGISTER_V12_2.json/.md` (85 rows, counts unchanged, dispositions); `DEPENDENCY_PROPAGATION_V12_2.json/.md` (DEP-01..DEP-14 carried + DEP-15..DEP-17); `CORRECTIONS_AND_RECALCULATION_REGISTER_V12_2.md` (C-033..C-036); `SOURCE_EVIDENCE_V12_2.md`; `MICRO_AVERAGE_RESOLUTION.md`; `DIRAC_BRANCH_CLOSURE.md`; `MISSING_PHASE_DISPOSITION.md`; `V12_2_RESOLUTION_REPORT.md`; `README.md`; `requirements_manifest.json`; scripts, tests, validation outputs.

## What remains genuinely open (NOT_RESOLVED)

U-05 first-principles torsion elimination / complete EC action; U-06 full torsionful/non-ideal spin transport and conservation; U-07 physical DOF count, strong hyperbolicity, constraint propagation; U-08 inhomogeneous collapse/bounce, black-hole interior, horizons/junction conditions; U-10 independent human peer review (external). See `UNRESOLVED_RESOLUTION_REGISTER.md` and `publication_readiness_report.md`.

## Verification in one command

From an extracted archive root with the pinned dependencies from `research/remediation_v12_2_2026-12-25/requirements_manifest.json`:

```text
python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py
```

Expected: exit 0; v12.2 tests 12 passed; resolution checks PASS. The preserved v12.1 command (`research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py`) also passes (6/6 targets, 11/11 tests). See `clean_room_validation_report.md`.

## Scientific non-claims

No complete torsionful Einstein-Cartan cosmological solution, first-principles derivation of the 1/8 spin average, full Weyssenhoff transport/conservation law, physical degree-of-freedom count from the H-sector matrices, strong hyperbolicity, smooth regular Dirac-branch or inhomogeneous bounce, black-hole interior universe, baby universe, horizon or junction-condition result is claimed. The spin-fluid bounce models are effective homogeneous fluid truncations and violate NEC/SEC/WEC/DEC at the bounce; the Dirac branch bounce is a cusp with distributional curvature; most phases remain PARTIAL or C; the 85-entry audit is not a fresh execution of all phases and not peer review. Not peer-reviewed. Database excluded (preserved as found in emergency preservation archive). Previous published versions remain the archival record. See `publication_readiness_report.md`.
