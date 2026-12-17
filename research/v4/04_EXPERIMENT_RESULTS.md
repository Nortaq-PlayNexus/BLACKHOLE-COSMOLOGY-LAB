# Phase 4 — experiment results

**Model:** `V4-HOMOGENEOUS-EC-RSF-1`
**Units:** normalized geometrized demonstrations; `G=c=hbar=1`
**Surface:** `R_surface=pi/4`
**Artifacts:** `research/v4/artifacts/`

## 1. Reproduction

From the repository root:

```powershell
.\.venv\Scripts\python.exe research/v4/independent_closed_ec_derivation.py `
  --output research/v4/artifacts/independent_derivation.json
.\.venv\Scripts\python.exe research/v4/run_experiments.py `
  --output-dir research/v4/artifacts
.\.venv\Scripts\python.exe -m pytest research/v4/tests -q
```

The runner writes JSON summaries, CSV trajectories, compressed NPZ arrays,
parameter and SHA-256 manifests, a reproduction command, and a PNG
comparison chart. The normalized parameters are not calibrated to an
astrophysical mass, temperature, or SI density.

## 2. Experiment summary

For the first four experiments, the spin strength is specified by
`q_ref/rho_eff_ref`; the initial state is at rest at `a_ref=1`, so the raw
density is increased by `q_ref` to satisfy the closed constraint.

| ID | Spin strength | Result | Lower/observed `a` | Time or boundary |
|---|---:|---|---:|---:|
| `V4-EXP-001` | `0` | `MODEL_BOUNDARY_REACHED` | floor `1e-5` | `x=0.99999999995` |
| `V4-EXP-002` | `0.01` | `BOUNCE_LOCAL_CANDIDATE` | `0.100000000002` | `x=1.01599354503` |
| `V4-EXP-003` | `0.10` | `BOUNCE_LOCAL_CANDIDATE` | `0.316227766014` | `x=1.10477473271` |
| `V4-EXP-004` | `0.50` | `BOUNCE_LOCAL_CANDIDATE` | `0.707106781183` | `x=1.35064388105` |

The analytic lower turning points are `sqrt(q_ref/rho_eff_ref)` for this
initial-rest parameterization. The first four classifications are deliberately
single-run local classifications. The independent multi-solver confirmation
is recorded in `V4-EXP-008`.

The lower-turning-point accelerations for experiments 002–004 are,
respectively, approximately `990.0`, `28.46049894`, and `1.414213562`.
They are positive for the declared effective source.

## 3. Required experiments

### `V4-EXP-005` — spin-density scaling

The source table verifies:

```text
n_f       proportional to a^-3
s^2       proportional to a^-6
q         proportional to a^-6
rho       proportional to a^-4.
```

The CSV `v4_exp_005_spin_scaling.csv` contains the sampled values and the
parameters are preserved in `parameter_manifest.json`.

### `V4-EXP-006` — initial-condition sensitivity and rejection

The valid state at `a=0.9` is integrated after deriving its contracting
velocity from the constraint. A second state multiplies that velocity by
`1.001` without repairing it. The second run is rejected as
`INCONSISTENT_INITIAL_DATA` and has no trajectory samples.

This demonstrates that the engine does not silently replace an inconsistent
initial condition.

### `V4-EXP-007` — curvature sensitivity

The `k=+1` closed model and a `k=0` flat-background limit are integrated with
the same source closure. The flat run reproduces the flat homogeneous source
equations used in Phase 3. Closed radial geometry is explicitly marked
`NOT_APPLICABLE` to the flat run.

The result is `PASS_WITH_LIMITATIONS`: the background limit is tested, but
the `R`, `sin(R)`, and closed-sphere diagnostics are not silently reused at
`k=0`.

### `V4-EXP-008` — solver and tolerance convergence

The moderate-spin model is integrated to `x=2` with `rtol=1e-10`,
`atol=1e-12`:

| Solver | Bounce time | Bounce `a` | Max relative constraint residual |
|---|---:|---:|---:|
| DOP853 | `1.104774732710707` | `0.316227766013909` | `5.63e-10` |
| RK45 | `1.104774732692302` | `0.316227766012540` | `1.02e-9` |
| Radau | `1.104774732704080` | `0.316227766016573` | `5.04e-11` |

The event-time spread is `1.84e-11`; the scale-factor spread is
`4.03e-12`. With the declared `2e-5` comparison tolerances this is
`BOUNCE_CONFIRMED_WITHIN_MODEL`.

Tolerance refinement with DOP853 gives:

| `rtol`, `atol` | Bounce time | Bounce `a` | Max relative constraint residual |
|---|---:|---:|---:|
| `1e-7`, `1e-9` | `1.104774738051` | `0.316227763434` | `3.69e-7` |
| `1e-9`, `1e-11` | `1.104774732804` | `0.316227765983` | `5.32e-9` |
| `1e-11`, `1e-13` | `1.104774732705` | `0.316227766017` | `6.99e-11` |

### `V4-EXP-009` — center regularity

For `r=a sin(R)` and proper radial distance `ell=aR`,
`r/ell` approaches one at the center. The center CSV includes the radial
profile through the selected surface patch. The center has zero areal radius
as a coordinate property; null expansions of a zero-area sphere are not
assigned a finite scalar.

Result: `PASS` for the one-patch homogeneous geometry.

### `V4-EXP-010` — finite-surface feasibility

At the initial surface `R=pi/4`, `a=1`, the diagnostics are:

```text
areal radius             = 0.7071067812
proper radial distance   = 0.7853981634
raw density              = 0.1313028281
raw pressure             = 0.0437676094
spin correction          = 0.0119366207
effective pressure       = 0.0318309886
```

The homogeneous pressure is nonzero. No exterior, shell stress tensor, or
Riemann–Cartan junction condition is specified. The interior diagnostic is
`PASS_WITH_LIMITATIONS`; vacuum matching is `UNRESOLVED`.

### `V4-EXP-011` — local apparent-horizon feasibility

At the selected surface in the moderate-spin trajectory, the local
Misner–Sharp/null-expansion indicator crosses zero:

```text
minimum indicator = -0.5
maximum indicator =  0.5124983988
sampled future-trapped points = 256
```

This supports a local apparent-horizon/trapped-region diagnostic within the
interior model. It does not calculate a global event horizon. The event
horizon field is explicitly `NOT_IMPLEMENTED`.

### `V4-EXP-012` — constraint/conservation stress test

The strong-spin case is rerun with Radau, `rtol=1e-11`, `atol=1e-13`, and
`max_step=0.02`. It remains finite, reaches the same lower scale factor
`0.707106781186`, and has a maximum relative constraint residual of
approximately `6.79e-13`.

## 4. Artifact and classification policy

Each trajectory has a CSV and NPZ companion. `experiment_results.json`
contains experiment IDs, parameter sets, initial data, solver controls,
classifications, residuals, warnings, failure reasons, and artifact names.
`sha256_manifest.json` hashes the generated files.

The zero-spin floor event is a model-domain boundary, not a numerical proof
of a spacetime singularity. The EC turning points are properties of the
declared homogeneous effective ODE, not evidence of a black-hole interior
match.
