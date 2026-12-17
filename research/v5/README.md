# Research Phase 5 — inhomogeneous Einstein–Cartan collapse investigation

**Branch:** `research/v5-inhomogeneous-ec-collapse`

**Model:** `V5-INHOMOGENEOUS-EC-INITIAL-DATA-1`

## Scope

Phase 5 investigates the first mathematically defensible step beyond the
homogeneous Phase 4 model: regular radially inhomogeneous spherical initial
data and local geometry diagnostics using the audited random-spin/Weyssenhoff
convention.

It deliberately does **not** implement a time-dependent radial PDE. The
inhomogeneous spin-current closure, anisotropic/heat-flux terms, and
Riemann–Cartan surface matching are not sufficiently specified. Reporting
those gaps as `UNRESOLVED` is part of the scientific result.

## Specification

1. [`00_MODEL_SPECIFICATION.md`](00_MODEL_SPECIFICATION.md)
2. [`01_COVARIANT_EQUATIONS.md`](01_COVARIANT_EQUATIONS.md)
3. [`02_SPIN_FLUID_DERIVATION.md`](02_SPIN_FLUID_DERIVATION.md)
4. [`03_GAUGE_AND_COORDINATES.md`](03_GAUGE_AND_COORDINATES.md)
5. [`04_BOUNDARY_AND_MATCHING_SPECIFICATION.md`](04_BOUNDARY_AND_MATCHING_SPECIFICATION.md)
6. [`05_VALIDATION_PLAN.md`](05_VALIDATION_PLAN.md)

## Results and limitations

7. [`06_EXPERIMENT_RESULTS.md`](06_EXPERIMENT_RESULTS.md)
8. [`07_NUMERICAL_VALIDATION.md`](07_NUMERICAL_VALIDATION.md)
9. [`08_CENTER_AND_BOUNDARY_ANALYSIS.md`](08_CENTER_AND_BOUNDARY_ANALYSIS.md)
10. [`09_HORIZON_AND_CAUSAL_STRUCTURE.md`](09_HORIZON_AND_CAUSAL_STRUCTURE.md)
11. [`10_EXTERIOR_MATCHING_REPORT.md`](10_EXTERIOR_MATCHING_REPORT.md)
12. [`11_LIMITATIONS_AND_NEXT_STEPS.md`](11_LIMITATIONS_AND_NEXT_STEPS.md)

## Isolated implementation

* `engine/initial_data.py` — local matter closure and radial constraint build;
* `engine/profiles.py` — documented regular and negative radial profiles;
* `engine/geometry.py` — Misner–Sharp, null-expansion, and three-curvature
  diagnostics;
* `independent_spherical_derivation.py` — direct SymPy geometry/conservation
  derivation with no engine or production imports;
* `run_experiments.py` — reproducible `V5-EXP-001` through `V5-EXP-018`;
* `tests/test_phase5_model.py` — 20 validation and negative-case tests.

## Artifacts

`artifacts/` contains the independent derivation, radial CSV/NPZ profiles,
experiment and parameter manifests, a geometry chart, reproduction commands,
and `sha256_manifest.json`. The artifact set includes failed and negative
experiments.

## Reproduction

```powershell
.\.venv\Scripts\python.exe research/v5/independent_spherical_derivation.py `
  --output research/v5/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v5/run_experiments.py `
  --output-dir research/v5/artifacts
.\.venv\Scripts\python.exe -m pytest research/v5/tests -q
```

## Scientific verdict

The Phase 4 homogeneous result survives its own independent reproduction.
Phase 5 extends the audited convention only to a clearly labelled local
initial-data closure. It constructs regular radial slices and finds a local
trapped region in a strong inhomogeneous initial slice, but it does not
demonstrate dynamic collapse, an inhomogeneous bounce, an exterior match, an
event horizon, or a black-hole-origin universe. GUI integration remains
deferred.
