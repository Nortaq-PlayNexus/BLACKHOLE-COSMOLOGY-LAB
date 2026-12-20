# Phase 15 research note: spin-averaging closure and the causal-bounce exclusion

## Status: DERIVATION in a reduced model

## Setup

```text
p = w*rho
q = alpha*n^s       (power-law spin average)
D_t n + n*Theta = 0
D_t rho + (rho+p)*Theta = 0
rho_eff = rho-q,  p_eff = p-q
W = rho_eff+p_eff = (1+w)*rho-2*q.
```

The principal matter symbol gives

```text
c_s^2 = [w*(1+w)*rho - s*q]/W.
```

## Lemma 1: effective continuity fixes s=2

```text
D_t(rho-q) + (rho+p-2*q)*Theta
  = [n*q'(n)-2*q]*Theta
  = (s-2)*q*Theta.
```

For `q!=0` and `Theta!=0`, the declared effective conservation law is an identity iff `s=2`. Other powers require an additional source and are not the same model.

## Lemma 2: s=2 acoustic domain

For `0<=w<=1`, `rho>0`, `q>=0`, `W>0`:

```text
0 <= c_s^2 <= 1
  <=> q <= w*(1+w)*rho/2
  <=> x <= w*(1+w)/2,   x=q/rho.
```

## Theorem: no causal accelerating homogeneous turning point

At a turning point the acceleration is

```text
a_ddot/a = -(kappa/6)*[(1+3w)*rho - 4*q].
```

Positive acceleration requires

```text
x > (1+3w)/4.
```

The gap is

```text
(1+3w)/4 - w*(1+w)/2
  = (1-w)*(1+2w)/4 > 0      for 0<=w<1.
```

Therefore the causal and accelerating sets are disjoint. Since the sets are disjoint pointwise, no curvature choice (`x=1` flat, `0<x<1` closed, `x>1` open at a turn) can create an intersection.

At `w=1` the thresholds meet at `x=1`, where `W=0` and the acoustic speed is undefined. It is a degenerate boundary, not a regular bounce.

## Corollary: general s

For general `s` the gap is

```text
(1+3w)/4 - w*(1+w)/s.
```

It changes sign at

```text
s = 4*w*(1+w)/(1+3w).
```

An overlap could exist for sufficiently small `s`, but `s!=2` violates the effective continuity of Lemma 1. Such models are separate closures with an extra source, not the declared conserved Weyssenhoff model.

## Normalization

For `x=q/rho` and `q=R*q0`, the variable is `x=R*x0`. Both thresholds divide by `R`:

```text
x0 <= w(1+w)/(2R)
x0 >  (1+3w)/(4R).
```

The gap is `(1-w)(1+2w)/(4R)`. For `R>0` the sign and ordering are invariant; the numerical bounds and the bounce scale are not. This is a coefficient rescaling in the same variable, not a proof that differently normalized spin tensors are physically equivalent.

## Limitations

This is the reduced isotropic effective-fluid model. It assumes `p=w*rho`, a power-law spin average, number conservation and the isotropic matter block. It does not include the full spin-current tensor, anisotropic covariance, heat flux, boundary data or full Einstein-Cartan hyperbolicity.

## Result

Within the declared reduced family, the only power that satisfies effective continuity is `s=2`, and for `s=2` there is no homogeneous turning point that is both causal and accelerating for `0<=w<1`. This is a rigorous reduced-model exclusion, not a universal Einstein-Cartan no-go theorem.
