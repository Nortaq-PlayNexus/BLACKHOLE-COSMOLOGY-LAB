# Phase 10 — Phase 4 bounce reconstruction

## 1. The historical example

The requested historical radiation example is

```text
a0=1, rho0=1, q0=0.04, kappa=8*pi
a_b = 0.2.
```

Independent reproduction of the flat homogeneous ODE gives

```text
a_b = 0.200000000000025
t_b = 0.1850973096623
```

The analytic value is `a_b=sqrt(q0/rho0)=0.2`. The historical bounce time differs by about `1.8e-12`, well within the independent integration tolerance. The maximum flat-constraint residual of the independent run is `6.6e-10`.

This confirms the numerical result.

## 2. Which phase owns the example?

The `a_b=0.2` example is the **flat** reduced ODE used in Phase 3:

```text
a_dot = v
v_dot = -a*kappa*(rho_eff+3*p_eff)/6
```

with no curvature term. Phase 4 is the **closed** Tolman prototype, `k=+1`. Its turning points are not the same event.

This is a cross-phase attribution issue, not an algebra error in either phase. The correct statement is:

> `a_b=0.2` is the flat Phase 3 homogeneous turning point. Phase 4's closed lower turning point is a different point with a different scale factor.

## 3. Closed turning-point reconstruction

For the Phase 4 parameters (`rho_ref=1`, `q_ref=0.04`, `a_ref=1`, `kappa=8*pi`):

```text
A = (kappa/3)*rho_ref*a_ref^4 = 8.3775804096
B = (kappa/3)*q_ref*a_ref^6   = 0.3351032164
```

The turning points are roots of

```text
y^2-A*y+B=0,   y=a^2.
```

```text
y_lower = 0.0401928318    a_lower = 0.2004814998
y_upper = 8.3373875778    a_upper = 2.8874534763
x_lower = 0.9952023341
x_upper = 0.0047976659
```

At the lower turn, `x≈0.995`, `c_s^2≈2.353`, and `a_ddot>0`. At the upper turn, `x` is small and causal, but `a_ddot<0`; it is a maximum-size turnaround, not a bounce.

Thus the closed model has no turning point that is both causal and accelerating:

```text
lower turn:  accelerating, but x>2/9 (acausal in the reduced block)
upper turn:  causal, but decelerating (not a bounce)
```

## 4. General proof that the lower closed turn has x>=1/2

For `y_±=(A±sqrt(A^2-4B))/2`, the constraint gives

```text
y_+*y_- = B.
```

At the lower turn,

```text
x = q/rho = B/(A*y_-) = y_+/A
  = 1/2 + sqrt(A^2-4B)/(2A) >= 1/2.
```

The equality is the degenerate double-root case `A^2=4B`. For radiation the Phase 9 causal bound is `x<=2/9`, so the lower closed turn is never causal.

At `x=1/2`,

```text
c_s^2 = -(1+2w) = -5/3
W = (1+w)-2x = 1/3 > 0.
```

Even the most favorable closed turn is at the acceleration threshold, with an imaginary acoustic speed.

## 5. Tracking the historical flat trajectory

Along `x(a)=0.04*a^-2`:

| Event | `x` | `a` | Time | Region |
|---|---:|---:|---:|---|
| causal bound | `2/9` | `0.4242641` | `0.1481090` | `c_s^2=0` |
| acceleration threshold | `1/2` | `0.2828427` | `0.1692351` | `c_s^2=-5/3` |
| `W=0` | `2/3` | `0.2449490` | `0.1745632` | symbol singular |
| turning point | `1` | `0.2000000` | `0.1850973` | `W<0`, `c_s^2=7/3` |

The trajectory is still numerically integrable after `W=0`, but it is no longer a hyperbolic causal matter evolution. The numerical solver does not detect a physical inconsistency because it integrates the second-order scale-factor ODE, not the characteristics.

## 6. Does numerical convergence conceal an inadmissible solution?

Yes, in the limited sense that the numerical integration converges to a smooth solution of the ODE while the solution has already left the model's hyperbolic domain. Convergence to a solution of an equation is not evidence that the equation remains physically valid along that solution.

The historical reports did not claim otherwise: Phase 3 called the bounce a conditional background result and Phase 4 called its model a prototype. The qualification needed is that the turning point is not a physically admissible bounce under the Phase 9 reduced-matter criterion.

## 7. Dependence on initial conditions

The turning point `a_b=sqrt(q0/rho0)` depends on the ratio `q0/rho0`, not separately on `q0` or `rho0`. Changing the initial velocity without repairing the constraint changes the constraint residual and the event location; Phase 3 already recorded this. The exact trajectory remains a solution only when the initial state is constraint-consistent.

The causal-crossing scale factors also depend only on `q0/rho0`:

```text
x = (q0/rho0)*a^-2
=> a(x) = sqrt((q0/rho0)/x).
```

## 8. Curvature near the turn

For the homogeneous model at a turn, the Levi-Civita scalars are finite functions of `rho_eff` and `p_eff`:

```text
R_LC = kappa*(3*p_eff-rho_eff)
K_LC = (kappa^2/3)*(rho_eff+3*p_eff)^2
       + 4*kappa^2*rho_eff^2/3.
```

At the flat turn `rho_eff=0`, `p_eff=(w-1)*rho`, so

```text
R_LC = 3*kappa*rho*(w-1)
K_LC = 3*kappa^2*rho^2*(w-1)^2.
```

These are finite for radiation. Finiteness at the instant does not make the matter causal, and it does not establish a regular Riemann–Cartan continuation.

## 9. Findings

**CONFIRMED**

* The flat turning point `a_b=0.2` and its time are reproduced.
* The closed turning-point polynomial and roots are correct.

**CORRECTION REQUIRED (attribution)**

* The `a_b=0.2` event should not be called the Phase 4 closed bounce. It is the Phase 3 flat reduced ODE.

**CONFIRMED WITH QUALIFICATIONS**

* The closed lower turn is accelerating but has `x>=1/2`.
* The closed upper turn is causal but decelerating.
* Neither is a causal bounce in the reduced matter block.

## 10. Verdict

The historical homogeneous turning point is mathematically real and numerically reproducible. It is not a physically admissible bounce under the reduced causal criterion, and the closed and flat examples must not be conflated.
