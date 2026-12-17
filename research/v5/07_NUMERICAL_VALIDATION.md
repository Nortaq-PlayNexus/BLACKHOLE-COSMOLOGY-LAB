# Phase 5 — numerical validation report

**Overall result:** `PASS_WITH_LIMITATIONS` for the declared radial
initial-data/geometry prototype; radial time evolution is `UNRESOLVED`.

## 1. Independent symbolic derivation

`independent_spherical_derivation.py` constructs the general metric

```text
diag(N^2, -A^2, -R^2, -R^2*sin(theta)^2)
```

directly with SymPy. It imports neither `research.v5.engine`,
`research.v4.engine`, nor `core`.

The generated artifact reports zero residuals for:

* `G^t_t`, `G^r_r`, and `G^theta_theta`;
* the mixed `G^t_r` constraint;
* the anisotropic energy and momentum divergence identities;
* the Misner–Sharp compactness identity;
* the null-expansion product;
* the regular spherical center limit;
* the homogeneous closed-FLRW reduction.

## 2. Numerical test result

The dedicated Phase 5 suite contains 20 tests and passes:

```text
20 passed
```

The tests cover the requested zero-spin, homogeneous, flat-reference,
regularity, constraint, conservation, spin-scalar, radial convergence,
mass, null-expansion, apparent-horizon, surface, matching-status,
initial-rejection, negative-case, symbolic, and hash categories.

The time-convergence category is deliberately asserted as `UNRESOLVED`; there
is no temporal solver to converge.

## 3. Constraint construction

The engine sets `R(t0,r)=r`, accepts a smooth physical areal velocity `V(r)`,
and uses

```text
(r*U^2)_r =
    1 + r^2*((V/r)^2 + 2*V_r*V/r - kappa*rho_eff)
```

to construct `U=1/A` from the center. It independently evaluates the
Hamiltonian residual rather than projecting a supplied inconsistent metric
back to the solution. A deliberate `2%` supplied-metric perturbation is
rejected by `V5-EXP-018`.

The mixed constraint is audited through the slice relation `H_r=V_r`.
Radial momentum conservation is audited after constructing the lapse from

```text
a_r = -D_r(p_eff)/(rho_eff+p_eff).
```

## 4. Grid behavior

The mass derivative is evaluated with a finite-difference diagnostic, so its
reported error decreases approximately at second order from `5.14e-5` at 101
points to `8.04e-7` at 801 points. The integrated Hamiltonian residual stays
near floating-point error because it is constructed from the radial first
integral.

This is evidence for radial reproducibility of the initial-data construction.
It is not a stability result for a hyperbolic PDE.

## 5. Numerical limitations

The prototype uses cumulative quadrature and finite differences on a
uniformly spaced radial grid. It has no:

* method of lines;
* finite-volume flux law;
* adaptive mesh refinement;
* time-step control;
* evolved angular Einstein equation;
* constraint-preserving time integrator;
* temporal or spacetime convergence study.

Adding a time integrator before the matter and boundary equations are closed
would create a numerically polished but mathematically underdetermined model.
