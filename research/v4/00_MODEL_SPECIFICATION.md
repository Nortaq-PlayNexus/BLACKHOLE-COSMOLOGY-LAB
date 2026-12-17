# Phase 4 — homogeneous Tolman–Einstein–Cartan model specification

**Status:** locked provisional research specification
**Model ID:** `V4-HOMOGENEOUS-EC-RSF-1`
**Branch:** `research/v4-homogeneous-tolman-prototype`

## 1. Scope and scientific status

This phase studies the homogeneous specialization of the Tolman
construction using the random-spin/Weyssenhoff fluid convention selected and
audited in Phase 3. It is an isolated research prototype, not a production
physics replacement.

The implemented geometry is a closed FLRW interior written in Tolman
comoving coordinates. It is **not** a general inhomogeneous Tolman solution,
not a rotating collapse, and not a matched black-hole spacetime. A numerical
turning point is reported only as a property of this reduced model.

The model deliberately keeps the unresolved exterior, thin-shell, and
Riemann–Cartan junction problem outside its domain.

## 2. Coordinates, metric, and conventions

The metric signature is `(+---)`. Coordinates are:

* `tau` — comoving proper time, with metric term `c^2 d tau^2`;
* `R` — dimensionless comoving radial coordinate;
* `theta`, `phi` — standard spherical angles;
* `a(tau)` — scale factor, with dimensions of length in geometrized
  notation;
* `r(tau,R)` — physical areal radius, not a comoving coordinate.

The exact interior metric is

```text
ds^2 = c^2 d tau^2
       - a(tau)^2 [ dR^2 + sin(R)^2
                    (dtheta^2 + sin(theta)^2 dphi^2) ].
```

The Tolman variables are related by

```text
nu = 0
mu = 2*log(a*sin(R))
lambda = 2*log(a)
r(tau,R) = a(tau)*sin(R)
f(R) = -sin(R)^2.
```

The finite radial patch is

```text
0 <= R <= R_surface < pi/2.
```

The strict upper bound keeps `r_R=a*cos(R)>0` and the Tolman condition
`1+f(R)=cos(R)^2>0`. The complete 3-sphere requires a second coordinate
patch at the antipode and is not represented by one finite Tolman radial
chart.

## 3. Units and derivative convention

The source writes a dot for differentiation with respect to the geometrized
proper-time coordinate `x = c*tau`. The engine uses the same convention:

```text
dot(a) = d a / d x
H_x = dot(a)/a.
```

Thus `a`, `x`, and the radial proper distance are measured in one arbitrary
geometrized length unit. The code default is `G=c=hbar=1`, `kappa=8*pi`,
and the numerical length unit is set to one. The numbers are demonstration
parameters and are not SI or astrophysical calibration.

If derivatives with respect to physical proper time `tau` are desired,

```text
d a/d tau = c*dot(a)
H_tau = c*H_x.
```

The source density is an energy-density-like quantity `rho` such that
`kappa*rho` has dimensions of inverse length squared. The implementation
stores the geometrized numerical values and never silently converts them to
SI.

## 4. Matter convention

Only the Phase 3 random-spin/Weyssenhoff fluid branch is used:

```text
rho_eff = rho - q
p_eff   = p   - q
q       = alpha_spin*n_f^2
alpha_spin = kappa*(hbar*c)^2/32.
```

The raw equation of state is radiation:

```text
p = rho/3.
```

The closure used in this homogeneous prototype is separately conserved raw
radiation and fermion number:

```text
rho(a) = rho_ref*(a/a_ref)^(-4)
n_f(a) = n_ref*(a/a_ref)^(-3)
q(a)   = alpha_spin*n_f(a)^2
       = q_ref*(a/a_ref)^(-6).
```

This is a declared closure, not a general Tolman theorem. No particle
production, temperature evolution, shear, anisotropy, or Dirac-spinor
pressure convention is implemented.

## 5. Einstein–Cartan equations and homogeneous reduction

The Cartan equation is algebraic in torsion. After selecting the
random-spin-fluid average and eliminating torsion, the metric equations use
the Levi–Civita Einstein tensor and the effective source:

```text
G^mu_nu = kappa*T^mu_nu(effective),
T^mu_nu(effective) = diag(rho_eff, -p_eff, -p_eff, -p_eff).
```

For `k=+1`, the independent homogeneous equations are

```text
dot(a)^2 + 1 = (kappa/3)*rho_eff*a^2                 [constraint]
ddot(a)/a = -(kappa/6)*(rho_eff + 3*p_eff)           [evolution]
dot(rho_eff) + 3*(dot(a)/a)*(rho_eff + p_eff) = 0   [conservation]
```

The numerical state is `(a, dot(a))`. The code integrates the evolution
equation and monitors, but does not project onto, the constraint.

With the selected closure:

```text
dot(rho_eff) + 3*H_x*(rho_eff+p_eff) = 0
```

holds symbolically. The closed constraint becomes

```text
dot(a)^2 = -1 + A/a^2 - B/a^4
A = (kappa/3)*rho_ref*a_ref^4
B = (kappa/3)*q_ref*a_ref^6.
```

For `B > 0` and `A^2 >= 4*B`, the formal turning points are

```text
a_turn,low^2  = (A - sqrt(A^2 - 4*B))/2
a_turn,high^2 = (A + sqrt(A^2 - 4*B))/2.
```

The lower point is a candidate bounce only after the numerical criteria in
the validation plan pass. `B=0` is the GR/radiation limit and has no finite
spin-supported lower turning point.

## 6. Initial conditions and rejection policy

An initial state supplies an explicit positive `a_initial` and explicit
`dot(a)_initial`. It is never silently replaced.

The constraint residual is

```text
C = dot(a)^2 + 1 - (kappa/3)*rho_eff(a)*a^2.
```

An initial state is accepted only when the configured absolute/relative
tolerance accepts `C`. A rejected state receives the classification
`INCONSISTENT_INITIAL_DATA` and is not integrated.

Documented valid construction modes are:

1. **Constraint-derived contraction:** choose `a_initial` and use the
   negative square root of the constraint, recording that the velocity was
   derived rather than repaired.
2. **Initial rest:** choose a turning-point density satisfying the constraint
   and set `dot(a)=0`.
3. **Explicit state:** supply both values and accept or reject them by the
   constraint audit.

The default experiments use initial rest at the upper turning point or a
constraint-derived contracting state. They include a zero-spin case that
reaches the model floor rather than being labelled a bounce.

## 7. Spatial domain, regularity, and surface

At fixed `tau`:

```text
proper_radial_distance(0,R) = a*R
areal_radius(tau,R) = a*sin(R)
g_RR = -a^2
3-curvature = 6/a^2
```

At the center:

```text
r(tau,0) = 0
partial_R r(tau,0) = a
r/(a*R) -> 1 as R -> 0.
```

These are coordinate regularity checks, not a proof of regularity of a
matched spacetime.

The prototype chooses a finite comoving surface `R=R_surface` with
`R_surface<pi/2`. It reports raw/effective density, raw/effective pressure,
spin density, areal radius, proper radius, and surface velocity there. The
homogeneous pressure is generally nonzero at the surface. No vacuum exterior
or shell is assumed, so finite-surface matching is reported as
`UNRESOLVED`, not passed.

## 8. Geometric and horizon diagnostics

For the closed interior, the Levi–Civita Misner–Sharp mass in geometrized
units is defined by

```text
1 - 2*m_MS/r = -g^ab*(partial_a r)*(partial_b r)
m_MS = r/2 * [1 + g^ab*(partial_a r)*(partial_b r)].
```

For this metric:

```text
g^ab*(partial_a r)*(partial_b r)
    = dot(a)^2*sin(R)^2 - cos(R)^2
2*m_MS/r = (1 + dot(a)^2)*sin(R)^2.
```

With future radial null directions proportional to
`partial_x +/- a^(-1)*partial_R`, the corresponding expansion signs are

```text
theta_out = 2*(dot(a)*sin(R) + cos(R))/r
theta_in  = 2*(dot(a)*sin(R) - cos(R))/r.
```

The prototype may therefore report local apparent-horizon and trapped-sphere
conditions in the restricted patch:

```text
apparent horizon: g^ab*(partial_a r)*(partial_b r) = 0
future trapped:   theta_out < 0 and theta_in < 0.
```

These are local diagnostics. An event horizon is global and requires a
specified exterior and causal completion; it is explicitly
`NOT IMPLEMENTED`.

Curvature diagnostics are Levi–Civita quantities only:

```text
R_LC = -6*(ddot(a)/a + (dot(a)^2 + 1)/a^2)
K_LC = 12*((ddot(a)/a)^2 + ((dot(a)^2 + 1)/a^2)^2).
```

The sign of `R_LC` follows the declared `(+---)` and Riemann convention.
Full Riemann–Cartan curvature/torsion invariants are not inferred from these
Levi–Civita scalars.

## 9. Numerical method

The isolated engine will use `scipy.integrate.solve_ivp` for `(a,dot(a))`
with configurable `DOP853`, `RK45`, and `Radau` methods, absolute and
relative tolerances, an explicit time interval, and terminal scale-factor
floor/domain events. It will record:

* constraint absolute and relative residuals;
* effective conservation residual;
* positivity/domain warnings;
* turning-point and bounce criteria;
* solver status and failure reason;
* deterministic parameter and artifact hashes.

No constraint projection or initial-condition repair is allowed.

## 10. Known assumptions

* homogeneous and isotropic closed interior;
* random-spin/Weyssenhoff effective source;
* radiation equation of state;
* conserved raw radiation and fermion number;
* no particle production;
* no shear or rotation;
* no cosmological constant in the baseline;
* Levi–Civita metric after algebraic torsion elimination;
* normalized geometrized numerical units;
* finite comoving surface used only as an interior diagnostic.

## 11. Known unresolved issues

* A finite homogeneous pressure surface has not been matched to an exterior.
* Riemann–Cartan junction and spin-current boundary conditions are not
  derived.
* A global event horizon is not available from the interior model.
* The source's more general inhomogeneous and rotating collapse is outside
  this phase.
* The macroscopic averaging/action-level status of the Weyssenhoff closure
  remains a modelling choice, as recorded in Phase 3.
* Full torsion curvature invariants and perturbations are not implemented.

## 12. Explicit exclusions

This phase does not claim or implement:

* a general Tolman solution;
* a Schwarzschild or other exterior;
* a Darmois/Israel or Einstein–Cartan junction;
* a black-hole-to-baby-universe transition;
* a global event horizon;
* particle production or inflation;
* observational predictions;
* a physical SI calibration;
* changes to `core/`, the v1 engine, or Phase 2/3 results.
