# Research Phase 6 — dynamical spherical Einstein–Cartan collapse

**Branch:** `research/v6-dynamical-ec-collapse`
**Starting Phase 5 HEAD:** `a71006c4dc1bc5bd4f64f6d267fe4342c8c057b7`
**Decision:** **NO-GO**

## Scope

Phase 6 was a hard scientific gate for moving from the Phase 5
constraint-consistent initial-data prototype to a dynamical,
radially-inhomogeneous Einstein–Cartan collapse model.

The gate found that the audited random-spin/Weyssenhoff scalar reduction is a
conditional local isotropic-average closure, not yet a demonstrated
covariant inhomogeneous spin-fluid transport system. No dynamical solver was
implemented.

## Reports

1. [`00_PHASE6_SPECIFICATION.md`](00_PHASE6_SPECIFICATION.md)
2. [`01_COVARIANT_EQUATION_AUDIT.md`](01_COVARIANT_EQUATION_AUDIT.md)
3. [`02_SPIN_TRANSPORT_AND_CLOSURE.md`](02_SPIN_TRANSPORT_AND_CLOSURE.md)
4. [`03_INITIAL_VALUE_AND_WELL_POSEDNESS.md`](03_INITIAL_VALUE_AND_WELL_POSEDNESS.md)
5. [`04_NUMERICAL_METHOD_SPECIFICATION.md`](04_NUMERICAL_METHOD_SPECIFICATION.md)
6. [`05_DYNAMICAL_EXPERIMENT_RESULTS.md`](05_DYNAMICAL_EXPERIMENT_RESULTS.md)
7. [`06_CONSTRAINT_AND_CONSERVATION_VALIDATION.md`](06_CONSTRAINT_AND_CONSERVATION_VALIDATION.md)
8. [`07_CURVATURE_AND_REGULARITY_ANALYSIS.md`](07_CURVATURE_AND_REGULARITY_ANALYSIS.md)
9. [`08_TRAPPED_SURFACE_EVOLUTION.md`](08_TRAPPED_SURFACE_EVOLUTION.md)
10. [`09_TURNING_POINT_AND_POST_COLLAPSE_ANALYSIS.md`](09_TURNING_POINT_AND_POST_COLLAPSE_ANALYSIS.md)
11. [`10_INDEPENDENT_VALIDATION_REPORT.md`](10_INDEPENDENT_VALIDATION_REPORT.md)
12. [`11_LIMITATIONS_AND_UNRESOLVED_QUESTIONS.md`](11_LIMITATIONS_AND_UNRESOLVED_QUESTIONS.md)
13. [`12_PHASE6_FINAL_SCIENTIFIC_VERDICT.md`](12_PHASE6_FINAL_SCIENTIFIC_VERDICT.md)

## Independent validation

`validation/independent_covariant_audit.py` independently reconstructs the
general diagonal spherical Levi–Civita identities, anisotropic conservation,
selected scalar closure, homogeneous reduction, and local geometry.

`validation/reproduce_phase5_initial_data.py` reads the Phase 5 trapped-slice
CSV as data and independently recomputes:

```text
22 trapped samples
minimum chi = -0.046199950192132994
```

It does not call the Phase 5 engine.

## Experiments

`experiments/` contains the ten requested V6 experiment configurations. Every
one is explicitly marked:

```text
NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED
```

There are no fabricated time-series or trajectory artifacts.

## Artifacts

`artifacts/` contains:

* the NO-GO decision;
* source register;
* equation inventory;
* independent symbolic audit;
* Phase 5 initial-data reproduction;
* blocked experiment matrix;
* software versions;
* reproduction commands;
* SHA-256 manifest.

Reproduce them with:

```powershell
.\.venv\Scripts\python.exe research/v6/validation/run_phase6_validation.py `
  --output-dir research/v6/artifacts
.\.venv\Scripts\python.exe -m pytest research/v6/tests -q
```

## Scientific verdict

Phase 6 verifies the geometric and scalar identities that can be established
without inventing a matter model. It does not establish dynamical collapse,
trapped-region persistence, a regular center through time, a spin-induced
bounce, an exterior match, an event horizon, or a baby-universe
interpretation.
