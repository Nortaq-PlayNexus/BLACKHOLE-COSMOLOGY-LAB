# Phase 49C report

## Decision: PARTIAL / C

## Conventions

Signature `(+---)`, `u^mu u_mu=1`, `u^mu S_mu_nu=0`, `S_mu_nu=-S_nu_mu`, and

```text
[nabla_mu,nabla_alpha] V^lambda = R^lambda_rho_mu_alpha V^rho.
```

## Established component counts at a point

```text
S_rho_sigma antisymmetric in 4D:          6
Frenkel constraints (independent):         3
Spatial spin after Frenkel:                3

Q_alpha_rho_sigma (antisymmetric rho,sigma): 4*6 = 24
H_mu_alpha_rho_sigma: 4*4*6 = 96
```

The derivative-index pair decomposes as

```text
H_(mu_alpha) symmetric part:  10*6 = 60
H_[mu_alpha] antisymmetric:    6*6 = 36.
```

The antisymmetric part is fixed by the curvature commutator:

```text
H_[mu_alpha]rho_sigma
  = -(1/2)(R^lambda_rho_mu_alpha S_lambda_sigma
          +R^lambda_sigma_mu_alpha S_rho_lambda).
```

This is A given the Riemann convention; the sign follows from the lower-index commutator.

## Differentiated Frenkel

```text
u^nu Q_alpha_nu_beta
  + (nabla_alpha u^nu) S_nu_beta = 0.
```

The second derivative identity involves `H`, `nabla nabla u`, `nabla u` and `Q`. Its full expansion and rank were not completed.

## What remains underdetermined

- Rank of the first differentiated Frenkel constraints on `Q`.
- Rank of the second differentiated Frenkel constraints on `H`.
- Null-space dimension after all constraints.
- Exact contractions of `H` in `nabla^mu D_mu_nu`.
- Whether the residual symmetric components enter the divergence.

## Classification

```text
Curvature-determined antisymmetric part: A (algebraic)
Symmetric derivative-pair component:     C (not reduced)
First differentiated Frenkel:            C (rank not computed)
Second differentiated Frenkel:           C (not expanded)
Independent component count:             C (only unconstrained counts established)
Residual null-space dimension:           C
Divergence dependence on residual:        C
Complete divergence identity:            C
Complete PBO conservation:               C
```

No **D** decision is awarded.

## Obstruction

The exact obstruction is the rank calculation for the differentiated Frenkel constraints and the extraction of the `H` contractions from the divergence. This report does not replace that calculation with a claim.

## Files

```text
research/v49c_second_derivative/phase49c_report.md
```

## Publication

No commit, push, Zenodo upload or publication was performed.
