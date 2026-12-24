# Independent clean-room validation report - v12.1.0 candidate

**Verdict: PASS.** The v12.1 candidate archive was extracted and validated in a fresh working directory using a fresh Python virtual environment containing only the dependencies declared in `research/remediation_v12_1_2026-12-25/requirements_manifest.json`. No access to the original repository workspace, staging directory, database, network, or corrupt Phase 62 originals was required.

Machine-readable evidence: `clean_room_validation.json`; validator script: `clean_room_validator.py`; extraction evidence: `extraction_verification.json`.

## 1. Environment

| Item | Value |
| --- | --- |
| Python | 3.12.10 (fresh venv created from base CPython) |
| Platform | Windows 11 x86_64 (`win32`) |
| Direct dependencies | sympy 1.14.0, numpy 2.5.4, scipy 1.18.1, pytest 9.2.0 |
| Transitive packages (`pip freeze`) | `Pygments==2.21.1`, `colorama==0.4.6`, `iniconfig==2.3.1`, `mpmath==1.3.0`, `packaging==26.4`, `pluggy==1.7.0`, plus direct packages above |
| Install command | `venv/Scripts/python -m pip install --disable-pip-version-check --no-cache-dir sympy==1.14.0 numpy==2.5.4 scipy==1.18.1 pytest==9.2.0` |
| Matches declared `pip_freeze_expected` | yes, exact list equality |

## 2. Independent archive extraction and checksum verification

- Archive: `BLACKHOLE-COSMOLOGY-LAB-research-v30-v75-remediation-v12-1.zip`, **2,333,776 bytes**, SHA-256 `9b2bcaa4f9e4365720cf0d524a5df454cf319705f075a773f56b6fe379572edc`.
- `ZipFile.testzip()` = `None` (no bad member); 188 zip members; manifest file count 188; 188 extracted files; total payload 3,852,204 bytes.
- Missing: 0; mismatched: 0; extra: 0; `SHA256SUMS.txt` has 188 entries matching the manifest exactly; archive hash/bytes match `manifest.json`.
- No `__pycache__`, `.pyc`, database, or excluded corrupt Phase 62 originals (`phase62_symbolic_results.json`, `phase62_symbolic_verification.py`) are present in the extracted archive.

## 3. Advertised validation from the extracted archive

Command run from the freshly extracted archive root with the venv Python:

```text
python -B -X utf8 research/remediation_v12_1_2026-12-25/scripts/run_validation_v12_1.py
```

- Exit code 0; all four analysis/build scripts exited 0.
- Independent target checks: **6/6 PASS** — T-HSECTOR, T-62, T-49S, T-52, T-SPIN, T-54.
- Regression tests (`tests/test_v12_1_regressions.py`): **11 passed, 0 failed, 0 errors, 0 skipped** (`11 passed in 0.84s` in the clean-room run; log saved in the payload as `validation/pytest_v12_1.log`).
- No cache directories or `.pyc` files were created in the extracted tree.
- Regenerated validation outputs match the archived payload outputs:
  - `normalization_results.json`, `cosmology_models_results.json`, `independent_target_checks_v12_1.json`: equal after excluding the volatile `generated_utc` field;
  - T-62 in the extracted-state run records both corrupt originals as absent (`present: false`, `absent_as_expected_in_public_archive: true`, `originals_ok: true`), and the successor re-derivation passes;
  - `PHASE_REGISTER_V12_1.json`, `DEPENDENCY_PROPAGATION_V12_1.json`, `registers_summary.json`: byte/dictionary-identical before and after regeneration.
- `validation_summary_v12_1.json` reports `overall_status = PASS`, targets 6/6, pytest 11 passed / 0 failed / 0 errors.

## 4. Independent re-derivations (no payload-script imports)

The clean-room validator re-implemented key derivations from scratch with SymPy/SciPy/NumPy and compared them to the archived outputs:

1. **Normalization (PASS).** Solving `−(κ/2) u s = κ c u S` gives `s = −2 c S` (`−2S` for `c=1`), hence `s² = 4S²` and `(κ/4)s² = κS²` identically. Ratios of micro conventions over baseline `α=κ(ℏc)²/32`: 1, 2, 4, 6, 18. Archived classifications confirmed: factor 4 = Class B; micro-average = Class D.
2. **Bounce models (PASS).** Independent analytic `a_b = √(q0/ρ_r0)`, quadrature, and `solve_ivp` event integration reproduce all four archived models:

| Model | `α/(κ(ℏc)²)` | `q0` | `a_b` (independent = archived) | `t_b` quadrature / ODE | `ä_b` | `R_b` | `K_b` | NEC_b | SEC_b |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | 1/32 | 0.04 | 0.2 | 0.185097309662 / 0.185097309662 | 1047.197551 | −31415.9265 | 3.289868e8 | −416.667 | −1250 |
| M2 | 1/16 | 0.08 | 0.282842712475 | 0.192439718294 / 0.192439718294 | 370.240245 | −7853.9816 | 2.056168e7 | −104.167 | −312.5 |
| M3 | 1/8 | 0.16 | 0.4 | 0.201630906793 / 0.201630906793 | 130.899694 | −1963.4954 | 1.285105e6 | −26.0417 | −78.125 |
| M4 | 3/16 | 0.24 | 0.489897948557 | 0.206171437778 / 0.206171437778 | 71.252768 | −872.6646 | 2.538478e5 | −11.5741 | −34.7222 |

   All bounces have `ä > 0`, NEC < 0, SEC < 0; archived constraint residuals are all < 1e-7; the four `a_b` values are distinct and `a_b = 0.2` holds only for the baseline convention/parameters.
3. **Phase 62 scaling (PASS).** Independent FLRW tetrad calculation in both metric signatures gives exponents `S_lower = −1`, `S_upper = −5`, `S_squared = −6`, `sigma = −3`, with `a⁶ S² = σ_A²/8`; matches the archived clean successor JSON; successor script contains no `if False` and no hard-coded exponent.
4. **H-sector (PASS).** Independent construction of the 42×60 restricted selection matrix gives 42 unit rows with 42 distinct fixed columns, rank 42, nullity 18; it is an algebraic selection/projection (identity block up to permutation), not a physical degree-of-freedom count.
5. **Historical v10 archive and quarantine (PASS).** v10 zip SHA-256 `ba99212f01d8cdc187e4a2e88f6fdd2767c807587612c7678aeb45de08ea366c`, 773,910 bytes, 39 members; corrupt originals absent from the extracted archive as expected; clean Phase 62 successor present.

## 5. Limits

- This is a clean-room *computational* validation: it confirms reproducibility, checksums, declared dependencies, and the stated symbolic/numerical results. It is not an independent human mathematical peer review and does not validate the physical viability of the models.
- The environment validated is Windows/Python 3.12.10 with the pinned package versions; other versions/platforms were not tested here.
- Open scientific items remain as stated in `publication_readiness_report.md` and the payload's `V12_1_REMEDIATION_REPORT.md` (micro-average Class D; full torsionful EC/PDE/transport/Dirac closure C; non-claims for inhomogeneous/black-hole interior physics).
