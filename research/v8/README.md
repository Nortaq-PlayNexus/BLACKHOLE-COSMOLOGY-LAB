# Phase 8 — dynamical spherical collapse and bounce investigation

**Branch:** `research/v8-dynamical-collapse`
**Starting branch:** `research/v7-spin-fluid-closure`
**Starting HEAD:** `64a8d58c76abcf056ab74fd7a1cdf24408b550cc`
**Scope:** `research/v8/` only
**Decision:** **NO-GO for a Phase 8 dynamical collapse solver**

## Mission

Phase 8 tests whether the explicitly reduced statistical-moment model from
Phase 7 is sufficient for a mathematically defensible, spherically symmetric
collapse-and-bounce calculation.

The investigation preserves the central distinction:

```text
explicit statistical-moment reduction: conditional theoretical model
generic full Weyssenhoff evolution:     not closed
```

The reduced model is not called the complete Weyssenhoff theory. A bounce is
not treated as evidence for a baby universe.

## Result at a glance

The Phase 7 algebra and matter-sector identities were independently
reconstructed. The gate for a coupled dynamical solver did not pass:

* the Phase 7 matter symbol is only a local matter-block calculation;
* no gauge-fixed Einstein–matter evolution system with constraint propagation
  has been selected and verified;
* the regular center and outer boundary have no validated time-dependent
  prescription;
* the Riemann–Cartan junction choice remains unresolved;
* for the baseline barotropic closure, the standard causal matter domain is
  lost before the spin-supported bounce threshold for `0 <= w < 1`.

Therefore no method-of-lines, finite-volume, adaptive time integrator, or
collapse trajectory is implemented. The valid Phase 8 deliverables are
analytical and symbolic gate checks, blocked experiment specifications, and a
precise record of what would be required before a solver could be authorized.

## Reports

1. [Initialization and scope](00_INITIALIZATION_AND_SCOPE.md)
2. [Phase 7 model reconstruction](01_PHASE7_MODEL_RECONSTRUCTION.md)
3. [Dynamical equations and gate](02_DYNAMICAL_EQUATIONS.md)
4. [Initial data and constraints](03_INITIAL_DATA_AND_CONSTRAINTS.md)
5. [Numerical method decision](04_NUMERICAL_METHOD.md)
6. [Experiment results](05_EXPERIMENT_RESULTS.md)
7. [Bounce analysis](06_BOUNCE_ANALYSIS.md)
8. [Curvature and regularity](07_CURVATURE_AND_REGULARITY.md)
9. [Horizon and causal analysis](08_HORIZON_AND_CAUSAL_ANALYSIS.md)
10. [Exterior matching](09_EXTERIOR_MATCHING.md)
11. [Independent validation](10_INDEPENDENT_VALIDATION.md)
12. [Final scientific decision](11_FINAL_SCIENTIFIC_DECISION.md)
13. [Limitations and next steps](12_LIMITATIONS_AND_NEXT_STEPS.md)

## Verification

The independent audit does not import historical research modules or
production code. It reconstructs:

* the selected spin correlation and `q` coefficient;
* particle, spin-correction, and effective-continuity identities;
* the general spherical Einstein tensor formulas;
* the general anisotropic/heat-flux conservation equations;
* the Phase 7 reduced matter principal symbol;
* the zero-spin and homogeneous reductions;
* center regularity orders;
* the causal-domain versus bounce-threshold obstruction.

Run:

```powershell
python research/v8/validation/run_phase8_validation.py `
  --output-dir research/v8/artifacts
python -m pytest research/v8/tests -q
```

The generated JSON artifacts and their SHA-256 manifest are committed under
`research/v8/artifacts/`.

## Explicit non-claims

Phase 8 does not establish:

* an inhomogeneous collapse trajectory;
* a dynamical bounce;
* singularity avoidance;
* a global event horizon;
* a completed black-hole interior;
* an exterior or Riemann–Cartan junction;
* a causally disconnected expanding region;
* a baby universe;
* observational viability.
