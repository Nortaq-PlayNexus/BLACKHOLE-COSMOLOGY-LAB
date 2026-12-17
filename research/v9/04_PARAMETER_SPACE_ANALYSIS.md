# Phase 9 — parameter-space analysis

## 1. Dimensionless ratio

Define

```text
x = q/rho = [kappa*(hbar*c)^2*n_f^2/32] / rho.
```

For the selected reduced model:

```text
W/rho = (1+w)-2*x
c_s^2 = [w*(1+w)-2*x] / [(1+w)-2*x].
```

The causal domain (`W>0`, `0<=c_s^2<=1`) for `0<=w<=1` is

```text
0 <= x <= w*(1+w)/2.
```

The positive-acceleration threshold is

```text
x > (1+3w)/4.
```

## 2. Radiation slice

For `w=1/3`:

```text
c_s^2 = (2-9x)/(6-9x)
W/rho = 4/3-2x.
```

| Range | `W` | `c_s^2` | Classification |
|---|---|---|---|
| `0<=x<2/9` | `>0` | `0<c_s^2<=1/3` | causal, hyperbolic |
| `x=2/9` | `>0` | `0` | marginal causal boundary |
| `2/9<x<1/2` | `>0` | `<0` | gradient instability; SEC still holds until `1/2` |
| `x=1/2` | `>0` | `-5/3` | positive-acceleration threshold; SEC boundary |
| `1/2<x<2/3` | `>0` | `<0` | gradient instability; SEC violated |
| `x=2/3` | `=0` | undefined | time matrix singular |
| `2/3<x<1` | `<0` | `>1` | ghost-like/acausal; WEC still holds |
| `x=1` | `<0` | `7/3` | flat turning point; WEC boundary |
| `x>1` | `<0` | `>1` | WEC violated |

The causal bound is `2/9`; the acceleration threshold is `1/2`.  The gap is
`5/18`.

## 3. General equation-of-state table

All values are for `x=q/rho`.

| `w` | Matter | Causal bound | Acceleration threshold | Gap | `c_s^2` at threshold |
|---:|---|---:|---:|---:|---:|
| `0` | dust | `0` | `1/4` | `1/4` | `-1` |
| `1/3` | radiation | `2/9` | `1/2` | `5/18` | `-5/3` |
| `1/2` | soft matter | `3/8` | `5/8` | `1/4` | `-2` |
| `2/3` | stiff-ish matter | `5/9` | `3/4` | `7/36` | `-7/3` |
| `1` | stiff matter | `1` | `1` | `0` | degenerate at `W=0` |

For `0<=w<1` the acceleration threshold is always above the causal bound.  At
`w=1` the curves meet at `x=1`, where `W=0`; this is not a regular acoustic
point.

## 4. The gap is exact

```text
(1+3w)/4 - w*(1+w)/2
  = (1-w)*(1+2w)/4.
```

On `0<=w<1`, both `1-w` and `1+2w` are positive, so the gap is strictly
positive.  The symbolic audit proves the strict-inequality solution set is
exactly `[0,1)`.

This is a mathematical exclusion, not a numerical failure.  It says the
selected model has no parameter point satisfying both conditions.

## 5. Contraction evolution

For the no-production closure:

```text
rho proportional to a^(-3*(1+w))
q   proportional to a^(-6)
x   proportional to a^(-3*(1-w)).
```

| `w` | Exponent of `x(a)` | During contraction `a` decreasing |
|---:|---:|---|
| `0` | `-3` | `x` increases |
| `1/3` | `-2` | `x` increases |
| `1/2` | `-3/2` | `x` increases |
| `2/3` | `-1` | `x` increases |
| `1` | `0` | `x` constant |

For `0<=w<1`, any trajectory beginning in the causal domain is driven toward
and through the causal boundary as it contracts.  It cannot reach the
positive-acceleration threshold while remaining in that domain.

## 6. Closed turning point

At `H=0` in a closed model, define

```text
y = rho_eff/rho = 3/(kappa*rho*a^2) = 1-x.
```

Causality requires `y>=1-w*(1+w)/2`; positive acceleration requires
`y<1-(1+3w)/4`.  The ranges are separated by the same positive gap for
`0<=w<1`.

| `w` | Causal `y` lower bound | Bounce `y` upper bound | Overlap |
|---:|---:|---:|---|
| `0` | `1` | `3/4` | none |
| `1/3` | `7/9` | `1/2` | none |
| `1/2` | `5/8` | `3/8` | none |
| `2/3` | `4/9` | `1/4` | none |
| `1` | `0` | `0` | only the degenerate boundary |

Closed curvature therefore does not remove the incompatibility.

## 7. Parameter-space diagram

The engine writes:

* `artifacts/parameter_space.json` — a compact region map, representative
  rows, tables and region counts;
* `artifacts/parameter_space.svg` — a self-contained two-panel diagram.

The upper panel plots `w` against `x`.  The green curve is the causal bound;
the red curve is the positive-acceleration threshold; the shaded region is the
gap.  The lower panel is the radiation slice, with the causal region, the
gradient-instability region, the bounce region, the `W<0` region and the
WEC-violation region marked separately.

## 8. Boundary meanings

| Boundary | Meaning |
|---|---|
| `x=w*(1+w)/2` | `c_s^2=0`; causal boundary |
| `x=(1+w)/2` | `W=0`; principal symbol degenerate |
| `x=(1+3w)/4` | `rho_eff+3p_eff=0`; SEC boundary and positive-acceleration threshold |
| `x=1` | `rho_eff=0`; WEC boundary and flat turning point |

These four boundaries are distinct for `0<=w<1`.  Confusing them would merge a
hyperbolicity statement, a degeneracy, an energy-condition statement and a
turning point.

## 9. Limitations

The parameter space is two-dimensional and homogeneous.  It assumes the
selected `q=alpha*n_f^2` closure and a constant `w` at the comparison point.
It does not include:

* derivative spin stress;
* heat flux or anisotropic stress;
* a time-varying equation of state;
* inhomogeneous expansion scalars;
* a full Einstein–Cartan principal symbol.

These omissions are reasons to qualify the result, not reasons to fill the
gap with an unstated model.

## 10. Result

> For every `0<=w<1`, the causal interval and the positive-acceleration
> interval are disjoint.  For radiation they are `[0,2/9]` and `(1/2,infinity)`.
> During contraction `x` increases for `w<1`, so the selected homogeneous
> trajectory must leave the causal domain before reaching the bounce
> threshold.  Closed curvature does not change this conclusion.
