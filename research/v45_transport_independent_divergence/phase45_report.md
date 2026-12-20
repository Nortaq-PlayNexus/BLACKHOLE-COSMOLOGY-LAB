# Phase 45 report

## Conventions

Signature `(+---)`, `u^mu u_mu=1`, `h^{mu nu}=g^{mu nu}-u^mu u^nu`, and

```text
D_mu_nu = -2c h^{alpha beta} nabla_alpha (u_(mu S_nu)beta).
```

## Verified restricted calculation

The symbolic script `symbolic_tests.py` sets `u=(1,0,0,0)` in flat spacetime, keeps the spin components as arbitrary functions of all coordinates, and imposes only `S_0i=0` (Frenkel).

Results:

```text
D_00 = 0
D_ij = 0
D_0j = c partial_k S_j{}^k
nabla^mu D_mu_nu = partial_t D_0nu
                  = c partial_t partial_k S_nu{}^k   (nu spatial)
```

The divergence is generically nonzero; it vanishes if the spin derivatives in question vanish or are time-independent. Frenkel alone does not make it vanish. Additional spin-transport information, expressed through `Q_alpha_mu_nu = nabla_alpha S_mu_nu`, is required.

## Homogeneous background

For constant spin and constant velocity, `D_mu_nu=0` and its divergence is zero. This is a restricted background cancellation, not a general perturbation result.

## Not completed

The unreduced case with nonconstant velocity, full product-rule expansion, curvature commutation, and a differentiated Frenkel constraint was not completed. The contracted spin derivatives `partial_t partial_k S_nu{}^k` must be supplied by the actual transport equation.

## Decisions

```text
1. Algebraic equivalence of projector forms:      B - established by definition
2. Complete product-rule expansion:               C - only constant-u case done
3. Complete divergence derivation:                C - partial
4. Frenkel-only cancellations:                    C - none established
5. Additional transport information required:     A - yes, Q contractions
6. Homogeneous-background cancellation:           B - verified restricted case
7. Nonzero derivative-spin contributions:         B - verified in constant-u flat case
```

No **D** decision is awarded.

## Files

```text
research/v45_transport_independent_divergence/symbolic_tests.py
research/v45_transport_independent_divergence/test_log.txt
research/v45_transport_independent_divergence/phase45_report.md
```

## Publication

No commit, push, Zenodo upload or publication was performed.
