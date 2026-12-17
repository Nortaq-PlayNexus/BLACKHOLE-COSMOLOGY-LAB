# Phase 5 — center and boundary analysis

## 1. Center regularity

The initial gauge is `R=r`, so the center is the zero-area coordinate sphere
at `r=0`. Accepted profiles satisfy:

```text
V(0)=0,
rho_r(0)=0,
n_f,r(0)=0,
U(0)=1,
0<N(0)<infinity.
```

The intrinsic three-curvature is evaluated by its regular center limit rather
than by dividing by zero. For the homogeneous closed reference it is
`^(3)R=6` throughout the slice. The accepted central-density,
fermion-number, spin, pressure-gradient, and taper profiles remain finite.

`V5-EXP-008` and the first negative case in `V5-EXP-018` deliberately violate
the center conditions. They are classified `FAIL` with
`center_regularity_failed`. The result is not called a curvature singularity:
no four-dimensional curvature invariant is available in this no-evolution
prototype.

## 2. Initial lapse and pressure gradients

An inhomogeneous pressure profile cannot generally use `N=1` in a comoving
no-shift chart. The radial effective Euler equation determines the local
lapse gradient. `V5-EXP-007` produces a nonconstant lapse while its radial
momentum residual remains at roundoff.

This is a concrete obstruction to simply inserting a radial density profile
into the Phase 4 synchronous ODE.

## 3. Finite surface

The candidate surface is the comoving shell `r=r_surface`. A smooth taper
profile makes raw and effective pressure vanish at the sampled surface:

```text
V5-EXP-014/015: p_eff(r_surface) = 0
```

The homogeneous and enhanced profiles have nonzero surface pressure. This
makes a vacuum no-shell interpretation fail its familiar necessary local
pressure test, although the complete EC statement is more involved.

Even for the taper, the prototype has not calculated:

* the surface trajectory;
* the induced metric on both sides;
* the full second fundamental form;
* a contortion jump;
* a surface spin current;
* a shell stress tensor;
* a compatible exterior.

Thus the strongest surface result is
`PASS_WITH_LIMITATIONS` for the interior taper diagnostic and
`UNRESOLVED` for matching.

## 4. Coordinate versus physical failure

The code distinguishes:

* a nonpositive `U^2`, which is an areal-chart/initial-data failure;
* `chi=0`, which is a local marginal surface;
* negative null expansions, which are a trapped-surface diagnostic;
* divergence of a curvature invariant, which is not computed here;
* a global event horizon, which is not implemented.

No coordinate endpoint or numerical rejection is promoted to a physical
singularity.
