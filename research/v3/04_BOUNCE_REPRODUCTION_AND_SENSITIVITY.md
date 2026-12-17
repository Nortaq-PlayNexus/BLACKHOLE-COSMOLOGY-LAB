# Phase 3 report 04 — Bounce reproduction and sensitivity

**Status:** numerical reproduction complete for the selected normalized
random-spin-fluid model; alternative convention is not a valid drop-in swap.

## 1. Independent setup

The script `independent_bounce_sensitivity.py` imports neither `core` nor the
v1 model. It integrates

```text
adot = v
vdot = -a*kappa*(rho_eff + 3*p_eff)/6
```

with

```text
a0 = 1
rho0 = 1
q0 = 0.04
kappa = 8*pi
H0 = -sqrt[kappa*(rho0-q0)/3].
```

The selected source is `rho_eff=rho-q`, `p_eff=p-q`, with
`rho=rho0*a^-4` and `q=q0*a^-6`. The integration interval is `[0,5]`,
`DOP853`, `rtol=1e-10`, `atol=1e-12`; a scale-floor event is diagnostic and
terminal.

## 2. Baseline result

| Quantity | Independent result |
|---|---:|
| Analytic `a_b` | `0.2` |
| Bounce time | `0.1850973096640289` |
| Event `a_b` | `0.2000000000006327` |
| Event velocity | `-6.44e-15` |
| `a_ddot` at event | `1047.197551173408` |
| Initial constraint residual | `1.78e-15` |
| Maximum exact continuity residual | `7.50e-12` |
| Maximum sampled constraint residual | `3.71e-7` |
| Floor events | `0` |
| Solver status | success, status `0` |

The analytic result predicts

```text
rho_eff(a_b)=0,
p_eff(a_b)=-2*rho(a_b)/3,
a_ddot(a_b)>0.
```

This is a conditional result for a flat, homogeneous effective ODE.

## 3. Solver cross-check

| Method | Bounce time | Bounce `a` | Max constraint residual |
|---|---:|---:|---:|
| RK45 | `0.1850973096615863` | `0.1999999999962001` | `8.09e-7` |
| DOP853 | `0.1850973096640289` | `0.2000000000006327` | `3.71e-7` |
| Radau | `0.1850973096622527` | `0.1999999999998602` | `4.81e-8` |
| BDF | `0.1850973093481800` | `0.2000000000589052` | `5.52e-6` |

The event-time spread is approximately `3.2e-10` in normalized time. BDF has
the largest constraint drift in this second-order formulation, but all four
solvers reach the interval and detect the same local minimum.

## 4. Tolerance sensitivity

| `rtol`, `atol` | Bounce time | Event `a` | Max constraint residual |
|---|---:|---:|---:|
| `1e-7`, `1e-9` | `0.1850973098622606` | `0.1999999967995679` | `2.08e-4` |
| `1e-9`, `1e-11` | `0.1850973096727865` | `0.1999999999813140` | `1.61e-6` |
| `1e-10`, `1e-12` | `0.1850973096640289` | `0.2000000000006327` | `3.71e-7` |
| `1e-11`, `1e-13` | `0.1850973096623991` | `0.1999999999998258` | `2.91e-8` |

The event is numerically stable while the constraint residual reflects the
known accumulation of error in evolving a second-order equation without
projecting the first Friedmann constraint.

## 5. Initial-condition sensitivity

The contracting velocity was multiplied by the listed factor without
repairing the constraint.

| Velocity factor | Initial residual | Bounce time | Event `a` | Max constraint residual |
|---:|---:|---:|---:|---:|
| `0.999` | `-1.61e-2` | `0.1851917127662832` | `0.2000076771919580` | `0.4005` |
| `1.000` | `1.78e-15` | `0.1850973096640289` | `0.2000000000006327` | `3.71e-7` |
| `1.001` | `1.61e-2` | `0.1850029991957212` | `0.1999923171937806` | `0.4015` |

This supports the v1 policy of reporting an inconsistent initial velocity,
not silently replacing it with a constraint-derived value.

## 6. Spin normalization sensitivity

Changing `q0` changes the analytic bounce as
`a_b=a0*sqrt(q0/rho0)`.

| `q0` factor | `q0` | Bounce time | Event `a` |
|---:|---:|---:|---:|
| `0.25` | `0.01` | `0.1770518740664166` | `0.0999999999995044` |
| `1` | `0.04` | `0.1850973096640289` | `0.2000000000006327` |
| `4` | `0.16` | `0.2016309067940420` | `0.3999999999954360` |

Holding `n_f` fixed while changing from `alpha_spin` to `alpha_dirac`
multiplies `q0` by 18, producing `q0=0.72` and `a_b=0.8485281374` in the
negative-pressure test. Holding `q0` fixed instead requires changing the
number-density normalization and leaves this reduced background unchanged.
This is why a coefficient cannot be audited independently of the density
definition.

## 7. Alternative pressure convention

With `q0=0.04` and the same conserved-number/raw-radiation laws, the
`p_eff=p+q` representation:

* detects no `H=0` bounce;
* terminates at the scale-floor event while contracting;
* has maximum sampled constraint residual about `4.21e4`;
* has exact component-law continuity residual about `3.48e6`.

The floor-limited trajectory is not evidence against the Dirac branch. It
shows only that the Dirac pressure sign cannot be copied into the v1 closure.
The Dirac branch needs its own temperature/thermodynamic evolution, as
displayed in Cubero–Popławski equations (6)–(12).

## 8. Interpretation

The bounce is reproducible, solver-stable, and algebraically expected for
the selected effective source. It remains a mathematical background result.
It does not establish:

* a regular Riemann–Cartan solution beyond the effective reduction;
* a Tolman collapse solution;
* a smooth exterior or junction;
* particle production;
* perturbation transfer;
* a physical SI scale or observational fit.
