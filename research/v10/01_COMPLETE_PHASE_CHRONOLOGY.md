# Phase 10 — complete phase chronology

## 1. Master chronology

The research branches form a sequential chain. Each phase starts from the preceding phase tip unless noted.

| Phase | Branch | Start | Final commit | Research question | Main result | Later interpretation |
|---|---|---|---|---|---|---|
| 1 | `development/v1-implementation` | `86391cd` | `e83cb21` | Build a validated cosmology lab with FLRW, collapse, anisotropic and Einstein–Cartan effective models | Production engine, UI, database, 24 root tests | Kept as the production baseline; its EC source convention became the Phase 2 audit subject |
| 2 | `research/v2-independent-validation` | `e83cb21` | `7d5e974` | Independently audit the v1 Einstein–Cartan bounce and feasibility | Flat bounce reproduced; Cubero–Popławski pressure/coefficient discrepancy found | Phase 3 separated the two matter branches |
| 3 | `research/v3-source-reconciliation` | `7d5e974` | `82caf0e` | Reconcile source conventions and derive the EC reduction independently | Weyssenhoff and Dirac branches are distinct; bounce stable in the flat ODE; implementation deferred | Phase 4 used only the Weyssenhoff branch |
| 4 | `research/v4-homogeneous-tolman-prototype` | `82caf0e` | `17b3f07` | Build a closed homogeneous Tolman–EC prototype | Closed FLRW equations, turning-point polynomial, experiments; no junction | Phase 9/10 show its lower turn has `x>=1/2` |
| 5 | `research/v5-inhomogeneous-ec-collapse` | `17b3f07` | `a71006c` | Construct spherical EC initial data and local diagnostics | Constraint-solved radial slices; 22 trapped samples on V5-EXP-012/013; no time evolution | Confirmed in Phase 10; still not a black hole |
| 6 | `research/v6-dynamical-ec-collapse` | `a71006c` | `aad6b6d` | Audit covariant closure and well-posedness for a dynamical EC collapse | Full Weyssenhoff matter closure unresolved; NO-GO for a solver | Phase 7 added a conditional reduced model |
| 7 | `research/v7-spin-fluid-closure` | `aad6b6d` | `64a8d58` | Reconstruct a conditional statistical-moment spin-fluid theory | Isotropic reduction under explicit assumptions; local matter symbol; CONDITIONAL-GO for the declared model only | Phase 8 tested the dynamical gate and failed it |
| 8 | `research/v8-dynamical-collapse` | `64a8d58` | `5c7a13a` | Decide whether the coupled EC/matter system justifies a dynamical solver | NO-GO; causal-domain warning `q<=w(1+w)rho/2` versus bounce `q>(1+3w)rho/4` | Phase 9 reconstructed the warning independently |
| 9 | `research/v9-causal-bounce-investigation` | `5c7a13a` | `b4ee633` | Can a defensible matter model reach a nonsingular bounce? | Decision A for the selected model: no common causal/acceleration point for `0<=w<1`; no alternative defensible bounce established | Phase 10 confirms with scope qualifications |

## 2. Phase 1 — production baseline

```text
commits:   86391cd baseline, 3ae8800 physics, 6d7c8ab UI, e83cb21 validation
scope:     production code and first validation suite
tests:     24 root tests
```

Equations implemented include FLRW, collapse, anisotropic and an effective Einstein–Cartan spin-fluid source. Conventions are `(+---)`, `kappa=8*pi*G/c^4`, and normalized `G=c=hbar=1` where numerical.

The production EC source is

```text
rho_eff = rho - alpha*n_f^2
p_eff   = p   - alpha*n_f^2
alpha   = kappa*(hbar*c)^2/32.
```

Phase 1 established a working numerical model. It did not establish that this source is the unique EC matter reduction, nor that its bounce is physically admissible.

## 3. Phase 2 — first independent audit

Phase 2 reproduced the v1 flat bounce with an independent transcription and `solve_ivp`. It also found that Cubero–Popławski equations (4)–(5) display a different pressure sign and coefficient (`alpha=9*kappa*(hbar*c)^2/16`) from the Popławski 2016/2021 spin-fluid source (`alpha=kappa*(hbar*c)^2/32`, negative pressure correction).

The report correctly used the title *Universe in a black hole in Einstein–Cartan gravity* for arXiv:1410.3881v2. It explicitly called the bounce a conditional numerical result, not evidence for the black-hole-origin hypothesis.

## 4. Phase 3 — reconciliation and implementation decision

Phase 3 established:

* the random-spin/Weyssenhoff branch has `p_eff=p-q` with `alpha_spin=kappa*(hbar*c)^2/32`;
* the Dirac branch has `p_eff=p+q_D` with `alpha_D=9*kappa*(hbar*c)^2/16`;
* the coefficient ratio is 18 only under a common number-density normalization;
* copying the Dirac pressure sign into the Weyssenhoff component laws leaves a `6*H*q_D` continuity residual;
* the flat normalized bounce is numerically stable across solvers and tolerances;
* a full Tolman implementation and exterior match were not yet justified.

Decision: **C**, defer production-model expansion.

## 5. Phase 4 — closed homogeneous prototype

Phase 4 implemented the closed (`k=+1`) homogeneous effective model:

```text
H^2+1/a^2 = (kappa/3)*rho_eff
a_ddot/a = -(kappa/6)*(rho_eff+3*p_eff)
```

with the selected Weyssenhoff source and no-production closure. The constraint becomes

```text
a_dot^2 = -1 + A/a^2 - B/a^4
A = (kappa/3)*rho_ref*a_ref^4
B = (kappa/3)*q_ref*a_ref^6.
```

Turning points are roots of `y^2-A*y+B=0`, `y=a^2`. The lower root is a candidate bounce only if the numerical criteria pass.

Phase 4 correctly called this a homogeneous prototype, not a general inhomogeneous Tolman solution and not a matched black-hole spacetime. It did not establish singularity avoidance.

## 6. Phase 5 — spherical initial data

Phase 5 used

```text
ds^2 = N^2 dt^2 - A^2 dr^2 - R^2 dOmega^2
```

and solved the Hamiltonian constraint in areal gauge. It reported a finite radial slice with local trapped-region diagnostics:

```text
V5-EXP-012/013: 22 trapped samples, min(chi)=-0.04619995
event horizon: NOT_IMPLEMENTED
time evolution: none
```

The report explicitly said this was not a time-evolved collapse, global event horizon, exterior black hole, bounce, or separate universe. Phase 10 independently recomputed the 22 samples and the minimum from the saved CSV columns.

## 7. Phase 6 — closure and well-posedness NO-GO

Phase 6 audited the full covariant Weyssenhoff problem. It identified:

* derivative spin stress;
* separate spin transport;
* possible radial/tangential stress differences;
* heat flux;
* spin-gradient correlations;
* boundary spin flux.

The full matter closure was unresolved, so a dynamical solver was a NO-GO. The Phase 6 independent covariant audit passed its declared geometric/conservation checks with explicit limitations.

A reproducibility issue was later found: the covariant audit is hash-order sensitive in SymPy. This is documented in `09_NUMERICAL_AND_SOFTWARE_AUDIT.md`; it does not change the mathematical outcome.

## 8. Phase 7 — conditional statistical-moment theory

Phase 7 added a conditional isotropic random-spin reduction. Under explicit assumptions (common flow, zero mean spin, isotropic second moment, commuting average, ideal transport, no boundary injection), the scalar source closes and the local matter symbol is

```text
det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The phase correctly labelled this a declared model, not a consequence of spherical symmetry or the full Weyssenhoff theory. It remained a NO-GO for a generic full Weyssenhoff solver.

## 9. Phase 8 — dynamical gate

Phase 8 asked whether the Phase 7 reduced matter block plus the Einstein equations formed a justified dynamical solver. It did not:

* no gauge-fixed coupled evolution system;
* no constraint propagation;
* no dynamic center/boundary data;
* no maintained characteristic domain;
* no selected Riemann–Cartan junction.

Decision: **C / NO-GO** for a solver. It also recorded the analytical warning that the reduced causal bound precedes the positive-acceleration threshold for `0<=w<1`.

## 10. Phase 9 — causal-bounce investigation

Phase 9 independently reconstructed the principal symbol, the causal bound and the acceleration threshold. It concluded:

* the two inequalities are incompatible for `0<=w<1`;
* `w=1` is a degenerate meeting at `W=0`;
* the Dirac branch has no regular bounce for `w>=0`;
* kinetic spin hydrodynamics is blocked;
* anisotropic effective matter is conditional and not equivalent to Weyssenhoff;
* the baby-universe hypothesis is not supported by these models.

Decision: **A**, original model bounce condition incompatible.

## 11. Where a provisional result became too strong

| Phase | Statement | Qualification |
|---|---|---|
| 3/4 | "Bounce" of the homogeneous effective ODE | The `a_b=0.2` example is flat Phase 3; the closed Phase 4 turn has `x>=1/2`. Neither is causal under Phase 9. |
| 5 | Trapped initial region | Local initial data, not a black hole or horizon |
| 7 | Isotropy preservation | Conditional on four explicit assumptions, not derived from spherical symmetry |
| 8 | "Causal-domain restriction" | Matter-block condition, not full EC causality |
| 9 | "No admissible overlap" | Correct for the reduced block; full EC characteristics remain unavailable |

No case was found where a purely numerical observation was presented as a completed physical collapse. The historical reports generally stated their limitations; the main issue is cross-phase shorthand.
