# Bounce sensitivity to spin normalization

Let a corrected spin correction be

```text
q_R = R*q,   R>0.
```

Then

```text
x_R = q_R/rho = R*x.
```

## Causal bound

```text
x_R <= w*(1+w)/2
=> x <= w*(1+w)/(2*R).
```

## Acceleration threshold

```text
x_R > (1+3*w)/4
=> x > (1+3*w)/(4*R).
```

## Gap

```text
(1+3*w)/(4*R) - w*(1+w)/(2*R)
  = (1-w)*(1+2*w)/(4*R).
```

For any `R>0` and `0<=w<1` the gap remains strictly positive. **The no-overlap conclusion is independent of a positive spin normalization.** The numerical bounds `2/9` and `1/2` are not; they scale as `1/R`.

## Bounce scale

For a flat turn `x_R=1`, hence `x=1/R` and

```text
a_b = sqrt(q_ref/rho_ref) = sqrt(R*q_old/rho_ref)
    = sqrt(R)*a_b_old.
```

The bounce scale factor scales as `sqrt(R)`.

## Critical density

At the flat turn `rho=q_R=R*q_old`. The critical density expressed through the spin correction scales as `R`. The ratio `q/rho=1` at the turn does not.

## Acceleration at the flat turn

```text
rho_eff=0
p_eff=(w-1)*rho
a_ddot/a=-(kappa/6)*(3*p_eff)
       = kappa*rho*(1-w)/2.
```

It is independent of `R` at the flat turn, although the turn occurs at a different scale factor.

## Stability domain

The boundaries `x_R=w(1+w)/2`, `x_R=(1+w)/2` and `x_R=(1+3w)/4` all scale as `1/R`. Their ordering and ratios are unchanged for `R>0`.

## Gate G

**PASS for the scaling family.** Every positive normalization preserves the qualitative no-overlap result. The exact `R` is unresolved, so the numerical bounce location remains normalization-dependent.

The existing bounce mechanism does **not** survive as a causal bounce. Its causal incompatibility is normalization-independent; its numerical location is not.
