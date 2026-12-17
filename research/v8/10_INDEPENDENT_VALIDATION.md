# Phase 8 — independent validation

## 1. Independent boundary

`verification/independent_phase8_audit.py` is written for Phase 8 and does
not import production code or historical Phase 3–7 validation modules. It
constructs its own SymPy expressions.

The validation runner writes:

```text
artifacts/independent_phase8_audit.json
artifacts/phase8_results.json
artifacts/source_bibliography.json
artifacts/software_environment.json
artifacts/sha256_manifest.json
```

## 2. Checks

The audit covers:

* the spatial antisymmetric spin correlation contraction;
* `s^2=(hbar*c*n_f)^2/8` and
  `q=kappa*(hbar*c)^2*n_f^2/32`;
* number, spin-correction, and effective-continuity identities;
* direct generic spherical Einstein-tensor formulas;
* direct generic source-divergence formulas with `Q`, `p_r`, and `p_t`;
* the Phase 7 matter determinant and its zero-spin limit;
* the raw/effective Euler overconstraint residual;
* the axisymmetric-covariance negative test;
* homogeneous closed-FLRW reduction;
* regular-center series orders;
* the causal-domain versus positive-acceleration bounce inequality.

## 3. What passing means

A pass means that the displayed analytical identities are internally
consistent. It does not prove:

* a microscopic spin ensemble;
* a full Weyssenhoff dynamical reduction;
* a global Einstein–Cartan well-posedness theorem;
* numerical convergence;
* a collapse, bounce, horizon, or exterior.

## 4. Test policy

Phase 8 tests assert the scientific gate and the independent audit outputs.
They do not weaken tolerances or create a solver in order to make tests pass.
