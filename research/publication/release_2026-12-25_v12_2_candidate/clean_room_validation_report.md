# Independent clean-room validation report - v12.2.0 candidate

**Verdict: PASS.** The v12.2 candidate archive was extracted and validated in a fresh working directory using a fresh Python virtual environment containing only the dependencies declared in `requirements_manifest.json`. No access to the original repository workspace, staging directory, database, network, or corrupt Phase 62 originals was required. Both the v12.2 advertised validation and the preserved v12.1 advertised validation were run from the extracted archive.

Machine-readable evidence: `clean_room_validation.json`; validator script: `clean_room_validator.py`; extraction evidence: `extraction_verification.json`.

## 1. Environment

| Item | Value |
| --- | --- |
| Python | 3.12.10 (fresh venv from base CPython) |
| Platform | Windows 11 x86_64 (`win32`) |
| Direct dependencies | sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0 |
| `pip freeze` | `Pygments==2.21.1`, `colorama==0.4.6`, `iniconfig==2.3.1`, `mpmath==1.3.0`, `numpy==2.5.4`, `packaging==26.4`, `pluggy==1.7.0`, `pytest==9.2.0`, `scipy==1.18.1`, `sympy==1.14.0` (exact match to manifest) |

## 2. Independent archive extraction and checksum verification

- Archive: `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-2.zip`, **2,455,252 bytes**, SHA-256 `d051bc131a91a0c57b1dff1835170008bfee56efa3b78cc7b52ff46ea7276ce0`.
- `ZipFile.testzip()` = `None`; 234 zip members; manifest file count 234; 234 extracted files; total payload 4,173,169 bytes.
- Missing: 0; mismatched: 0; extra: 0; `SHA256SUMS.txt` 234 entries match manifest; archive hash/bytes match `manifest.json`.
- No `__pycache__`, `.pyc`, database, or excluded corrupt Phase 62 originals are present.

## 3. Advertised validations from the extracted archive

**v12.2** — `python -B -X utf8 research/remediation_v12_2_2026-12-25/scripts/run_validation_v12_2.py`:

- Exit code 0; all four scripts returned 0; pytest **12 passed, 0 failed, 0 errors** (`12 passed in 0.83s` in the clean-room run; log in `validation/pytest_v12_2.log`).
- Resolution checks all PASS: micro-average derivation, Dirac branch closure, missing-phase dispositions (7/7), registers (85 phase rows; 11 unresolved entries: RESOLVED 5, NOT_RESOLVED 4, RESOLVED_POLICY 1, EXTERNAL_NOT_PERFORMED 1).

**v12.1 (preserved)** — `python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py`:

- Exit code 0; independent targets **6/6 PASS** (T-HSECTOR, T-62, T-49S, T-52, T-SPIN, T-54); regression tests **11 passed, 0 failed** (`11 passed in 0.91s`; log in `validation/pytest_v12_1.log`).

**Regenerated outputs match archived payload outputs** after excluding volatile timestamps/pytest timing (validated for v12.2 and v12.1 outputs, registers and summaries). No cache directories or `.pyc` files were created in the extracted tree.

## 4. Independent re-derivations (no payload-script imports)

| Check | Independent result | Status |
| --- | --- | --- |
| Normalization conversion | `s = −2 c S`; `(κ/4)s² = κS²`; Class B confirmed | PASS |
| Bounce models M1–M4 | Independent `a_b = √(q0/ρ_r0)`, quadrature, ODE event reproduce all archived values; NEC/SEC < 0; constraint residuals < 1e-7 | PASS |
| Phase 62 | Exponents `(-1,-5,-6,-3)` both signatures; `a⁶S²=σ_A²/8` | PASS |
| H-sector | 42×60 selection/projection matrix rank 42, nullity 18, 42 unit rows/distinct columns | PASS |
| Micro-average (v12.2) | Independent 4×4 Dirac gamma/spinor computation: `n=2`, `s_vec=(0,0,1)`, `s_vec²/n²=1/4`; PBO/OK fixed-magnitude `S²=ℏ²n²/16` confirmed; archived values match | PASS |
| Dirac branch (v12.2) | Independent symbolic continuity coefficient `0`; `T_cr/T_st=√(2/3)`; numeric `T_cr=0.7847606893`, `a_cr/A=2.1009223490`, `v/A=2.5558561876` equal Friedmann/Eq. (24), matching archived results to <1e-12 | PASS |
| Missing-phase evidence (v12.2) | Curated 18-file evidence manifest SHA-256 verified; 7/7 dispositions; corrupt originals absent | PASS |
| Historical v10 archive | SHA-256 `ba99212f…`, 773,910 bytes, 39 members | PASS |

## 5. Limits

- This is a computational clean-room validation: reproducibility, checksums, declared dependencies, and the stated symbolic/numerical derivations. It is not independent human mathematical peer review and does not validate physical viability.
- Open items U-05..U-08 (first-principles torsion elimination/EC action; full torsionful transport/conservation; physical DOF/strong hyperbolicity; inhomogeneous/black-hole interior physics) remain open research programmes and are not claimed as resolved.
- The v12.2 micro-average resolution is a convention/assumption resolution, not a claim that the `1/8` literature value was derived; the baseline `α=κ(ℏc)²/32` remains a declared project choice.
- The Dirac branch bounce is a cusp with distributional curvature, not a smooth regular bounce; the spin-fluid branch bounce violates NEC/SEC/WEC/DEC and is an effective homogeneous truncation only.
