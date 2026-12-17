# Phase 4 — validation plan

**Model under test:** `V4-HOMOGENEOUS-EC-RSF-1`
**Validation rule:** numerical success is not physical validation.

## 1. Independent boundary

The symbolic derivation and all reference calculations must be independent of
the production `core` package and independent of the Phase 4 numerical
engine. Tests may import the isolated engine only when checking its behavior
against separately stored identities or artifacts.

The independent derivation script must report:

* metric and inverse metric;
* nonzero Christoffel/Ricci/Einstein components;
* Einstein-tensor reduction;
* conservation identity;
* constraint-preservation identity;
* turning-point polynomial;
* geometry and null-expansion identities.

## 2. Mandatory validation matrix

| ID | Test | Acceptance condition | Negative or limitation record |
|---|---|---|---|
| A | GR / zero-spin limit | `q=0` reduces to closed radiation GR equations and reaches the model floor rather than a finite spin bounce | `OUTSIDE_MODEL_DOMAIN` at `a=0`; no singularity is numerically invented |
| B | Flat-curvature limit | `k=0` reproduces the Phase 3 flat homogeneous source equations; closed radial geometry is marked unavailable for `k=0` | geometry diagnostic is `NOT_APPLICABLE` |
| C | Constraint preservation | initial-valid integrations have converged absolute and relative constraint residuals | drift is reported, not projected away |
| D | Conservation | random-spin closure residual is at roundoff/finite-difference tolerance | no copied Dirac branch |
| E | Spin scaling | `n_f` scales as `a^-3`, `s²` and `q` as `a^-6` | no particle-production inference |
| F | Curvature scaling | `^3R=6/a²` and sectional curvature scale as `a^-2` | only homogeneous closed geometry |
| G | Solver agreement | DOP853, RK45, and Radau agree within recorded event/time tolerances | method-specific residuals preserved |
| H | Tolerance convergence | event and trajectory observables converge as tolerances tighten | convergence is numerical only |
| I | Initial rejection | inconsistent explicit velocity is rejected with no integration | engine must not repair it |
| J | Center regularity | `r/(aR)->1`, finite metric coefficients, and finite curvature at valid `a>0` | coordinate antipode is outside the one-patch domain |
| K | Bounce classification | local minimum, contraction-to-expansion sign change, positive acceleration, constraint/conservation residuals, and convergence all pass | otherwise `NO_BOUNCE` or another explicit class |
| L | Negative cases | no-bounce, floor, invalid curvature/domain, and integration failure are distinct classifications | no failure is relabelled a physical singularity |

## 3. Bounce classification rule

`BOUNCE_CONFIRMED_WITHIN_MODEL` requires all of:

1. a detected lower turning point with `|dot(a)|` below event tolerance;
2. a negative pre-event and positive post-event velocity;
3. positive `ddot(a)` at the event;
4. accepted initial constraint and bounded converged constraint residual;
5. bounded conservation residual;
6. agreement of at least DOP853, RK45, and Radau;
7. tolerance refinement with stable event time and scale factor;
8. positive scale factor and no domain-floor event before the turning point.

If the integration starts at rest at the upper turning point, the first
evolution interval is classified as contraction using the acceleration sign.

This classification means a consistent numerical turning point of the
specified homogeneous equations. It does not mean a physical black-hole
bounce.

## 4. Experiment matrix

The reproducible suite will contain:

* `V4-EXP-001` — closed GR radiation, zero spin;
* `V4-EXP-002` — weak EC spin correction;
* `V4-EXP-003` — moderate EC spin correction;
* `V4-EXP-004` — strong EC spin correction;
* `V4-EXP-005` — spin-density scaling;
* `V4-EXP-006` — valid versus inconsistent initial conditions;
* `V4-EXP-007` — flat versus closed curvature;
* `V4-EXP-008` — solver and tolerance convergence;
* `V4-EXP-009` — center regularity and coordinate limits;
* `V4-EXP-010` — finite-surface pressure/matching feasibility;
* `V4-EXP-011` — local apparent-horizon diagnostic;
* `V4-EXP-012` — constraint/conservation stress test.

Every run records the model ID, parameter set, initial state, solver,
tolerances, time interval, classification, residual maxima, warnings,
failure reason, and SHA-256 hashes of its artifacts and manifest.

## 5. Reference expectations

For `a_ref=1` and initial rest:

* GR radiation (`q_ref=0`) has one finite upper turning point and reaches the
  positive scale-factor floor on contraction;
* a two-root EC case has a lower formal turning point
  `a_low²=(A-sqrt(A²-4B))/2`;
* the lower EC turning point has positive acceleration and the upper one
  negative acceleration;
* `q`, `s²`, and `n_f²` scale with powers `-6`, while `n_f` scales with
  power `-3`;
* `^3R` scales with power `-2`.

The reference expectations are analytic checks, not tuned output targets.

## 6. Boundary and horizon validation

The finite surface is considered scientifically feasible only if a complete
surface stress/flux and Riemann–Cartan junction prescription exists. Since
this phase does not derive one, the experiment must report:

```text
finite_surface_interior_diagnostics = PASS_WITH_LIMITATIONS
vacuum_exterior_matching = UNRESOLVED
```

The local apparent-horizon condition may be `PASS_WITH_LIMITATIONS` when
null expansions and the Misner–Sharp identity agree. Event-horizon status is
always `NOT_IMPLEMENTED`.

## 7. Reproducibility and artifact checks

The final verification will run:

```powershell
.\.venv\Scripts\python.exe research/v4/independent_closed_ec_derivation.py `
  --output research/v4/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v4/run_experiments.py `
  --output-dir research/v4/artifacts
.\.venv\Scripts\python.exe -m pytest research/v4/tests -q
```

The experiment runner must write JSON summaries, CSV trajectories, NPZ
arrays, a parameter manifest, and a SHA-256 manifest. Re-running with the
same source and parameters must reproduce the canonical scalar results within
the declared floating-point tolerances.

## 8. GUI gate

No GUI changes are authorized by this plan. A separate research page may be
considered only after the isolated engine and validation suite pass, and only
if it can be added without changing the production model or blocking the UI.
The default Phase 4 outcome is to defer GUI work and document the reason.
