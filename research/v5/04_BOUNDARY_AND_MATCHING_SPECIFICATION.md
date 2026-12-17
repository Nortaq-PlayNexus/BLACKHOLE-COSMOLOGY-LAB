# Phase 5 — finite surface and matching specification

**Current result:** local interior surface diagnostics are implementable;
complete Einstein–Cartan matching is `UNRESOLVED`.

## 1. Candidate boundary

The candidate fluid boundary is the comoving world tube

```text
Sigma: r = r_surface.
```

This choice assumes no matter crosses the coordinate surface. If there is
radial heat flux or spin-current transport, the boundary must instead be
defined by a flux law and may not be comoving.

The induced metric is obtained by pulling back the four-metric to the
coordinates on `Sigma`. For a timelike boundary, a no-shell match requires
continuity of the induced metric and the appropriate second fundamental form.
These are necessary geometric conditions, not a completed EC prescription.

## 2. Necessary local checks

The initial-data runner records:

* `R_surface`, `A_surface`, `N_surface`, and surface velocity;
* raw and effective radial/tangential pressure;
* pressure and lapse-gradient residuals;
* matter flux under the declared no-flux closure;
* local spin correction and scalar spin-current status;
* Misner–Sharp mass and null expansions at the surface;
* whether a smooth taper makes the pressure tend to zero.

For a vacuum exterior in ordinary GR, vanishing normal pressure is a familiar
necessary condition for a no-shell perfect-fluid boundary. In Phase 5 it is
recorded only as a necessary local diagnostic. It is not promoted to a
Riemann–Cartan junction theorem.

## 3. Riemann–Cartan junction literature

The project inspected the following sources:

1. W. Arkuszewski, W. Kopczyński & V. N. Ponomariev, “Matching conditions in
   the Einstein-Cartan theory of gravitation,” *Communications in Mathematical
   Physics* **45**, 183–190 (1975), DOI
   `10.1007/BF01629248`. The abstract explicitly treats matching/junction
   conditions and a Weyssenhoff sphere; the complete article is not silently
   re-derived here.
2. G. F. Bressange, “On the extension of the concept of Thin Shells to the
   Einstein-Cartan Theory,” *Classical and Quantum Gravity* **17**, 2509
   (2000), DOI `10.1088/0264-9381/17/13/304`. Its abstract derives surface
   stress-energy under a conservation constraint for the nonsymmetric source.
3. S. Khakshournia & R. Mansouri, “Revisiting the Israel junction conditions
   in Einstein-Cartan gravity,” arXiv:2006.04044v1 (2020). Under an explicitly
   chosen orthogonal torsion-discontinuity ansatz and continuity of the
   tangential torsion part, it obtains a generalized nonsymmetric extrinsic
   curvature and a shell jump equation.

The last source writes, in its conventions, a generalized relation of the
form

```text
[Kcal_ab] - [Kcal] h_ab = -8*pi*epsilon*S_ab,
```

where `Kcal_ab` contains Riemann and Cartan pieces. This is a literature
formulation under stated distributional assumptions, not an automatically
valid project boundary condition. Different papers make different choices
for the torsion discontinuity and shell variables.

## 4. Why no exterior is claimed

A Schwarzschild exterior would require, at minimum:

* vanishing exterior torsion/spin source under the selected theory;
* a consistent induced metric;
* a consistent (possibly nonsymmetric) extrinsic-curvature/contortion jump;
* a surface stress tensor and surface spin current if a shell is present;
* compatible radial pressure and flux conditions;
* an evolved boundary trajectory.

Phase 5 has none of the last three-dimensional time-evolution ingredients.
It therefore does not assume Schwarzschild, de Sitter, Vaidya, or any other
exterior. The matching experiment returns `UNRESOLVED` even when a tapered
profile satisfies the local pressure test. A non-tapered profile with
nonzero surface pressure returns `FAIL` for that necessary local condition
and `UNRESOLVED` for the complete match.

## 5. Surface-layer alternatives

The specification keeps three possibilities separate:

1. **Smooth match:** no distributional surface stress or spin current;
2. **thin shell:** explicitly solve the selected EC shell equations for
   surface stress and spin;
3. **nonvacuum/radiating exterior:** specify the exterior matter and flux.

None is selected in this phase. A shell is not a hidden numerical boundary
condition.

## 6. Boundary experiment classifications

The allowed output is:

```text
PASS_WITH_LIMITATIONS
```

for a regular interior/taper diagnostic only;

```text
FAIL
```

when a required local condition such as finite positive gauge data or a
declared pressure-free taper is violated; and

```text
UNRESOLVED
```

for the complete Riemann–Cartan exterior match. No output may be interpreted
as proof of a black-hole interior or a baby-universe transition.
