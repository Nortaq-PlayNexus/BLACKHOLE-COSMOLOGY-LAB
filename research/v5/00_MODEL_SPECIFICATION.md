# Phase 5 — inhomogeneous Einstein–Cartan collapse specification

**Status:** specification gate passed for an initial-data/diagnostics prototype;
full radial evolution is explicitly blocked pending a covariant matter and
boundary closure.

**Model ID:** `V5-INHOMOGENEOUS-EC-INITIAL-DATA-1`

**Starting point:** Phase 4 commit `17b3f07dc01b28eeddac3411f0e9c2b2e99b042f`

## 1. Mission and evidence boundary

This phase tests which mathematical ingredients are required before a
radially inhomogeneous Einstein–Cartan collapse calculation can be claimed.
The goal is not to manufacture a bounce. A constraint failure, a matter
closure failure, or an unresolved match is a valid result.

Phase 5 does **not** replace the production engine and does not modify Phases
2–4. It investigates the candidate spherically symmetric metric

```text
ds^2 = N(t,r)^2 c^2 dt^2
     - A(t,r)^2 dr^2
     - R(t,r)^2 dOmega^2
```

with signature `(+---)`. The general metric is an ansatz, not a solution.
The isolated implementation constructs regular finite radial initial slices,
solves their Hamiltonian constraint for the radial metric coefficient, audits
the momentum and matter constraints, and evaluates local causal diagnostics.
It does not evolve those slices in time.

## 2. Coordinate and unit specification

Coordinates are `(t,r,theta,phi)`. `t` is a coordinate-time label, `r` is a
radial label, and `R(t,r)` is the areal radius. `N` is the lapse and `A` is
the radial metric function. There is no radial shift in the candidate
comoving ansatz.

The implementation uses normalized geometrized units `G=c=hbar=1` for
demonstrations and states this in every artifact. No normalized number
density, radius, mass, or time is assigned SI or astrophysical meaning.
The covariant equations retain `c` in the specification only to identify the
unit convention.

The numerical initial-data gauge is local and slice-specific:

```text
R(t0,r) = r,       0 <= r <= r_surface.
```

This is an areal-radius gauge on the initial slice, not a claim that one
global coordinate chart remains areal, comoving, and regular through a
collapse, trapped region, or bounce.

## 3. Matter convention

The only selected convention is the Phase 3 random-spin/Weyssenhoff branch:

```text
rho_eff = rho - q
p_eff   = p   - q
q       = kappa*(hbar*c)^2*n_f^2/32
```

The alternative minimally coupled Dirac-spinor branch
`p_eff=p+q` with its distinct coefficient is not used. It cannot be inserted
while retaining the random-spin component laws.

For the reduced prototype, a **local isotropic-average closure** is declared:

1. the raw matter is a perfect fluid with `p=w*rho`;
2. the Weyssenhoff spin tensor obeys a Frenkel-type condition;
3. the local orientation average is unpolarized and isotropic;
4. the linear spin-derivative term averages to zero;
5. the scalar number density is comoving and conserved;
6. the resulting effective source has `p_r_eff=p_t_eff=p_eff` and no heat
   flux.

These are additional closure assumptions, not a derivation of every
inhomogeneous Weyssenhoff state. If any of them is invalid, the prototype
must be classified `UNRESOLVED` rather than silently adding anisotropy or
heat flux.

## 4. Field equations and reduced initial-data equations

After algebraic torsion elimination, the Levi–Civita metric equations are
represented as

```text
G^mu_nu[LC] = kappa*T^mu_nu_eff
```

for the explicitly declared effective source. The full covariant
Einstein–Cartan origin, spin tensor, averaging assumptions, and their
limitations are documented in `01_COVARIANT_EQUATIONS.md` and
`02_SPIN_FLUID_DERIVATION.md`.

For the diagonal no-flux source:

```text
T^mu_nu_eff = diag(rho_eff, -p_r_eff, -p_t_eff, -p_t_eff).
```

On the initial areal slice define

```text
U       = R_r/A,
V       = R_t/N,
H_r     = A_t/(N*A),
H_perp  = R_t/(N*R),
```

and set `R=r`, `V=V(r)` there. The mixed radial-temporal constraint gives
`H_r=V_r` on that slice. The Hamiltonian constraint becomes

```text
(1-U^2)/r^2 - 2*U*U_r/r
    + H_perp^2 + 2*H_r*H_perp
  = kappa*rho_eff.
```

Equivalently, with `z=U^2`:

```text
(r*z)_r = 1 + r^2*(H_perp^2 + 2*H_r*H_perp - kappa*rho_eff).
```

The engine integrates this radial constraint from the regular center and
rejects a slice if `z` is nonpositive, nonfinite, or fails the residual
tolerance. It never repairs a user-supplied inconsistent state.

For an isotropic effective source, radial momentum conservation determines
the initial lapse gradient:

```text
a_r := N_r/(A*N)
    = - D_r(p_eff)/(rho_eff + p_eff),
```

where `D_r=A^(-1)*partial_r`. A vanishing or sign-invalid denominator is a
declared closure failure, not a numerical singularity to be crossed.

## 5. Initial profiles

The runner includes documented normalized profiles:

* homogeneous closed-FLRW reference;
* smooth central density enhancement;
* smooth fermion-number enhancement;
* smooth spin-correction enhancement;
* collapse-velocity sensitivity;
* radial pressure-gradient sensitivity;
* smooth finite-surface taper;
* deliberately invalid center and constraint cases.

All accepted profiles are finite and have even central expansions. Profiles
are not selected by searching for a bounce. The suite includes model-domain
failures, constraint rejection, pressure-gradient closure failure, and
nontrapped cases.

## 6. Geometry diagnostics

The prototype calculates only quantities supported by the declared slice:

* areal radius and proper radial distance;
* `U=R_r/A` and the radial metric coefficient;
* Misner–Sharp mass
  `1-2*m_MS/R = -g^ab*R_a*R_b`;
* fluid expansion and shear from the initial extrinsic curvature;
* both future radial null expansions;
* trapped and anti-trapped flags;
* the local apparent-horizon indicator
  `chi=-g^ab*R_a*R_b`;
* the intrinsic three-curvature of the initial slice.

Four-dimensional Ricci and Kretschmann scalars require the missing second
time derivatives/evolution equations and are therefore `NOT IMPLEMENTED` in
the Phase 5 engine. A coordinate failure of the areal chart, a marginal
surface, and a curvature singularity are kept as separate classifications.

An event horizon is not a local slice diagnostic. It requires a global causal
completion and is always `NOT IMPLEMENTED` in this phase.

## 7. Surface and exterior policy

The candidate surface is the comoving world tube `r=r_surface`. A smooth
matter taper can test the necessary local condition that the normal pressure
approaches zero. It cannot establish a Darmois or Riemann–Cartan match.

The induced metric, extrinsic curvature, contortion/torsion jump, surface
stress tensor, spin current, and exterior world tube must be specified
together. The prototype assumes no exterior and does not call a
Schwarzschild candidate a match. Surface results are consequently one of:

```text
PASS_WITH_LIMITATIONS  # local interior/taper condition only
UNRESOLVED              # complete EC match not established
FAIL                    # a necessary local condition is violated
```

The literature alternatives and their assumptions are recorded in
`04_BOUNDARY_AND_MATCHING_SPECIFICATION.md`.

## 8. Numerical domain and status vocabulary

The domain is a finite radial grid `0<=r<=r_surface` on one initial slice.
The method is deterministic cumulative quadrature plus finite-difference
diagnostics. Grid convergence is meaningful for the radial constraints.
Time-step convergence and temporal evolution convergence are not meaningful
because no time integrator is claimed; those tests return `UNRESOLVED`.

The allowed scientific classifications are `PASS`, `PASS_WITH_LIMITATIONS`,
`FAIL`, `UNRESOLVED`, `NOT_IMPLEMENTED`, and `OUTSIDE_MODEL_DOMAIN`.

## 9. Explicit unresolved equations

The following are not supplied by this specification and are not coded as if
they were known:

* an action-level inhomogeneous Weyssenhoff equation of state and spin
  ensemble;
* the full spin-current transport equation, including orientation
  correlations;
* possible heat flux and anisotropic effective stress;
* the complete coupled radial evolution system through a trapped region;
* a constraint-preserving hyperbolic/DAE formulation;
* a finite-surface spin-current and contortion boundary condition;
* an exterior and a global causal completion;
* four-dimensional curvature diagnostics during evolution.

The strongest allowed Phase 5 result is therefore a validated statement
about regular constraint-consistent initial slices and local geometry, not a
validated inhomogeneous bounce or black-hole solution.
