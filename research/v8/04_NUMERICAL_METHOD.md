# Phase 8 — numerical method decision

## 1. Decision

No dynamical numerical method is implemented.

The equation and well-posedness gate fails before method selection. In
particular, an integrator would require a defined right-hand side, state
variables, gauge, constraints, characteristic boundary data, and failure
criteria. Those ingredients are not jointly established for the present
Einstein–Cartan/Weyssenhoff claim.

## 2. Deliberately not implemented

Phase 8 contains no:

* method-of-lines evolution;
* finite-volume flux solver;
* adaptive time stepper;
* constraint projection or damping;
* radial boundary extrapolation;
* forced velocity reversal;
* shell-by-shell copy of the homogeneous ODE;
* solver event labelled as a bounce.

Implementing any of these first would hide a new phenomenological closure
inside numerical choices.

## 3. Authorized implementation

The isolated Phase 8 code implements only independent gate checks:

1. direct Christoffel/Ricci/Einstein reconstruction for the general diagonal
   spherical metric;
2. direct divergence reconstruction for the general anisotropic source with
   radial heat flux;
3. spin-correlation and scalar transport identities;
4. the reduced matter principal determinant;
5. zero-spin and homogeneous algebraic reductions;
6. center-order and anisotropy negative tests;
7. the causal-domain versus bounce-threshold comparison;
8. deterministic JSON artifacts and SHA-256 manifests.

The absence of a solver is an intentional scientific result, not an omitted
test.

## 4. Requirements for a future solver gate

A future phase must first provide:

1. a selected action-level or kinetic spin ensemble;
2. the complete spherical stress, including `Q`, `p_r`, and `p_t`;
3. a gauge-fixed Einstein evolution system;
4. a coupled principal symbol and maintained admissible domain;
5. center and outer characteristic data;
6. a selected Riemann–Cartan junction or explicit interior-only policy;
7. continuum constraint propagation;
8. preregistered radial, temporal, and spacetime convergence tests.
