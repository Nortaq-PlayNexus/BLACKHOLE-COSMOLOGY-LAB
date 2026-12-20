# Phase 46 report

## Explicit spin field

Flat Minkowski spacetime, signature `(+---)`, constant normalized velocity `u=(1,0,0,0)`, and

```text
S_12 = A*t*x^2
S_21 = -A*t*x^2
all other components zero
```

with nonzero constants `A` and `c`.

## Verified properties

```text
antisymmetry:         S_mu_nu = -S_nu_mu
Frenkel:              S_mu_nu u^nu = 0 everywhere
velocity:             u^mu u_mu = 1
metric:               flat
transport equation:   none assumed
```

## Derivative-spin tensor and divergence

From

```text
D_mu_nu = -2c h^{alpha beta} partial_alpha (u_(mu S_nu)beta)
```

the nonzero component is

```text
D_02 = -2*A*c*t*x,
```

and the divergence has the nonzero component

```text
(nabla^mu D_mu)_2 = -2*A*c*x.
```

The symbolic test asserts this is nonzero for `A*c*x != 0`.

## What is disproved

The explicit example disproves the universal claim:

> Frenkel alone implies `nabla^mu D_mu_nu = 0`.

It does **not** disprove:

- that a specific transport equation could enforce the divergence to vanish;
- that the complete effective stress-energy tensor is conserved.

## Additional constraints

The example satisfies antisymmetry, Frenkel, flat metric and velocity normalization. It does not satisfy any nontrivial spin-transport equation, because none was assumed. Its compatibility with the complete PBO dynamics is **UNRESOLVED**.

## Classifications

```text
1. Frenkel satisfaction:                     A - ESTABLISHED
2. Nonzero derivative-spin tensor:            A - ESTABLISHED
3. Nonzero derivative-spin divergence:        A - ESTABLISHED
4. Disproof of universal Frenkel-only cancellation: A for the stated claim
5. Compatibility with additional kinematic constraints: B - ESTABLISHED for listed constraints
6. Compatibility with complete PBO spin dynamics: C - UNDERDETERMINED
7. Conservation of the complete effective tensor: C - UNDERDETERMINED
```

No **D** is awarded to complete-tensor conservation, which was not tested.

## Direct answers

1. Explicit field: `S_12=A*t*x^2`, `S_21=-A*t*x^2`.
2. Exact nonzero component: `(nabla^mu D_mu)_2 = -2*A*c*x`.
3. Frenkel everywhere? Yes.
4. Universal claim disproved? Frenkel-only divergence cancellation.
5. Equation that could still enforce cancellation? A specific spin-transport law for `partial_t partial_k S_j^k`.
6. Does this decide complete PBO conservation? No.
7. Remains unresolved? Compatibility with full spin dynamics and complete-tensor conservation.

## Files

```text
research/v46_frenkel_counterexample/symbolic_tests.py
research/v46_frenkel_counterexample/test_log.txt
research/v46_frenkel_counterexample/phase46_report.md
```

## Publication

No commit, push, Zenodo upload or publication was performed.
