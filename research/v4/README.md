# Research Phase 4 — homogeneous Tolman–Einstein–Cartan prototype

**Branch:** `research/v4-homogeneous-tolman-prototype`
**Model:** `V4-HOMOGENEOUS-EC-RSF-1`

## Scope

This phase implements and validates only the homogeneous closed specialization
of the Tolman construction using the Phase 3 random-spin/Weyssenhoff
Einstein–Cartan convention:

```text
ds^2 = c^2 d tau^2
       - a(tau)^2[dR^2 + sin(R)^2 dOmega^2]
r = a*sin(R)
rho_eff = rho - q
p_eff = p - q
q = kappa*(hbar*c)^2*n_f^2/32
```

It is mathematically a closed FLRW interior on `0<=R<pi/2`, not a general
inhomogeneous Tolman solution and not a matched black-hole spacetime.

## Documents

1. [`00_MODEL_SPECIFICATION.md`](00_MODEL_SPECIFICATION.md)
2. [`01_EQUATION_DERIVATION.md`](01_EQUATION_DERIVATION.md)
3. [`02_SOURCE_AND_CONVENTION_REGISTER.md`](02_SOURCE_AND_CONVENTION_REGISTER.md)
4. [`03_VALIDATION_PLAN.md`](03_VALIDATION_PLAN.md)
5. [`04_EXPERIMENT_RESULTS.md`](04_EXPERIMENT_RESULTS.md)
6. [`05_NUMERICAL_VALIDATION_REPORT.md`](05_NUMERICAL_VALIDATION_REPORT.md)
7. [`06_GEOMETRY_AND_BOUNDARY_REPORT.md`](06_GEOMETRY_AND_BOUNDARY_REPORT.md)
8. [`07_LIMITATIONS_AND_NEXT_STEPS.md`](07_LIMITATIONS_AND_NEXT_STEPS.md)

## Isolated implementation

* `engine/model.py` — source closure, equations, constraint audit, analytic
  turning points;
* `engine/integrator.py` — `solve_ivp` integration, residual monitoring,
  event detection, classifications, and solver comparison;
* `engine/geometry.py` — areal radius, proper distance, curvature, local
  Misner–Sharp and null-expansion diagnostics;
* `independent_closed_ec_derivation.py` — direct SymPy derivation with no
  production-engine imports;
* `run_experiments.py` — reproducible V4-EXP-001 through V4-EXP-012 suite;
* `tests/test_phase4_model.py` — 14 mandatory validation tests.

## Reproduction

```powershell
.\.venv\Scripts\python.exe research/v4/independent_closed_ec_derivation.py `
  --output research/v4/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v4/run_experiments.py `
  --output-dir research/v4/artifacts
.\.venv\Scripts\python.exe -m pytest research/v4/tests -q
```

The artifacts directory contains JSON summaries, CSV trajectories, NPZ arrays,
parameter and SHA-256 manifests, and a comparison chart.

## Scientific verdict

The prototype establishes a consistent and numerically reproducible
homogeneous effective background, including a local spin-supported turning
point under the declared closure. It does not establish a physical black-hole
collapse, a finite-surface match, a global event horizon, or a
black-hole-origin universe. GUI integration is deferred to keep the
speculative model out of the production application.
