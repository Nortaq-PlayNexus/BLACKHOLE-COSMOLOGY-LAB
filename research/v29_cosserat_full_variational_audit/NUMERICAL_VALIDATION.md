# Numerical validation (C24)

## 1. Environment and branch

- Repository: `Nortaq-PlayNexus/BLACKHOLE-COSMOLOGY-LAB`.
- Isolated branch: `research/v29-cosserat-full-variational-audit`.
- Starting commit (v28 tip): `dd6ff22d46fed692eb4fb68bbdf07f262caf7b03`.
- Integration branch `research/integration-2026-12-25` inspected at `dfebe4dcfea70803e2448934777a6af6f717b1f3` and left untouched.
- Pinned research Python: `C:/Users/PlayNexus/AppData/Local/Temp/opencode/v121_cleanroom/venv/Scripts/python.exe` (Python 3.12.10; numpy 2.5.4, scipy 1.18.1, sympy 1.14.0, pytest 9.2.0, mpmath 1.3.0).
- All tests and scripts run with `-B -X utf8`; no caches are committed.

## 2. Reproducible scripts

| Script | Purpose | Key independent check |
| --- | --- | --- |
| `scripts/verify_material_connection.py` | C15 complete material connection and constrained `δΩ` | Pointwise first-jet test on 20 random Lorentz frames/connections; direct variation vs expanded formula and provisional v28 formula |
| `scripts/torsion_double_counting.py` | C16 covariant identity and coefficient comparison | Rest/boosted `S^{ij}Ω^K_ij=Σ^{μν}u^λK_{μλν}`, U-05a operator, source/scaling ratios, β limits |
| `scripts/cartan_holst_variation.py` | C17 independent connection variation, operator scan, limits | Direct 24-basis connection variation of `(1/2)SΩ^K`; solution ratios, Workstream-B Δ, boundary reference |
| `scripts/spin_models.py` | C19 three constitutive models | Finite-difference gradient check, commutator parallelity, ODE precession, H/Q conservation, FLRW `a^-3` residual |
| `scripts/weyssenhoff_dirac_limits.py` | C20 ideal Weyssenhoff conditions and Dirac mismatch | `q_min` ratio, FLRW scaling, U-05a self-consistent Δ, Dirac Clifford/antisymmetry vs Weyssenhoff `1/√3` |
| `scripts/noether_currents.py` | C21 Belinfante/Noether structure and particle number | Smooth-field symmetric `T_B` test, Dirac vs Weyssenhoff double divergence, Workstream-A JSON residual, FLRW continuity |
| `scripts/constraint_dof_dirac.py` | C22 reduced Dirac–Bergmann analysis | 6×6 PB rank, nullity, DOF count, orthonormality Jacobian rank |
| `scripts/stability_hyperbolicity.py` | C23 linearized stability/hyperbolicity | Stationary backgrounds, Jacobian spectra, parameter scan, biaxial saddle, EOS scan |
| `scripts/independent_validation.py` | C24 independent aggregate validation | Re-implements 24×24 torsion operator from scratch, compares v14 matrices/solutions, 5 boosts × 10 β, external-torsion negative control, aggregates residuals |
| `scripts/run_all_validation.py` | Orchestrates all scripts | Runs scripts in dependency order; records exit codes in `RUN_ALL_VALIDATION.json` |

## 3. Key numerical results

1. **C15 material connection** (`MATERIAL_CONNECTION_CHECK.json`, PASS):
   - general constrained variation residual `3.55e-15`;
   - pure rotation corrected formula residual `4.44e-16`;
   - provisional v28 `D_uη+[Ω,η]` failed in `20/20` trials;
   - connection variation term treated as linear contraction residual `0.0`.
2. **C16 torsion double counting** (`TORSION_DOUBLE_COUNTING.json`, PASS):
   - covariant identity residual `3.55e-15`;
   - torsion solution ratio v28/kinetic-only `2.0`; quartic coefficient ratio `4.0` over all tested β;
   - β→0 power-law fits: torsion norm exponent `0.99999`, effective spin coefficient exponent `1.99998`;
   - β reflection: max difference in effective coefficient `0.0` for the tested physical channel.
3. **C17 Cartan–Holst** (`CARTAN_HOLST_VARIATION.json`, PASS):
   - connection-variation residual `4.44e-16`;
   - torsion ratio `2.0`, effective spin ratio `4.0` over 13 β values;
   - 60-point β scan: minimum singular value `0.500`, no singular β; Workstream-B Δ max `2.22e-16`;
   - operator is algebraic and full-rank in tested range.
4. **C19 constitutive models** (`SPIN_MODELS.json`, PASS):
   - quadratic isotropic commutator `1.57e-16`;
   - nonlinear isotropic commutator `0.0`;
   - anisotropic commutator `0.895` (non-trivial precession);
   - Q/H conservation relative drift `< 2e-15`; FLRW `a^-3` residual `< 1e-12`.
5. **C20 Weyssenhoff/Dirac** (`WEYSSENHOFF_DIRAC_LIMITS.json`, PASS as audit; Dirac limit FAILED/OPEN):
   - kinetic source equals U-05a `1/2` channel; `q_min` ratio `1.0`;
   - Weyssenhoff current total-antisym norm ratio `0.577350269... = 1/√3`;
   - Dirac spin-current total-antisym residual `< 1e-12`; Clifford residual `< 1e-12`.
6. **C21 Noether** (`NOETHER_CURRENTS.json`, PASS as partial audit):
   - Dirac-type double divergence `1.07e-16`; Weyssenhoff-type `0.635` (nonzero negative control);
   - `T_B` symmetry residual `< 1e-12` when Lorentz identity imposed;
   - particle continuity residual `0.0`;
   - Workstream-A interacting Dirac residual max `3.97e-14` (from validated v26 JSON).
7. **C22 constraints** (`CONSTRAINT_DOF.json`, PASS reduced):
   - all three generic orientations: PB rank `6`, nullity `0`, second-class `6`, first-class `0`, DOF `3.0`;
   - orthonormality constraint Jacobian rank `6`, nullspace rotational dimension `3`;
   - full coupled theory explicitly `OPEN`.
8. **C23 stability** (`STABILITY_HYPERBOLICITY.json`, PASS as audit, unconditional hyperbolicity FALSE):
   - all finite-spin backgrounds stationary (`rhs norm < 1e-9`);
   - isotropic finite-spin eigenvalues zero; uniaxial anisotropic positive/indefinite precession imaginary;
   - biaxial saddle real eigenvalue `+1.54`; Hamiltonian sign failures documented;
   - fluid EOS scan includes `c_s²<0` and `c_s²>1` counterexamples.
9. **C24 independent validation** (`INDEPENDENT_VALIDATION.json`, PASS):
   - independent vs v14 operator matrix differences `< 1e-12` (reported 0 at machine precision for identical basis conventions);
   - independent vs helper solution relative difference `0.0`;
   - max Workstream-B Δ over 5 boost frames × 10 β = `6.34e-16`;
   - torsion-free limit residual `0.0`;
   - arbitrary external torsion negative control Δ = `1.1257` (expected nonzero);
   - source-to-torsion linearity residual `8.17e-23`.

## 4. Independent implementation

`scripts/independent_validation.py` does **not** import the v14 helper for its main computation: it rebuilds the 24 symmetric/antisymmetric torsion basis, lower/upped contortion, curvature scalar, Holst pseudoscalar, quadratic matrices by polarization, source vector for covariant `Σ^{μν}u^λK_{μλν}`, and solves `A(β)x=-(κ16β_src/2)b` independently. It loads the v14 helper only afterward to compare matrices/solutions and to compare the rest-frame source vector with U-05a. This guards against transcription errors in signs/index ordering; the match to `< 1e-12` is non-vacuous because the external-torsion negative control is nonzero (`Δ=1.1257`) and the v28 provisional δΩ formula fails as expected.

## 5. Tests and preserved failures/counterexamples

Pytest suite: `tests/test_v29_audit.py` (10 test functions). It checks all script metrics, negative controls, and required deliverable presence. The test log is `validation/pytest_v29.log`.

Preserved negative results/counterexamples (not hidden):
- v28 provisional `δΩ=D_uη+[Ω,η]` fails 20/20 pure-rotation tests (`MATERIAL_CONNECTION_CHECK.json`);
- v28 double-counted `α=1/2` kinetic+LΣ gives torsion ratio 2 and quartic ratio 4 (`TORSION_DOUBLE_COUNTING.json`, `CARTAN_HOLST_VARIATION.json`);
- direct Dirac/Weyssenhoff identification fails total-antisymmetry representation test (`1/√3` vs totally antisymmetric);
- Weyssenhoff-type `T_B` has nonzero double divergence (`0.635`) and therefore no automatic conserved symmetric Belinfante tensor;
- stability counterexamples: Hessian sign failures, biaxial real saddle (`+1.54`), fluid `c_s²<0`/`c_s²>1`;
- preserved prior corrections: ERR-04/ERR-13 (v26 sign error/retraction), ERR-14 (v27 boosted coupling broadcasting bug) remain referenced and untouched; v27 corrected cancellation still passes.

## 6. Reproduce

From the repository root, with the pinned interpreter:
```powershell
& 'C:/Users/PlayNexus/AppData/Local/Temp/opencode/v121_cleanroom/venv/Scripts/python.exe' -B -X utf8 research/v29_cosserat_full_variational_audit/scripts/run_all_validation.py
& 'C:/Users/PlayNexus/AppData/Local/Temp/opencode/v121_cleanroom/venv/Scripts/python.exe' -B -X utf8 -m pytest -q -p no:cacheprovider research/v29_cosserat_full_variational_audit/tests
```
Outputs: `validation/RUN_ALL_VALIDATION.json`, `validation/INDEPENDENT_VALIDATION.json`, individual JSON evidence files, `validation/pytest_v29.log`.

## 7. Limitations

- Numerical/symbolic validation covers algebraic torsion elimination, spin–triad variation, constitutive models, reduced constraint/stability sectors and flat-space Belinfante algebra. It does **not** solve nonlinear curved Einstein–Cartan–Holst fluid equations or verify a full curved Noether theorem.
- Boosted Workstream-B cancellation is checked numerically over five frames, not symbolically for arbitrary boosts; exact `β=0` degenerate limit remains open.
- Full fluid+gravity constraint closure, full cosmological principal symbol, Dirac coarse-graining, and nonlinear torsion/boundary junction dynamics remain open.
- No numerical test is claimed as a substitute for the symbolic derivations; symbolic and numerical results are reported separately below.

## 8. Classification by evidence type

| Claim | Symbolic derivation | Numerical check | Classification |
| --- | --- | --- | --- |
| Corrected constrained `δΩ` | pointwise algebra in VARIATIONAL_DERIVATION | first-jet 20 trials | SYMBOLICALLY + NUMERICALLY VERIFIED |
| v28 `δΩ` sign | relative-sign algebra | fails 20/20 | FAILED / CORRECTED |
| `SΩ^K=ΣuK` identity | exact index contraction | rest/boosted 3.55e-15 | SYMBOLICALLY + NUMERICALLY VERIFIED |
| Kinetic+`L_Σ` double counting | coefficient algebra | ratios 2 and 4 | SYMBOLICALLY + NUMERICALLY VERIFIED |
| Cartan-Holst algebraic solution/limits | U-05a operator + scaling | 13 β + 60 scan | NUMERICALLY VERIFIED, CONDITIONALLY DERIVED |
| Isotropic/anisotropic transport | commutator/parallelity | ODE/Jacobian | SYMBOLICALLY + NUMERICALLY VERIFIED |
| Weyssenhoff limit | special-condition action reduction | q ratio 1.0, a^-3 | CONDITIONALLY DERIVED |
| Dirac coarse-graining | representation mismatch | 1/√3, total antisym | OPEN / direct identification FAILED |
| Flat Belinfante algebra | canonical/Lorentz identity | smooth-field test | SYMBOLICALLY + NUMERICALLY VERIFIED |
| Curved RC Noether identity | variational form only | not solved | OPEN / CONDITIONAL |
| Reduced DOF=3 | Dirac–Bergmann | PB rank 6 | SYMBOLICALLY + NUMERICALLY VERIFIED |
| Full coupled DOF | not available | not computed | OPEN |
| Unconditional hyperbolicity | reduced linearization | counterexamples | FAILED / OPEN full |

Source and dependency manifest: `SOURCE_AND_DEPENDENCY_MANIFEST.json`.
