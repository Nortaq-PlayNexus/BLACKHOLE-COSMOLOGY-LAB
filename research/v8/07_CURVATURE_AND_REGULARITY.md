# Phase 8 — curvature and regularity

## 1. Initial center conditions

For a smooth center in the spherical chart:

```text
R=R1(t)*r+R3(t)*r^3+O(r^5),
A=A0(t)+A2(t)*r^2+O(r^4),
N=N0(t)+N2(t)*r^2+O(r^4),
U=1+O(r^2)
```

after radial normalization. Smooth scalar matter fields are even in `r`.
A regular radial heat flux is `Q=O(r)`. A regular anisotropic stress obeys
`p_r-p_t=O(r^2)` or the equivalent Cartesian smoothness condition.

The Phase 8 symbolic audit verifies these orders. It does not evolve them.

## 2. Curvature scope

The general Einstein equations contain second-time derivatives through
`D_t(H_r)` and `D_t(H_perp)`. Without a time-dependent metric solution, Phase 8
cannot produce a four-dimensional Ricci scalar, Kretschmann scalar, or full
Riemann–Cartan invariant history.

The intrinsic three-curvature of a Phase 5 initial areal slice is a valid
initial-data diagnostic. It is not a substitute for a spacetime curvature
history.

## 3. Regularity conclusion

The following are supported:

* regular center parity conditions can be stated;
* the Phase 5 initial-data construction can be checked under its assumptions;
* finite initial-slice diagnostics are not automatically singularities.

The following remain unresolved:

* center regularity during collapse;
* curvature at a putative turning point;
* torsion/contortion invariants;
* regularity after any post-turning-point continuation;
* whether a chart failure is coordinate or physical.

No singularity-avoidance claim is made.
