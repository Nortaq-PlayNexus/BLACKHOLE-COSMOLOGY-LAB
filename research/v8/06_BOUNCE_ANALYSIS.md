# Phase 8 — bounce analysis

## 1. Operational definition

A genuine dynamical bounce would require, at minimum:

1. a continuum solution of the selected inhomogeneous equations;
2. a collapsing-to-expanding sign change in a physical expansion scalar;
3. a local minimum of areal radius or volume where appropriate;
4. finite and independently defined curvature invariants;
5. bounded constraint and conservation residuals;
6. center and boundary regularity;
7. survival under radial and temporal refinement;
8. an explicit statement of whether the event is trapped, marginal, or
   untrapped.

A finite sampled radius, a scale-factor floor, or a solver status code is not
enough.

## 2. No Phase 8 inhomogeneous bounce

No inhomogeneous evolution was authorized or run. Therefore:

```text
inhomogeneous collapse: NOT DEMONSTRATED
inhomogeneous bounce:   NOT DEMONSTRATED
post-bounce branch:     NOT AVAILABLE
```

The Phase 4 homogeneous turning point remains conditional on that phase’s
closed FLRW ODE and is not transferred to Phase 8.

## 3. Analytical causal-domain obstruction

The reduced matter symbol gives

```text
c_spin^2 =
  [w*(1+w)*rho-2*q] / [(1+w)*rho-2*q].
```

For the standard causal matter domain used by Phase 7,

```text
W=(1+w)*rho-2*q != 0,
0 <= c_spin^2 <= 1,
```

a sufficient bound for `0<=w<=1`, `rho>0`, and `W>0` is

```text
q <= w*(1+w)*rho/2.
```

At a homogeneous turning point, the reduced acceleration equation gives

```text
ddot(a)/a
  = -kappa/6 * [(1+3*w)*rho - 4*q].
```

A positive-acceleration spin-supported turn therefore requires

```text
q > (1+3*w)*rho/4.
```

The difference between the bounce threshold and the sufficient sound-speed
bound is

```text
(1+3*w)/4 - w*(1+w)/2
  = (1+w-2*w^2)/4
  = (1-w)*(1+2*w)/4.
```

It is strictly positive for `0<=w<1`. For the Phase 4 radiation reference
`w=1/3`:

```text
causal sound-speed bound: q <= 2*rho/9,
bounce threshold:         q > rho/2.
```

Thus the baseline barotropic reduced model leaves its standard causal
matter-domain bound before reaching a spin-supported bounce. This is an
analytical warning against interpreting the homogeneous turning point as a
validated causal inhomogeneous bounce. It is not a theorem about every
alternative thermodynamic closure; changing the closure requires a new
principal-symbol derivation.

## 4. Classification

The correct Phase 8 classification is `NO_BOUNCE_ESTABLISHED`, not
`BOUNCE_CONFIRMED` and not `SINGULARITY_AVOIDED`.
