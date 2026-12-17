# Phase 6 — initial-value formulation and well-posedness

## 1. Question

The question is not whether one can discretize the Phase 5 radial formulas.
The question is whether those formulas, with a defensible Weyssenhoff matter
sector, determine a unique future state from admissible initial data.

## 2. Geometric variables

For a general spherical metric one may use

```text
ds^2 = N(t,r)^2 dt^2
     - A(t,r)^2 (dr + beta(t,r) dt)^2
     - R(t,r)^2 dOmega^2.
```

The shift is included here because a fixed comoving/no-shift areal gauge need
not remain regular through a trapped region. A 3+1 description contains,
schematically:

* two independent spherical spatial-metric functions;
* two independent spherical extrinsic-curvature functions;
* lapse and radial shift gauge variables;
* Hamiltonian and radial momentum constraints.

The Phase 5 metric `N,A,R` with zero shift is a valid initial-slice
representation, not a demonstrated global evolution gauge.

## 3. Matter variables

An exact Weyssenhoff description additionally contains:

* fluid four-velocity subject to normalization;
* raw energy density and pressure/thermodynamic variables;
* number density or particle current;
* an antisymmetric spatial spin tensor, with three local rest-frame
  components before symmetry/averaging;
* spin second moments if a random ensemble is used;
* possible radial heat flux and radial/tangential effective stresses;
* boundary flux or surface-spin data.

The Frenkel condition removes components; it does not remove spin transport.
The Cartan equation removes torsion algebraically in minimal ECSK; it does not
remove these matter variables.

## 4. Equation inventory

The machine-readable inventory is
`artifacts/equation_inventory.json`. Its principal rows are:

| Sector | Available equations | Missing decision |
|---|---|---|
| Cartan/torsion | algebraic Cartan equation | established for minimal ECSK |
| Metric | Einstein equations after torsion elimination | established geometrically |
| Geometry constraints | Hamiltonian and momentum | established on Phase 5 slice |
| Raw fluid | number and energy identities | conditional on no flux/EOS |
| Spin | tensor transport equation | not reduced to C1 |
| Effective stress | derivative spin term | not reduced to `p_r=p_t`, `q_r=0` |
| Boundary | metric plus Riemann–Cartan junction data | not selected |
| Principal symbol | coupled matter/geometry characteristics | not calculated |

This is a closure deficit, not merely an omitted numerical feature.

## 5. Well-posedness evidence and limitation

Luz & Mena, arXiv:2505.22590v1, Sections 4–5, establish a geometric
Einstein–Cartan Cauchy result in a generalized harmonic gauge for sufficiently
regular matter prescribed ab initio. Their result is important evidence that
the geometric EC Cauchy problem can be analyzed.

It does not supply:

* the Phase 6 random-spin/Weyssenhoff constitutive law;
* preservation of the Phase 5 C1 ensemble;
* characteristic speeds of the selected radial matter system;
* a finite-surface spin-flux condition;
* a numerically suitable radial reduction.

The source itself describes a non-strictly hyperbolic/Leray–Ohya geometric
system. Phase 6 does not claim a stronger numerical hyperbolicity result.

## 6. Characteristic analysis

No closed principal symbol can be formed until `p_r`, `p_t`, heat flux, spin
transport, and thermodynamic variables are fixed together. In particular,
the Phase 5 lapse relation becomes singular when
`rho_eff+p_eff` vanishes while a pressure gradient remains. That is a
closure/gauge boundary, not a condition that can be crossed by numerical
clipping.

Therefore:

* characteristic speeds: **UNRESOLVED**;
* strong/symmetric hyperbolicity of the selected radial system:
  **UNRESOLVED**;
* constraint-preserving evolution: **UNRESOLVED**;
* unique future state for the selected model: **UNRESOLVED**.

## 7. Center and outer boundary

The Phase 5 initial center conditions remain necessary:

```text
R=0, R_r/A -> 1, V=O(r),
rho_r=0, n_f,r=0,
finite lapse and curvature limits.
```

An evolving center additionally requires regular spin moments and regular
time derivatives. The outer boundary requires one of:

1. a complete Riemann–Cartan no-shell match;
2. an explicitly solved shell with surface spin;
3. a specified nonvacuum/radiating exterior;
4. an interior-only boundary with no global horizon claim.

None is selected in Phase 6.

The Phase 5 literature audit inspected Arkuszewski, Kopczyński &
Ponomariev (1975, DOI `10.1007/BF01629248`), Bressange (2000, DOI
`10.1088/0264-9381/17/13/304`), and Khakshournia & Mansouri
(arXiv:2006.04044v1). These sources use different assumptions about
distributional torsion, tangential torsion, shell stress, and surface spin.
They are recorded in `artifacts/source_register.json`, but no one prescription
is adopted as a hidden boundary condition.

## 8. Mandatory decision

The selected Phase 6 system does not pass the initial-value/well-posedness
gate.

**Decision:** **NO-GO**.
**Interpretation:** this is a no-go for the present claimed
inhomogeneous Weyssenhoff evolution model, not a theorem that every
Einstein–Cartan matter model is ill-posed.
