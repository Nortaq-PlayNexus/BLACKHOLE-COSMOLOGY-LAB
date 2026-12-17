# Phase 5 — gauge and coordinate analysis

## 1. Candidate chart

The candidate diagonal spherical chart is

```text
ds^2 = N(t,r)^2 dt^2 - A(t,r)^2 dr^2 - R(t,r)^2 dOmega^2.
```

It is a local comoving/no-shift chart. It is not assumed to cover the entire
collapse, a trapped region, a bounce, or an exterior.

The functions have distinct meanings:

* `N`: lapse; controls proper time of comoving observers;
* `A`: radial proper-distance coefficient on a constant-`t` slice;
* `R`: invariant areal radius, with sphere area `4*pi*R^2`;
* `r`: coordinate label, not automatically a physical radius.

## 2. Coordinate freedom

Residual reparameterizations `t -> t'(t)` and `r -> r'(r)` preserve the
diagonal comoving form when applied consistently. They change `N` and `A`
but not invariant statements. A general radial coordinate transformation
depending on time introduces a shift or changes the comoving interpretation.

The initial-data engine uses `R(t0,r)=r` only on one slice. This removes the
radial coordinate freedom there and makes the Hamiltonian constraint a
first-order equation for `U=1/A`. It is not a global gauge promise.

## 3. Synchronous gauge warning

Setting `N=1` makes the comoving worldlines geodesic in the radial direction.
The radial momentum equation for an isotropic effective source becomes

```text
D_r(p_eff)=0
```

in that gauge. Therefore an inhomogeneous pressure profile cannot generally
be combined with a synchronous comoving chart without violating the
momentum constraint. Phase 5 solves for a nontrivial lapse instead.

The homogeneous Phase 4 model is a special case: its pressure gradient is
zero and `N=1` is consistent.

## 4. Areal-radius chart and its failure modes

On the initial slice, `R=r` requires a monotone areal radius and

```text
U = R_r/A = 1/A > 0.
```

If the Hamiltonian solution gives `U^2<=0`, the requested areal chart has
failed. This may indicate incompatible initial data, a coordinate patch
boundary, or a constraint-domain failure. It is not by itself a physical
curvature singularity.

At the regular center, `R=0` is the usual spherical-coordinate degeneracy.
The invariant regularity conditions are finite positive `A` and `N`, `U->1`,
finite matter scalars, and even central expansions:

```text
rho_r(0)=n_r(0)=p_r(0)=V(0)=0,
V(r)=O(r).
```

The engine tests limits numerically and rejects profiles with a central cusp
or nonzero center velocity.

## 5. Local geometric classifications

Use

```text
chi = U^2 - V^2.
```

The classifications are separate:

* **coordinate-chart failure:** `U^2<=0` or a nonfinite gauge function;
* **marginal surface:** `chi=0`;
* **future trapped sphere:** `theta_out<0` and `theta_in<0`;
* **anti-trapped sphere:** both expansions positive;
* **curvature singularity:** requires a divergent invariant, not a coordinate
  value alone;
* **event horizon:** a global boundary of the causal past of future null
  infinity, not implemented from a local slice.

The code reports `chi`, both expansions, and the local flags without assigning
an event-horizon label.

## 6. Alternative coordinates

Useful future alternatives include:

* a fully comoving metric with `R(t,r)` evolved directly;
* polar-areal coordinates with a radial shift or noncomoving fluid;
* double-null coordinates for global null propagation;
* characteristic or horizon-penetrating coordinates near a trapped region.

None is selected for time evolution in Phase 5 because the matter closure,
surface conditions, and constraint-preserving PDE formulation are unresolved.
Selecting a chart merely because it makes the current diagnostics easy would
not solve those missing equations.
