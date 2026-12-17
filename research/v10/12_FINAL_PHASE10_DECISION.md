# Phase 10 — final decision

## 1. Overall decision

### **B — CONFIRMED WITH QUALIFICATIONS**

The main scientific results of Phases 1–9 are independently reproduced. Several statements require narrower wording or corrected attribution. No material equation error was found in the audited reduced models.

```text
A CONFIRMED:                    main results reproduced
B CONFIRMED WITH QUALIFICATIONS: selected overall decision
C CORRECTION REQUIRED:          applies to specific attributions/metadata,
                                not to the core reduced equations
D NEW RESEARCH LEAD:            full Weyssenhoff principal symbol remains open
```

The overall decision is B because the core findings survive while specific historical statements need qualification.

## 2. The twelve required questions

### 1. Were Phases 1–9 scientifically and mathematically correct?

Substantially yes, with qualifications. The reduced equations, coefficient algebra and principal-symbol inequalities reproduce. The main corrective findings concern interpretation and attribution, not a wrong sign in the audited reduced model.

### 2. Which conclusions were independently reproduced?

* `q=kappa*(hbar*c)^2*n_f^2/32` for the selected branch.
* The separate Dirac coefficient and pressure sign.
* The effective continuity identity under the declared closure.
* The reduced matter principal determinant and `c_s^2`.
* The causal bound `q<=w(1+w)rho/2`.
* The acceleration threshold `q>(1+3w)rho/4`.
* The gap `(1-w)(1+2w)rho/4` and no overlap for `0<=w<1`.
* The energy-condition boundaries.
* The flat turning point `a_b=0.2`, `t_b≈0.1851`.
* The Phase 5 trapped-slice count 22 and `min(chi)=-0.046199950192132994`.
* The conditional nature of Phase 7 isotropy preservation.
* The Phase 8 coupled-system NO-GO.

### 3. Which conclusions require qualification?

* The `a_b=0.2` event is the flat Phase 3 reduced ODE, not the closed Phase 4 turning point.
* The Phase 9 causal bound is a reduced matter-block condition, not full EC causality.
* The Phase 7/8 alternate title for arXiv:1410.3881v2 is unconfirmed.
* The Phase 6 SymPy audit is hash-order sensitive in runtime.
* The Phase 5 trapped slice is local initial data, not a black hole.

### 4. Were any historical equations incorrect?

No material equation error was found in the audited reduced equations. The following are corrections of attribution or metadata:

* the Phase 3 flat bounce was later referred to as a Phase 4 bounce example;
* the alternate source title in the Phase 7/8 register is not confirmed by the inspected HTML.

### 5. Does the Phase 4 bounce violate the Phase 9 causal restriction?

Yes. The flat trajectory has `x=1` at its turn and crosses `x=2/9` at `a≈0.4243`. The closed lower turn has `x>=1/2`. Neither is causal in the reduced matter block. The upper closed turn is causal but decelerating, so it is not a bounce.

### 6. Is the Phase 9 causal restriction correctly derived and properly scoped?

It is correctly derived for the explicitly reduced isotropic matter block. It is properly scoped in Phase 9 as a matter-block result. It is not a complete Einstein–Cartan characteristic analysis.

### 7. Is the selected Weyssenhoff model definitively excluded from a physically admissible homogeneous bounce under its declared assumptions?

Yes for a homogeneous bounce that requires positive acceleration while remaining in the reduced hyperbolic matter domain for `0<=w<1`. Under those assumptions the intervals are disjoint. It is not excluded for every possible spin closure, because the full Weyssenhoff principal symbol has not been derived.

### 8. Does the NO-GO extend to other Einstein–Cartan matter formulations?

Not definitively.

* Dirac branch: no regular bounce for `w>=0`; exotic negative-`w` algebra exists but lacks a physical closure.
* Kinetic spin hydrodynamics: blocked, not decided.
* Anisotropic effective matter: conditional, not equivalent to Weyssenhoff.
* Other variational spin fluids: require their own equations of state and principal symbols.

No investigated alternative is established as a defensible causal bounce.

### 9. Did the inhomogeneous-collapse work establish anything beyond initial-data geometry?

It established:

* constraint-solved spherical initial slices;
* a local trapped region on a finite slice under the declared closure;
* the full-Weyssenhoff closure deficit;
* the conditional statistical reduction;
* the coupled-system NO-GO.

It did not establish:

* time evolution;
* a black hole or event horizon;
* a bounce;
* an exterior;
* a baby universe.

### 10. Is there a defensible next research direction?

Yes: derive the complete Weyssenhoff spin-current principal symbol from a specified action, or construct a kinetic spin-hydrodynamic closure with explicit collision and constitutive equations. That is a mathematical closure task, not a solver task. A second direction is a finite-surface Riemann–Cartan junction specification.

### 11. Is there a valid reason to develop a new solver?

No. The prerequisites are still missing:

* a closed matter model;
* a gauge-fixed coupled evolution system;
* constraint propagation;
* center and boundary data;
* a junction prescription;
* a verified characteristic domain.

Building a solver now would risk producing a visually plausible but physically ungrounded trajectory.

### 12. What is the strongest scientific conclusion we can honestly make?

> In the selected reduced Einstein–Cartan/Weyssenhoff isotropic model with `0<=w<1`, the matter principal symbol becomes non-hyperbolic before the spin correction can produce positive acceleration. The homogeneous reduced-ODE turning point is therefore not a physically admissible causal bounce. No inhomogeneous collapse, horizon, exterior, or baby universe has been established. This does not rule out every Einstein–Cartan or quantum-gravity matter formulation, but no defensible alternative has yet been demonstrated.

## 3. Most important scientific discovery

The most important finding is the combination of:

1. the reduced causal bound `x<=w(1+w)/2` is exact for the matter block and strictly precedes the acceleration threshold for `0<=w<1`;
2. the historical `a_b=0.2` trajectory crosses this bound at `a≈0.4243`, long before its turn;
3. the closed lower turn has `x>=1/2`, so closed curvature does not help.

This turns a pointwise inequality into a statement about the actual historical trajectory: the numerical bounce is a solution of the ODE but not a causal matter evolution.

## 4. Corrected historical conclusions

| Historical statement | Phase 10 correction |
|---|---|
| The `a_b=0.2` result is the Phase 4 closed bounce | It is the flat Phase 3 reduced ODE; the closed lower turn is at `a≈0.20048`, `x≈0.995` |
| The causal bound is a full causality statement | It is a reduced matter-block hyperbolicity/subluminality condition |
| arXiv:1410.3881v2 has the alternate title | The inspected title is *Universe in a black hole in Einstein–Cartan gravity* |
| The Phase 6 suite is fully deterministic | It is hash-order sensitive in runtime |
| A trapped initial region indicates a black hole | It is local initial data only |

## 5. New research leads

* Full Weyssenhoff spin-current principal symbol.
* Kinetic spin-hydrodynamic closure with explicit collision term.
* Riemann–Cartan junction with surface spin.
- A regular areal-radius turn without a volume turn (distinct bounce definitions).

None is promoted to a discovery. Each needs a derivation and a test.

## 6. Validation totals

```text
historical suites: 24+4+14+20+5+5+5+9 = 86 passed
Phase 10 suite:    10 passed
total:             96 passed, 0 failed
independent audit: 25 checks, PASS
Phase 10 manifest: PASS
Phase 8 manifest:  PASS (31 files)
Phase 9 manifest:  PASS (35 files)
Zenodo receipt:    PASS (14 files)
```

## 7. Git

```text
branch: research/full-retrospective-audit-v10
starting HEAD: b4ee633
final commit: recorded in the session final response
push: none
```

## 8. Plain-English explanation

We checked nine phases of work like an independent referee. Most of the maths held up. The big catch is that the original "bounce" was a solution of a simplified equation that stops being physically trustworthy before the bounce: the matter's wave speed turns imaginary first. In the radiation example, the safe limit is `2/9`, the bounce needs more than `1/2`, and the trajectory actually crosses the safe limit at a much larger size than the bounce. The closed-universe version does not help: its lower turn is also outside the safe region, and its upper turn is safe but is a maximum, not a bounce.

We also confirmed that the trapped region found earlier is real initial data, but it is not a black hole or a new universe. No evidence for a baby universe appeared. The honest result is: this model cannot do it; a different, fully derived spin model might still be possible, but nobody has built one yet.
