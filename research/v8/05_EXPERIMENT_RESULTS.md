# Phase 8 — experiment results and disposition

## 1. Summary

The machine-readable register is
`experiments/phase8_investigation_register.json`.

Six experiments were completed at the analytical, symbolic, or literature-audit
level. Nine requested dynamical/numerical experiments are blocked by the
scientific gate. No Phase 8 time series, radial trajectory, curvature history,
or numerical bounce event exists.

## 2. Completed analytical work

| ID | Scope | Result |
|---|---|---|
| `V8-EXP-001` | homogeneous reference | Phase 4 equations and constraint reconstructed; no Phase 8 radial evolution |
| `V8-EXP-002` | zero-spin GR control | `q=0` gives the raw perfect-fluid limit and `c_spin^2=w` symbolically |
| `V8-EXP-005` | spin-strength sensitivity | causal-domain bounds and bounce threshold compared analytically |
| `V8-EXP-006` | particle-number conservation | `D_t n_f=-n_f*Theta`, `D_t q=-2q*Theta`, and effective continuity verified |
| `V8-EXP-008` | center regularity | even scalar, odd radial-vector, and isotropic-center orders reconstructed |
| `V8-EXP-015` | exterior matching feasibility | Arkuszewski–Kopczyński–Ponomariev, Bressange, and Khakshournia–Mansouri alternatives recorded; no prescription selected |

“Completed” here means that the stated analytical question was audited. It
does not mean that a collapse spacetime was computed.

## 3. Blocked experiments

| ID | Experiment | Exact blocking reason |
|---|---|---|
| `V8-EXP-003` | weak radial inhomogeneity | no validated coupled gauge/constraint evolution system |
| `V8-EXP-004` | stronger regular inhomogeneity | same obstruction, with stricter state-domain risk |
| `V8-EXP-007` | constraint propagation | future propagation requires the missing coupled system |
| `V8-EXP-009` | boundary sensitivity | no selected boundary, surface spin, or incoming characteristic prescription |
| `V8-EXP-010` | curvature evolution | no time-dependent metric; four-dimensional curvature history unavailable |
| `V8-EXP-011` | trapped-surface evolution | Phase 5 supplies initial-slice diagnostics only |
| `V8-EXP-012` | bounce detection | no inhomogeneous trajectory or validated turning event |
| `V8-EXP-013` | grid convergence | no spatial evolution scheme to refine |
| `V8-EXP-014` | time-step convergence | no time integrator or trajectory to refine |

Blocked means not run. It does not mean failure of a fabricated numerical
experiment.

## 4. Historical evidence kept separate

Phase 4 produced a conditional homogeneous turning point in its own closed
FLRW prototype. Phase 5 produced a regular initial slice with local trapped
diagnostics. Those results are historical evidence and are not relabelled as
Phase 8 dynamical results.
