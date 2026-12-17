# Phase 3 report 05 — Tolman collapse and matching feasibility

**Decision for this phase:** do not begin full Tolman implementation.
**Feasibility classification:** staged homogeneous specialization is feasible;
the general radial Einstein–Cartan problem and a collapse-to-exterior match
remain specification-blocked.

## 1. What the collapse source supplies

Popławski (2021), arXiv `2008.02136v2`, starts with the Tolman metric

```text
ds^2 = exp(nu)c^2 dTau^2
       - exp(lambda)dR^2
       - exp(mu)dOmega^2.
```

For homogeneous pressure, the source sets a synchronous comoving gauge and
defines `r=exp(mu/2)`:

```text
ds^2 = c^2 dTau^2 - exp(lambda)dR^2 - r^2 dOmega^2.
```

Its equations (7)–(14) provide a radial/time system, the first integral

```text
exp(lambda) = r'^2/(1+f(R)),
```

and the mass-type relation

```text
rdot^2 = f(R) + (kappa/r)*integral_0^R(rho_eff*r^2*r' dR).
```

For the homogeneous ansatz

```text
f(R) = -sin^2(R),
r(Tau,R) = a(Tau)*sin(R),
```

the source obtains `a^3*T^3=constant` without particle production and the
closed reduced equation in its equations (29)–(30). This is a useful
paper-faithful test target, but it is not the general Tolman solution.

## 2. Three different implementation scopes

| Scope | Content | Phase 3 status |
|---|---|---|
| Existing v1 reduced ODE | One homogeneous scale factor and diagnostics | already preserved and independently reproduced |
| Homogeneous Tolman specialization | Keep `R`, `r=a*sin(R)`, `lambda=2*log(a)`, finite surface, mass and horizon diagnostics | feasible next research stage, not approved for production |
| General inhomogeneous EC collapse | Evolve radial profiles and arbitrary functions with center/surface data | a larger initial-boundary-value problem; not a small extension of `FLRWModel` |

The second row could be implemented as a research prototype after its
equation convention and boundary specification are approved. The third row
requires a separate numerical design.

## 3. Required interior checks

Any future Tolman prototype must pass all of the following before a bounce is
called a collapse result:

1. **Center regularity:** `r=0` at the center, finite density, finite
   curvature invariants, and no conical defect.
2. **Radial gauge:** `r'>0` where the coordinate chart requires it and
   `1+f(R)>0`.
3. **Thermodynamic positivity:** raw `rho` and temperature remain in their
   stated domain; negative `rho_eff` is labelled as an effective correction,
   not a negative raw matter density.
4. **Constraints:** Hamiltonian/Einstein residuals, conservation, and the
   `G^0_1=0` condition converge with radial and temporal resolution.
5. **Limits:** zero-spin/GR, pressureless dust, and the closed-FLRW
   specialization reproduce independent reference solutions.
6. **Surface:** the chosen `R=R0` surface remains regular, and its causal
   character is tracked.
7. **Horizons:** apparent, trapped, and global event horizons are not
   conflated.
8. **Shear:** any anisotropic contribution is included in the source and
   compared against the torsion correction at the same order.

The source itself notes that a more realistic collapse can be inhomogeneous
and rotating; that observation is a limitation, not an implementation
shortcut.

## 4. Matching obstruction

A black-hole-origin claim needs more than an interior turning point. Let
`Sigma` be the proposed boundary between the fluid interior and an exterior.
For a no-shell metric match, the induced metric and extrinsic curvature must
obey the appropriate Darmois conditions:

```text
[h_ab]_Sigma = 0,
[K_ab]_Sigma = 0.
```

If a thin shell is allowed, its surface stress tensor must be specified by
the corresponding jump equation rather than omitted.

In Einstein–Cartan theory the torsion/spin current must be treated at the
same boundary. Eliminating torsion in the bulk does not by itself establish
that the spin current, contortion, or distributional terms have an allowed
jump. A Riemannian Israel calculation copied from GR is therefore
insufficient until the Riemann–Cartan boundary prescription is stated.

The collapse paper supplies a mass integral and an event-horizon criterion
for the homogeneous construction. Those relations do not constitute a
complete boundary derivation to a Schwarzschild exterior. In particular:

* a relativistic homogeneous pressure is generally nonzero at a finite
  surface;
* the effective pressure can differ from raw pressure, but no source-backed
  vanishing-flux condition for the chosen finite surface was established;
* a global event horizon cannot be diagnosed from one local interior
  trajectory;
* the post-bounce continuation must be checked for distributional curvature
  or an untracked surface source.

## 5. Candidate future formulations

No formulation is selected automatically. A future specification could choose
one of:

1. a matter profile whose required boundary pressure/flux vanishes;
2. a finite transition layer or explicitly modelled thin shell;
3. a nonvacuum, radiating, or otherwise specified exterior;
4. an interior-only study that treats the exterior mass/horizon as an
   external background and makes no matching claim.

Each option has different equations and validation obligations.

## 6. Recommended staged gate

Before code is added:

1. choose the random-spin-fluid or Dirac matter reduction;
2. write the action/thermodynamic closure and define `n_f`;
3. state metric signature, radial gauge, surface world tube, and exterior;
4. derive the first and second fundamental forms;
5. specify torsion/spin boundary conditions and whether a shell is allowed;
6. define horizon diagnostics;
7. require GR dust and homogeneous closed-FLRW limits;
8. preregister radial/time convergence and failure classification.

Until these items are approved, the correct status is
**INCONCLUSIVE / NOT IMPLEMENTED**, not a favorable matching result.
