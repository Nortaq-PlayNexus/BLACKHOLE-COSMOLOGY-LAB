# Causal-domain intersection

## Sets

```text
C = {x: W>0 and 0<=c_s^2<=1}
  = {x: x<=w(1+w)/2}       for 0<=w<=1

A = {x: a_ddot>0 at a turn}
  = {x: x>(1+3w)/4}

T = {x: x is realized at H=0}
  = {1}                  flat
  = (0,1)                closed
  = (1,infinity)         open.
```

## Result

```text
C intersect A = empty        for 0<=w<1
C intersect A intersect T = empty for every curvature and 0<=w<1.
```

The second line follows from the first and does not require a separate curvature calculation.

## Distinctions

| Notion | Condition | What it means |
|---|---|---|
| Energy conditions | WEC/NEC/SEC/DEC | source diagnostics, not characteristic speeds |
| Hyperbolicity | `W>0`, `c_s^2>0` | real acoustic speeds |
| Subluminality | `c_s^2<=1` | characteristics inside the null cone |
| Causal matter block | both above | reduced propagation domain |
| Acceleration | `x>(1+3w)/4` | necessary for a turn |
| Bounce | `H=0`, `a_ddot>0`, regular continuation | not established |

## Why the gap is not an energy-condition statement

At `x=w(1+w)/2` all standard energy conditions hold for `0<=w<1`. At `x=(1+3w)/4` only the SEC is saturated; the NEC and WEC still hold for `w<1`. The obstruction is the sign of `c_s^2`.

## Normalization

A positive rescaling `q -> R*q` multiplies both thresholds by `1/R`; the gap scales by `1/R` and remains positive. The intersection stays empty. Numerical locations scale as `sqrt(R)` for the flat bounce.

## Scope

The result is restricted to the declared reduced isotropic effective-fluid model with `p=w*rho`, `q=alpha*n_f^2`, number conservation and the Phase 7 ensemble reduction. It is not a general Einstein–Cartan no-go theorem.
