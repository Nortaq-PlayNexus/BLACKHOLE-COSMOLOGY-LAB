# Independent clean-room validation report - v13.0.0 candidate

**Verdict: PASS (all checks and independent re-derivations).**

The v13 candidate archive was extracted and validated in a fresh working directory using two fresh virtual environments created from the two declared dependency profiles. No access to the original repository workspace, staging directory, network, database, or corrupt Phase 62 originals was required for validation. The original repository database was not touched by clean-room runs.

Machine-readable evidence: `clean_room_validation.json`; validator: `clean_room_validator.py`; extraction: `extraction_verification.json`.

## 1. Environments

| Profile | Python | Direct packages | Validation purpose |
| --- | --- | --- | --- |
| Research (fresh venv from `requirements_manifest.json` research_profile) | 3.12.10 | sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0, mpmath 1.3.0 (+ transitive expected pip freeze) | v13 full audit, v12.2 and v12.1 carried validation, independent re-derivations |
| Application (fresh venv from root `requirements.txt`) | 3.12.10 | numpy 2.2.3, scipy 1.15.2, sympy 1.13.3, matplotlib 3.10.1, PySide6 6.8.2.1, pyqtgraph 0.13.7, pytest 8.3.5, pytest-cov 6.0.0 | Phase 1 / root production tests 24/24 incl. offscreen PySide6 GUI test |

The two pin sets are mutually incompatible and are intentionally kept as separate declared profiles; `pip freeze` in the research env matches `requirements_manifest.json` exactly.

## 2. Archive extraction and checksum verification

- Archive: `BLACKHOLE-COSMOLOGY-LAB-research-v13-full-phase-audit.zip`, **15,537,940 bytes**, SHA-256 `a3d221dc17565d0b57427cc00da8350d5168e479dd2040824f18184f97ee1de8`.
- `ZipFile.testzip()` = `None`; 871 zip members = 871 manifest files = 871 extracted files; total payload 33,443,446 bytes.
- Missing: 0; mismatch: 0; extra: 0; `SHA256SUMS.txt` 871 entries match manifest; archive hash/bytes match manifest.
- No `__pycache__`, `.pyc`, database, or excluded corrupt Phase 62 originals present in the archive.
- Payload relationship: 233/234 v12.2 payload files byte-identical (only root `README_RELEASE.md` replaced) + 637 added files (585 root/Phase 1 + v2-v28 sources and 52 v13 workspace files) = 871.

## 3. Advertised validations from the extracted archive

1. **v13 full audit** (`research/full_phase_audit_2026-12-25/scripts/run_full_audit.py`): exit 0; all six audit scripts exit 0; audit tests **12/12 passed**; phase register **104 rows** with explicit dispositions; independent math **11/11 PASS**; legacy reconstructed validation **6/6 PASS**; defect register 24 discovered / 20 repaired / 3 confirmed limitations / 1 policy-resolved / 0 remaining actionable.
2. **v12.2 carried validation**: exit 0; 12/12 tests; resolution checks PASS.
3. **v12.1 carried validation**: exit 0; independent targets 6/6 PASS; tests 11/11 passed.
4. **Root/Phase 1 application suite** (app profile, extracted copy without database): **24 passed, 0 failed** (including `test_pyside6_window_constructs_offscreen`). The application's offscreen MainWindow construction seeded `data/database/lab.sqlite3` inside the isolated extracted copy only (expected runtime behavior); no database existed in the archive and the repository database remained at preserved hash `6e979cc066aa...`.
5. **Regenerated outputs match archived outputs:** 35 JSON snapshots compared (v13 workspace outputs/registers, v12.2 and v12.1 validation outputs); all equal after excluding explicitly volatile fields (`generated_utc`, timings, pytest summary block). No cache directories or `.pyc` files created.

## 4. Independent re-derivations (no payload-script imports)

| Check | Independent result | Status |
| --- | --- | --- |
| Spin normalization + Dirac spinor | `s = -2 c S`; `(κ/4)4S² = κS²`; explicit 4×4 Dirac rest spinor gives `n=2`, `s_vec=(0,0,1)`, `s_vec²/n² = 1/4` | PASS |
| H-sector selection/projection | 30×60 rank 30/unit rows; 42×60 rank 42/unit rows/42 fixed columns; algebraic counts only | PASS |
| Spin-fluid bounces M1/M4 | `a_b=0.2` / `0.489897948557`, `t_b=0.185097309662` / `0.206171437778`, `ä=1047.197551` / `71.252768`; NEC/SEC negative; matches archived | PASS |
| Dirac branch | `T_cr=0.7847606893`, `a_cr/A=2.1009223490`, `v/A=2.5558561876` from independent formula; equals archived/Eq. (24) | PASS |
| Phase register and 49A | 104 rows; 49A = NOT_COMPLETED (attempted/refused msgs 1493→1494; primary export hash verified); defect counts 24/20/3/1/0 | PASS |

## 5. Path hygiene

- v13 workspace files contain **no** local-path strings; scripts have no hardcoded local filesystem path literals.
- Historical phase originals (v2–v14f, v15–v28, v30–v75) are preserved byte-identically in the payload so archived sha256 manifests and validation receipts remain valid; 33 historical phase files contain documented local-path text (defect D-010), explicitly recorded as archival content and never used as clean-room dependencies.
- Added v13 workspace files were sanitized (local paths replaced by `<HOME>`, `<REPOSITORY>`, `<TEMPORARY>`, `<BACKUP_ARCHIVE>`); sanitization log in candidate directory. Original repository files are unchanged.

## 6. Limits and non-claims

- This is a computational clean-room validation (reproducibility, checksums, declared dependencies, stated symbolic/numerical results), not independent human mathematical peer review.
- Open theoretical programmes U-05..U-08 (complete EC action/torsion derivation; full torsionful transport/conservation; physical DOF/hyperbolicity/constraint propagation; inhomogeneous/black-hole-interior physics) remain NOT_RESOLVED and are not claimed as resolved.
- The spin-fluid bounce is an effective homogeneous fluid truncation violating NEC/SEC/WEC/DEC at bounce; the Dirac branch bounce is a cusp with distributional curvature; H-sector ranks are not physical degrees of freedom.
- PNG byte checksums in Phases 4/5 vary with matplotlib version (3.10.1 vs 3.11.2); numeric outputs match. Application suite passes with pinned app profile.
