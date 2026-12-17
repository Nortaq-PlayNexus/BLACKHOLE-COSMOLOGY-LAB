# Phase 7 — limitations and next steps

## 1. Limitations

1. The conditional isotropy result applies to the ideal common-flow
   Weyssenhoff transport equation, not to every microscopic spin medium.
2. Ensemble averaging and differentiation were assumed to commute; a kinetic
   or weak-solution treatment could require additional moments or boundary
   layers.
3. The selected `q` coefficient was preserved from the audited project
   branch. It was not rederived from every alternative Weyssenhoff action or
   pseudogauge.
4. The full source decomposition is parameterized structurally using the
   inspected BHL equations. A complete action-specific spherical reduction
   would fix all normalization and derivative terms.
5. The principal symbol calculation is local and matter-sector only. It is
   not a global Einstein–Cartan well-posedness theorem.
6. The center and material-boundary conditions are inventories, not an
   evolved solution.
7. No numerical trajectory, horizon, bounce, exterior, or curvature history
   was produced.

## 2. Required work before a solver

### A. Select the action and matter variables

Fix one variational Weyssenhoff action/pseudogauge, its thermodynamic
variables, and its precise relation to the project `s_ab` normalization.
Derive the complete symmetric and antisymmetric matter equations in the
project convention.

### B. Derive the spherical first-order system

Reduce the selected full source to variables that include spin orientation,
spin gradients, `Q`, `p_r`, and `p_t`. Derive all radial constraints and
verify that the center parity conditions are preserved.

### C. Prove the coupled principal symbol

Choose a gauge-fixed Einstein formulation. Combine its symbol with the
spin/thermodynamic matter block, identify all characteristic speeds, and
prove a maintained admissible domain. The Model B formula is a baseline
diagnostic, not a replacement.

### D. Specify the boundary

Choose a comoving material wall, a thin shell, or a smooth density tail.
State the Riemann–Cartan junction conditions, surface stress, surface spin,
and exterior torsion. Check incoming characteristic data.

### E. Only then consider numerics

Implement method-of-lines or finite-volume evolution only after A–D pass a
review gate. Required tests include the GR limit, homogeneous limit,
constraint convergence, center regularity, boundary flux balance, and
independent symbolic identities.

## 3. Safe immediate follow-ups

The following are allowed without a collapse solver:

* a more complete source-specific variational derivation;
* a kinetic moment hierarchy and controlled closure comparison;
* a gauge-fixed local PDE symbol calculation;
* symbolic junction-condition comparisons;
* numerical tests of the static/local reduced equations without time
  evolution.

## 4. Final handoff

Phase 7 leaves the project with a defensible conditional closure and a
rigorous boundary around its meaning:

```text
full generic Weyssenhoff solver: NO-GO
explicit statistical-moment theory: CONDITIONAL-GO
collapse computation: not authorized
```

