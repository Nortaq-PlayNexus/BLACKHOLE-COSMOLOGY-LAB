# Phase 10 — overlooked findings and new leads

## 1. Summary table

| ID | Finding | Type | Evidence | Next test |
|---|---|---|---|---|
| F1 | The closed lower turning point always has `x>=1/2` | mathematical result overlooked | `x=y_+/A=1/2+sqrt(A^2-4B)/(2A)` | full EC principal symbol at the turn |
| F2 | The historical flat bounce crosses the causal bound at `a≈0.4243`, long before `a=0.2` | numerical/interpretive | independent dense-output root finding | monitor characteristics in any future evolution |
| F3 | The causal bound is stricter than every standard energy condition, yet all of them hold there | conceptual distinction | `NEC-causal>0`, `SEC-causal>0`, radiation table | use hyperbolicity, not only energy conditions, as a gate |
| F4 | `chi<0` alone does not mean future-trapped | diagnostic subtlety | `theta_out*theta_in=-4*chi/R^2`; past-trapped counterexample | always report both null expansions and their signs |
| F5 | The Dirac branch's claimed bounce is a cusp, not a regular turn | source-level correction | arXiv:1111.4595v2 describes cusp and expansion discontinuity | distributional curvature analysis |
| F6 | The Phase 7/8 alternate title for arXiv:1410.3881v2 is unconfirmed | citation correction | inspected HTML title; Phase 2 used the correct title | none; correct the register |
| F7 | The Phase 6 SymPy audit is hash-order sensitive | reproducibility | seeded runs pass; one unseeded run stack-traced in `dmp_zz_wang` | deterministic seed in CI |
| F8 | The full Weyssenhoff derivative stress could change the reduced principal symbol | open research lead | Phase 6 closure deficit; Phase 9 matter-block scope | derive the full spin-current principal part |
| F9 | An areal-radius turn can occur while the volume still contracts | conceptual distinction | `H_perp=0` does not imply `Theta=0` | define and evolve separate expansion scalars |
| F10 | For `0<=w<1`, contraction monotonically increases `x` | dynamical result | `x ∝ a^{-3(1-w)}` | extend to inhomogeneous profiles |

## 2. F1 — the closed turn is never causal

The Phase 4 turning-point roots satisfy `y_+ y_- = B`. At the lower turn,

```text
x = q/rho = B/(A*y_-) = y_+/A
  = 1/2 + sqrt(A^2-4B)/(2A) >= 1/2.
```

For radiation the Phase 9 causal bound is `x<=2/9`. The closed lower turn can never satisfy both. The upper turn can be causal, but it has `a_ddot<0` and is a maximum, not a bounce.

This is a case where the existing equations already contained a stronger result than the earlier reports stated.

## 3. F2 — the historical trajectory is acausal before it turns

Along the flat historical trajectory:

```text
x = 0.04*a^-2
a(2/9) = 0.4243
a(1/2) = 0.2828
a(W=0) = 0.2449
a_b     = 0.2000
```

The solver is numerically stable through all four points, but the matter block is not hyperbolic after the first. Numerical convergence answers "does the ODE have a solution?", not "is the solution physically admissible?".

## 4. F3 — energy conditions are not the obstruction

At `x=2/9`, radiation has

```text
WEC, NEC, SEC, DEC all true
c_s^2 = 0.
```

At `x=1/2`, only the SEC is saturated:

```text
WEC true, NEC true, DEC true, SEC = 0
c_s^2 = -5/3.
```

The bounce needs SEC violation, but the causal failure happens earlier. A gate that checks only energy conditions would miss the problem.

## 5. F4 — `chi<0` is not "trapped"

For null expansions

```text
theta_out = 2*(V+U)/R
theta_in  = 2*(V-U)/R
```

the product is

```text
theta_out*theta_in = -4*chi/R^2.
```

`chi<0` means the expansions have the same sign. Both can be positive (past-trapped) or negative (future-trapped). The Phase 5 artifact checks both negative, which is correct. A report that equates `chi<0` with "trapped" would be imprecise.

## 6. F5 — the Dirac cusp

The source describes a cusp with a discontinuous expansion scalar. A discontinuity is not a `C^2` turning point. It requires a distributional source and a separate curvature analysis. The smooth Dirac acceleration for `w>=0` is negative, so the cusp is not a positive-acceleration bounce in the ordinary sense.

## 7. F6 — citation metadata

The Phase 2 report already uses the title *Universe in a black hole in Einstein–Cartan gravity* for arXiv:1410.3881v2. The later alternate title is not confirmed by the inspected HTML. The scientific equations are unaffected; the register should be corrected.

## 8. F7 — hash-order sensitivity

One unseeded Phase 9 run spent more than ten minutes of CPU in SymPy polynomial factorization. `PYTHONHASHSEED=0`, `1` and `2` all complete the same unmodified test in about 6–7 s. This is a reproducibility issue in a historical validation script, not a change in the physical result. CI should set a fixed seed or record the seed.

## 9. F8 — full Weyssenhoff principal symbol

The Phase 9 bound is derived from a reduced matter block. The full Weyssenhoff source has derivative spin stress, anisotropic stress and heat flux. A different principal symbol could change the characteristic speeds. This is a genuine open research lead, not a result: no closure has been constructed.

The next experiment would be:

1. specify an action and spin current;
2. derive the complete linearized stress and spin equations;
3. assemble the coupled principal matrix;
4. check hyperbolicity and subluminality;
5. only then compare with the reduced bound.

## 10. F9 and F10

In inhomogeneous spherical symmetry,

```text
H_perp = D_t R/R
Theta  = H_r+2*H_perp.
```

`H_perp=0` does not imply `Theta=0`. An areal-radius turn can occur while the volume contracts. That is a local geometrical event, not a volume bounce and not a universe formation. A future experiment must define which expansion scalar is being tested.

For `0<=w<1`, `x ∝ a^{-3(1-w)}` increases during contraction. This makes the causal crossing generic within the homogeneous closure, not a feature of one initial condition.

## 11. What is not a discovery

* A trapped initial slice is not a black hole.
* A finite curvature scalar at one point is not singularity avoidance.
* A cusp is not a regular bounce.
* An anisotropic model tuned to turn is not a Weyssenhoff bounce.
* A numerical event is not a physical bounce.
* A published bounce claim is not a proof of consistency.

## 12. Strongest new lead

The strongest defensible lead is F8: the reduced causal bound is not the full Einstein–Cartan characteristic structure. Before declaring a permanent no-go for all spin fluids, a future phase should derive the full spin-current principal symbol. That is a mathematical task, not a solver task, and it could either strengthen or weaken the Phase 9 conclusion.
