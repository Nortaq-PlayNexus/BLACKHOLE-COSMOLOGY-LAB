# Phase 49E report

## Decision: PARTIAL / B for the rank count; C for divergence

## Twice-differentiated Frenkel identity

Differentiating `u^nu Q_alpha_nu_beta + (nabla_alpha u^nu)S_nu_beta=0` gives

```text
0 = (nabla_mu u^nu) Q_alpha_nu_beta
  + u^nu H_mu_alpha_nu_beta
  + (nabla_mu nabla_alpha u^nu) S_nu_beta
  + (nabla_alpha u^nu) Q_mu_nu_beta.
```

This is an A-level identity by direct differentiation; no curvature term appears because the derivatives are not commuted.

## Formal pointwise rank in the local rest frame

With `u=(1,0,0,0)` and `S_0i=0`, the `H` term is `H_mu_alpha_0_beta`.

- `beta=0`: `H_mu_alpha_00=0`, an identity.
- `beta=j`: for each unordered symmetric derivative pair `(mu alpha)` and each `j=1,2,3`, one component `H_(mu alpha)0j` is fixed.

```text
symmetric H components: (10 pairs of mu,alpha) x 6 spin pairs = 60
equations fixing H_(mu alpha)0j: 10 x 3 = 30
exact rank (pointwise jet): 30
nullity: 60-30 = 30
residual: H_(mu alpha)ij, 10 x 3 = 30 components
```

This supports, at the formal-jet level, the Phase 49D hypothesis: `H_(mu alpha)0i` is constrained while `H_(mu alpha)ij` retains residual freedom. It does not establish local smooth realizability.

## Divergence contractions

The complete list of `H` contractions in `nabla^mu D_mu_nu` was not extracted. Their dependence on the 30 residual components is **C**.

## Classifications

```text
First differentiated Frenkel rank:        A (12, inherited)
Twice-differentiated Frenkel identity:    A (direct differentiation)
Second-derivative constraint rank:        B (formal pointwise 30; rank argument not machine-verified)
Null-space dimension:                    B (formal pointwise 30)
Local realizability:                     C
Divergence dependence on residual H:      C
Complete divergence identity:             C
Complete PBO conservation:                C
```

No **D** decision is awarded.

## What is missing

1. A constraint-matrix rank calculation in exact arithmetic.
2. An explicit null-space basis.
3. A local smooth-field construction.
4. The complete `H` contraction list in the divergence.

## Files

```text
research/v49e_second_frenkel/phase49e_report.md
```

## Publication

No commit, push, Zenodo upload or publication was performed.
