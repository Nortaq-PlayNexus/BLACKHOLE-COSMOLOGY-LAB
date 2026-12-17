# Phase 6 — dynamical experiment disposition

**Decision:** **NO-GO**
**Solver:** `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED`

## 1. Important distinction

The following table is an experiment disposition, not a result table. No
Phase 6 time series, trajectory, plot, or numerical evolution output exists.
The configurations are preserved so that the blocked scope is reproducible
and cannot later be mistaken for an omitted experiment.

## 2. Experiment matrix

| ID | Experiment | Status | What is available |
|---|---|---|---|
| `V6-EXP-001` | Zero-spin GR collapse | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Phase 5 zero-spin initial-data limit only |
| `V6-EXP-002` | Homogeneous EC limit | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Historical Phase 4 ODE and Phase 5 local limit |
| `V6-EXP-003` | Inhomogeneous zero-spin limit | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | No time evolution |
| `V6-EXP-004` | Inhomogeneous spin-fluid collapse | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Conditional scalar C1 slice only |
| `V6-EXP-005` | Trapped-region evolution | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Phase 5 initial slice reproduced |
| `V6-EXP-006` | Central regularity | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Initial center checks only |
| `V6-EXP-007` | Curvature diagnostics | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Initial intrinsic 3-curvature only |
| `V6-EXP-008` | Spin sensitivity | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | No parameter trajectories |
| `V6-EXP-009` | Turning-point investigation | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | Conditional algebraic sign identity only |
| `V6-EXP-010` | Post-turning-point evolution | `NOT IMPLEMENTED — SCIENTIFIC GATE NOT PASSED` | No validated turning point |

The machine-readable status is in
`artifacts/experiment_status.json`; the input configurations are in
`experiments/`.

## 3. Why the experiments are blocked

The selected scalar effective source does not establish the full
inhomogeneous Weyssenhoff source. Specifically, it does not establish
spin-current transport, derivative spin terms, anisotropic stress, radial
heat flux, a principal symbol, or boundary fluxes.

Running these experiments with a guessed perfect-fluid closure would answer a
different question. It would not be a defensible Phase 6 result.

## 4. Historical initial-slice evidence

Phase 5 `V5-EXP-012`/`013` produced a regular reduced initial slice with:

```text
trapped samples = 22
minimum chi     = -0.046199950192132994
```

Phase 6 independently recomputes those local diagnostics in
`artifacts/phase5_initial_data_reproduction.json`. This validates the input
slice data, not any future evolution.

## 5. No fabricated outcomes

There are intentionally:

* no collapse histories;
* no constraint time histories;
* no dynamic curvature plots;
* no persistence claim for the trapped region;
* no spin-sensitivity conclusion;
* no turning-point event;
* no post-turning-point branch.

The absence of these artifacts is the scientific outcome of the gate, not a
test omission hidden by a pass label.
