# Phase 7 — covariant spin-fluid closure and theoretical validation

**Branch:** `research/v7-spin-fluid-closure`  
**Starting HEAD:** `aad6b6dbc8f98b5008a29f3a715d3f4f18e597a9`  
**Scope:** `research/v7/` only  
**Solver:** not implemented

## Mission

Phase 7 investigates whether the audited random-spin/Weyssenhoff convention
can be promoted from the Phase 5 initial-slice closure to a covariant,
spherically symmetric, inhomogeneous matter model.

The central distinction is:

```text
<S_ab>       = first spin moment
<S_ab S_cd>  = quadratic spin correlation
<T_ab(S)>    = average of the nonlinear stress tensor
```

They are not interchangeable. No random-spin isotropy is assumed without a
transport calculation and an explicit ensemble closure.

## Safety boundary

Phase 7:

* does not modify production code or historical phases;
* does not modify or stage `research/zenodo/`;
* does not build a collapse solver;
* does not claim a black hole, bounce, event horizon, or baby universe;
* keeps the Dirac-spinor branch separate from the selected Weyssenhoff branch.

## Reports

1. [Initialization and scope](00_PHASE7_INITIALIZATION_AND_SCOPE.md)
2. [Source and convention register](01_SOURCE_AND_CONVENTION_REGISTER.md)
3. [Covariant Weyssenhoff reconstruction](02_COVARIANT_WEYSSENHOFF_RECONSTRUCTION.md)
4. [Spin transport derivation](03_SPIN_TRANSPORT_DERIVATION.md)
5. [Random-spin and correlation analysis](04_RANDOM_SPIN_AND_CORRELATION_ANALYSIS.md)
6. [Effective stress-energy decomposition](05_EFFECTIVE_STRESS_ENERGY_DECOMPOSITION.md)
7. [Spherical closure and conservation](06_SPHERICAL_CLOSURE_AND_CONSERVATION.md)
8. [Candidate model comparison](07_CANDIDATE_MODEL_COMPARISON.md)
9. [Well-posedness and boundary analysis](08_WELL_POSEDNESS_AND_BOUNDARY_ANALYSIS.md)
10. [Independent verification report](09_INDEPENDENT_VERIFICATION_REPORT.md)
11. [Investigation results](10_INVESTIGATION_RESULTS.md)
12. [Final decision](11_FINAL_GO_NO_GO_DECISION.md)
13. [Limitations and next steps](12_LIMITATIONS_AND_NEXT_STEPS.md)

## Current decision

Phase 7 distinguishes two conclusions:

* **Full generic Weyssenhoff model:** not promoted to a solver-ready,
  mathematically well-posed inhomogeneous system.
* **Explicit statistical reduction:** conditionally defensible when its
  common-flow, mean-zero, isotropic-correlation, fixed spin-per-particle, and
  boundary assumptions are declared. This is a reduced model, not a proof
  that every Weyssenhoff ensemble remains isotropic.

The formal gate decision is in
`11_FINAL_GO_NO_GO_DECISION.md` and
`artifacts/phase7_results.json`.

## Verification

The independent SymPy audit is in `verification/`. It reconstructs tensor
symmetries, transport identities, correlation evolution, the general
spherically symmetric source with heat flux and anisotropic stress, the
conservation equations, and the local principal symbol of the explicitly
reduced statistical model.

Run:

```powershell
python research/v7/validation/run_phase7_validation.py `
  --output-dir research/v7/artifacts
python -m pytest research/v7/tests -q
```

No command in this phase runs a time-evolution simulation.

