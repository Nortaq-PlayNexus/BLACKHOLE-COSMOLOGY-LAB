# U-08a — Linear scalar perturbations of the effective spin-fluid bounce

Additive workspace on branch `research/v20-u08a-scalar-perturbations-2026-12-25` (from v19 commit `bb46f72`). No published archive or earlier workspace is modified.

## Main result

In the effective flat-radiation spin-fluid model with `q=θαn²`, `n∝a⁻³`, `ρ∝a⁻⁴`, define `x=a/a_b≥1` and `u=q/ρ=1/x²`. The adiabatic barotropic scalar perturbation closure gives

```text
c_s² = (4/9 - 2u) / (4/3 - 2u)
     = (2x² - 9) / [3(2x² - 3)],
```

which equals the Phase 11/14C acoustic speed. Its behavior across a bounce is pathological:

- **At the bounce `x=1`:** `c_s²=7/3 > 1` — superluminal acoustic propagation.
- **At `x=√(3/2)≈1.2247` (`u=2/3`):** denominator vanishes; `c_s²` has a pole and the potential equation is singular.
- **For `√(3/2)<x<√(9/2)` (`2/9<u<2/3`):** `c_s²<0` — gradient instability; high-k scalar modes grow exponentially.
- **At `x=√(9/2)≈2.1213` (`u=2/9`):** `c_s²=0`.
- **For `x>√(9/2)`:** `0<c_s²<1/3`, approaching `1/3` as `x→∞`.

A WKB estimate across the negative band gives amplification exponent

```text
G(K) ≈ 2.38240544807 K,   K = k a_b,
```

e.g. `G≈23.82` for `K=10`, `G≈238.2` for `K=100`. The exact mode equation is singular at the `c_s²` pole, so this is an instability diagnostic rather than a rigorous transfer matrix.

The Holst factor `θ(β)` only rescales `a_b(β)=√θ a_b(∞)`; the dimensionless locations and instability band in `x=a/a_b` are unchanged. For any finite `θ>0`, high-k modes (`k a_b≫1`) remain in the unstable band.

## Files

| File | Purpose |
| --- | --- |
| `REPORT.md` | Derivation, potential equation validation, regimes and limitations |
| `scripts/scalar_perturbations_u08a.py` | SymPy closure/potential-equation checks, regimes, WKB quadrature |
| `tests/test_scalar_perturbations.py` | Regression tests |
| `validation/SCALAR_PERTURBATION_RESULTS.json` | Machine-readable results |
| `validation/pytest_scalar_perturbations.log` | Test log |
| `requirements_manifest.json` | Declared dependencies |

## Reproduce

```text
python -B -X utf8 research/v20_u08a_scalar_perturbations/scripts/scalar_perturbations_u08a.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v20_u08a_scalar_perturbations/tests
```

## Scope

This is a linear scalar perturbation analysis of the effective homogeneous spin-fluid model in conformal Newtonian gauge with adiabatic barotropic closure and no anisotropic stress. It does not include spin perturbations, anisotropic covariance, entropy modes, vector/tensor modes, horizon/junction conditions or a full inhomogeneous Einstein–Cartan solution. U-08 remains PARTIAL/NOT_RESOLVED overall; U-08a establishes a scalar instability pathology of the effective bounce model.
