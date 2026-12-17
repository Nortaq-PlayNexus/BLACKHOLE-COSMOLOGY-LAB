# Phase 8 — initialization and scope

## 1. Starting-state verification

The repository was inspected before Phase 8 changes were created.

| Item | Verified value |
|---|---|
| repository | `C:\Users\PlayNexus\BLACKHOLE-COSMOLOGY-LAB` |
| starting branch | `research/v7-spin-fluid-closure` |
| starting HEAD | `64a8d58c76abcf056ab74fd7a1cdf24408b550cc` |
| Phase 7 final commit | `64a8d58` (`research(v7): normalize reproducibility artifacts`) |
| new branch | `research/v8-dynamical-collapse` |
| Phase 7 decision | conditional GO for explicit statistical moments; NO-GO for generic full Weyssenhoff solver |
| starting untracked work | `research/zenodo/` present and preserved |

The new branch was created from the verified Phase 7 HEAD. Historical phases,
production code, and `research/zenodo/` are outside the Phase 8 edit boundary.

## 2. Historical material inspected

The initialization audit read the Phase 7 reports:

* `04_RANDOM_SPIN_AND_CORRELATION_ANALYSIS.md`;
* `05_EFFECTIVE_STRESS_ENERGY_DECOMPOSITION.md`;
* `06_SPHERICAL_CLOSURE_AND_CONSERVATION.md`;
* `07_CANDIDATE_MODEL_COMPARISON.md`;
* `08_WELL_POSEDNESS_AND_BOUNDARY_ANALYSIS.md`;
* `09_INDEPENDENT_VERIFICATION_REPORT.md`;
* `11_FINAL_GO_NO_GO_DECISION.md`;
* `12_LIMITATIONS_AND_NEXT_STEPS.md`.

It also inspected the Phase 4 homogeneous specification and derivation,
the Phase 5 initial-data, equation, gauge, horizon, and matching specifications,
and the Phase 6 specification, covariant audit, spin-closure audit,
initial-value analysis, numerical-method decision, experiment disposition,
and final verdict.

The exact evidence boundary is retained in
`sources/bibliography.json`.

## 3. Scientific scope

The requested target is the metric

```text
ds^2 = N(t,r)^2 dt^2
     - A(t,r)^2 dr^2
     - R(t,r)^2 dOmega^2
```

with signature `(+---)`, together with the explicitly reduced Phase 7
statistical-moment matter model. The target question is not whether one can
write down a formal radial discretization. It is whether the equations,
constraints, center, boundary, characteristics, and physical diagnostics form
a defensible dynamical experiment.

## 4. Gate order

The work follows the requested order:

1. reconstruct the Phase 7 equations;
2. test the coupled dynamical closure;
3. specify constraint-compatible initial-data families;
4. decide whether a numerical method is justified;
5. define bounce, curvature, horizon, and matching diagnostics;
6. run independent symbolic validation;
7. issue a final A/B/C decision.

The fourth step is not entered when the second gate fails. No numerical
trajectory is generated and no numerical event is relabelled as a bounce.

## 5. Preservation rules

No file outside `research/v8/` is intentionally modified by this phase.
The existing Zenodo material is not read as a target for editing, uploaded, or
published. No remote push is performed.
