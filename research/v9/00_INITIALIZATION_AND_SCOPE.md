# Phase 9 — initialization and scope

## 1. Starting state

The Phase 8 branch was inspected before any Phase 9 file was added.

```text
starting branch:  research/v8-dynamical-collapse
starting HEAD:    5c7a13a
Phase 8 commits:  d6be95e, 43f04e2, 5c7a13a
Phase 7 base:     64a8d58
new branch:       research/v9-causal-bounce-investigation
```

The Phase 8 SHA-256 manifest was independently verified against the working
tree: 31 files, zero hash failures.  The preserved Zenodo receipt was also
checked: 14 files, zero hash failures.  `research/zenodo/` remains untracked
and untouched.

No historical report, production file, or Zenodo file was modified.

## 2. Research question

> Can a physically and mathematically consistent Einstein–Cartan matter model
> permit gravitational collapse to reach a nonsingular bounce, or does the
> causal structure of the matter model prevent the required conditions?

Phase 8 produced two inequalities for the selected radiation model:

```text
causal-domain restriction:      q <= 2*rho/9
positive-acceleration bounce:   q >  rho/2
```

Phase 9 asks whether these inequalities are correct, whether they refer to the
same density, frame, averaging and slice, and whether any defensible matter
model avoids the conflict.

## 3. Scope

Phase 9 is a mathematical and model-feasibility investigation.  It is:

* an independent reconstruction of the two inequalities;
* a parameter-space and equation-of-state analysis;
* a separation of causal, hyperbolicity and energy-condition claims;
* a comparison of distinct spin-fluid formulations without mixing coefficients;
* an audit of alternative bounce definitions and their limits;
* a source and preservation audit.

It is not:

* a collapse solver;
* permission to bypass the Phase 8 solver gate;
* a numerical spacetime integration;
* a claim that a trapped surface is a baby universe;
* a claim that a finite curvature scalar at one instant is singularity
  avoidance.

No full collapse solver is built.  The parameter engine evaluates
inequalities only.

## 4. Method

1. Reconstruct the model and both inequalities from defining equations.
2. Build a standalone SymPy audit which imports no earlier research phase.
3. Derive the causal bound from the reduced matter principal symbol.
4. Derive the acceleration threshold from the FLRW constraint plus effective
   conservation.
5. Compare the two conditions over the full parameter space.
6. Repeat for a family of equations of state.
7. Distinguish characteristic-speed, energy-condition and full-causality
   claims.
8. Keep the Weyssenhoff, Dirac-spinor, kinetic and anisotropic models separate.
9. Record every experiment with its assumptions, result, limitations and
   status.
10. Preserve all historical and Zenodo material and verify hashes.

## 5. Decision standard

A permanent NO-GO is acceptable.  A conditional alternative is acceptable only
if its assumptions, equations, causal properties, energy conditions and
remaining problems are explicit.  A bounce is not manufactured by choosing an
equation of state, a definition, or a parameter after seeing the desired
outcome.

## 6. Preservation boundary

All new material is under `research/v9/`.  The final validation checks:

* the Phase 8 manifest;
* the Zenodo byte-preservation receipt;
* no tracked change outside `research/v9/`;
* no untracked file outside `research/v9/` and the pre-existing
  `research/zenodo/`;
* the Phase 9 SHA-256 manifest.

No push, upload or publication is performed.
