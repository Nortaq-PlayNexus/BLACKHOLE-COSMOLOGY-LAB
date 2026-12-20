# Phase 12 — spin covariance and acoustic principal-symbol coupling

## Decision

**CONDITIONAL.**

Finite isotropic spin variance does not add a nonzero acoustic speed in the local ideal-transport FLRW block; it renormalizes the already-present `q(n_f)` coefficient. A trace-free anisotropic covariance contributes an algebraic anisotropic stress, but a directional acoustic analysis requires a self-consistent anisotropic background that has not been constructed.

A new finding is that the zero-speed sector is **not guaranteed to be strongly hyperbolic**: coupling between an advective spin mode and the zero-speed acoustic mode can produce a Jordan block. Real eigenvalues are not enough.

## Starting point

```text
Phase 10 Zenodo record: 25367373 (version 7.0.0)
Phase 11 branch:        research/v11-weyssenhoff-principal-symbol
Phase 11 commit:        7ce9739 (verified)
Phase 12 branch:        research/v12-spin-covariance-acoustic-coupling
```

## Main results

| Result | Classification |
|---|---|
| Phase 11 commit and manifest verified | CONFIRMED |
| Isotropic variance reproduces `q=kappa*sigma_s^2/4` | CONFIRMED |
| Anisotropic covariance is trace-free and can be PSD-constrained | CONFIRMED |
| Covariance modes with ideal transport factorize as zero-speed modes | CONFIRMED WITH QUALIFICATIONS |
| Nonzero acoustic polynomial unchanged in the local FLRW block | CONFIRMED WITH QUALIFICATIONS |
| Anisotropic stress is incompatible with a single FLRW scale factor | CONFIRMED |
| Zero-speed Jordan block can defeat strong hyperbolicity | CONFIRMED mathematically |
| Shear source or nonzero polarization changes the determinant | CONFIRMED negative controls |
| Physical non-ideal transport coefficients | BLOCKED |
| Full Einstein–Cartan collapse | NOT ESTABLISHED |

## What does not change

The Phase 9 reduced bound

```text
q <= w(1+w)rho/2
```

is not changed by the variance analysis in the local ideal-transport block. It remains a reduced mean-field bound, not a full Einstein–Cartan theorem.

## Layout

| File | Content |
|---|---|
| [00_REPOSITORY_RECOVERY_AND_SCOPE](00_REPOSITORY_RECOVERY_AND_SCOPE.md) | Starting state and preservation |
| [01_PHASE11_REPRODUCTION](01_PHASE11_REPRODUCTION.md) | Independent Phase 11 check |
| [02_COVARIANCE_DECOMPOSITION_AND_ISOTROPIC_LIMIT](02_COVARIANCE_DECOMPOSITION_AND_ISOTROPIC_LIMIT.md) | Sigma decomposition and q |
| [03_PRINCIPAL_SYMBOL_AND_STRONG_HYPERBOLICITY](03_PRINCIPAL_SYMBOL_AND_STRONG_HYPERBOLICITY.md) | Determinant and Jordan block |
| [04_COVARIANCE_TRANSPORT_AND_STRONG_HYPERBOLICITY](04_COVARIANCE_TRANSPORT_AND_STRONG_HYPERBOLICITY.md) | Transport, averaging, counterexamples |
| [05_FINAL_SCIENTIFIC_DECISION](05_FINAL_SCIENTIFIC_DECISION.md) | Decision and required answers |
| [06_PHASE13_RESEARCH_ROADMAP](06_PHASE13_RESEARCH_ROADMAP.md) | Branching next steps |

## Reproduction

```text
python research/v12/verification/independent_phase12_audit.py --output research/v12/artifacts/independent_phase12_audit.json
python research/v12/validation/run_phase12_validation.py --output-dir research/v12/artifacts
python -m pytest research/v12/tests -q
```

## Plain-English summary

We asked whether a cloud of randomly oriented spins can change how waves move through it even when the average spin is zero. The answer is: the average amount of spin changes the background push, but it does not create a new wave speed by itself. A lopsided spin cloud does create a lopsided stress, but then the simple spherical universe picture is no longer consistent.

We also found a subtle mathematical danger: some of the extra spin disturbances travel at zero speed and can get "stuck" in a way that makes the equations non-diagonalizable. That is weaker than a proper hyperbolic system. It is not a bounce, a black hole, or a new universe.
