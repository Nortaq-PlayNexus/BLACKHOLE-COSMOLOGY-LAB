# Phase 6 — turning-point and post-collapse analysis

## 1. Required turning-point test

A dynamical turning point would require, for a relevant areal or scale
variable:

1. the time derivative reaches zero;
2. the field equations give the appropriate second derivative sign;
3. Hamiltonian and momentum constraints remain controlled;
4. raw and effective matter remain admissible;
5. Levi–Civita and Riemann–Cartan curvature diagnostics converge;
6. the solution continues through the event under refinement.

Phase 6 computes no such event.

## 2. Historical homogeneous identity

For the Phase 4 homogeneous reduced equations:

```text
H^2 = (kappa/3)*rho_eff - k/a^2
ddot(a)/a = -(kappa/6)*(rho_eff+3*p_eff).
```

Under the selected random-spin radiation closure, a conditional lower
turning-point algebra gives `rho_eff=0` and

```text
p_eff = -2*rho/3
ddot(a)/a = kappa*rho/3 > 0
```

The Phase 6 independent audit verifies this algebraic sign identity. It is a
conditional homogeneous result inherited from Phase 4, not a Phase 6
inhomogeneous turning-point event.

## 3. Phase 6 disposition

| Item | Classification |
|---|---|
| dynamical areal-radius turning point | **NOT TESTED** |
| inhomogeneous bounce | **NOT TESTED** |
| constraint-controlled continuation | **NOT TESTED** |
| curvature-finite continuation | **NOT TESTED** |
| post-turning-point expansion | **NOT TESTED** |
| post-turning-point recollapse | **NOT TESTED** |
| second trapped region | **NOT TESTED** |

`V6-EXP-009` and `V6-EXP-010` are retained as blocked configurations with no
output trajectories.

## 4. No forced bounce

No event is inserted when an initial velocity is inward. No variable is
reflected, clipped, or reset at a model boundary. The absence of a Phase 6
bounce result is therefore genuine.

The Phase 4 homogeneous bounce remains a result of its own closed ODE. It is
not transferred to the Phase 6 inhomogeneous problem.
