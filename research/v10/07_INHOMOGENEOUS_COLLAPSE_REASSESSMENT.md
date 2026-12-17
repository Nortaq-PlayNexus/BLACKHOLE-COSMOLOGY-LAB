# Phase 10 — inhomogeneous-collapse reassessment (Phases 5–8)

## 1. Phase 5 initial data

The spherical metric is

```text
ds^2 = N^2 dt^2 - A^2 dr^2 - R^2 dOmega^2.
```

In areal gauge `R=r`, Phase 5 solved the Hamiltonian constraint for `A` and constructed finite radial slices. The local diagnostics are

```text
chi = -g^ab R_a R_b = U^2-V^2
2*m_MS/R = 1-chi
theta_out = 2*(V+U)/R
theta_in  = 2*(V-U)/R.
```

### Independent reproduction

From the saved `v5_exp_012.csv` and `v5_exp_013.csv`:

```text
rows: 401
trapped samples: 22
min(chi): -0.046199950192132994
max chi recalculation error: 0
max null-expansion recalculation error: 0
```

This reproduces the historical count and minimum exactly from the defining formulas.

### What it establishes

* The chosen constraint-solved initial slice contains a local region where both future null expansions are negative.
* The areal-radius and null diagnostics are internally consistent with the saved data.

### What it does not establish

* a black hole;
* an event horizon;
* a time-evolved collapse;
* a bounce;
* a separate universe.

The trapped region lies near the outer part of the slice (`r` about `0.67` to `0.707` in the reproduced data), not at the center.

### `chi<0` is not sufficient for future-trapped

The product identity is

```text
theta_out*theta_in = -4*chi/R^2.
```

`chi<0` makes both expansions have the same sign, but they can both be positive (past-trapped). For example `U=1`, `V=2` gives `chi=-3<0` and both expansions positive. The Phase 5 artifact checks both expansions negative, which is the correct future-trapped diagnostic.

## 2. Phase 6 closure audit

Phase 6 identified the missing tensor information in the full Weyssenhoff source:

* derivative spin stress;
* separate spin transport;
* radial/tangential stress differences;
* heat flux;
* spin-gradient correlations;
* boundary spin flux.

It concluded that the full matter closure is unresolved and a dynamical solver is a NO-GO. That scoping is correct: it is a NO-GO for the claimed full Weyssenhoff evolution, not a theorem that every Einstein–Cartan matter model is ill-posed.

## 3. Phase 7 conditional reduction

Phase 7 added a conditional isotropic statistical-moment model. Its assumptions are explicit:

1. common macroscopic four-velocity;
2. ideal density-level spin transport;
3. zero mean spin orientation;
4. initially isotropic second moment;
5. commuting ensemble average;
6. fixed transported `s^2/n_f^2`;
7. no torque, diffusion, collision polarization or boundary injection;
8. `Q=0` and `p_r=p_t` as ensemble-mean consequences;
9. effective radial conservation;
10. a declared equation of state and hyperbolic domain.

The scalar transport identities follow under these assumptions. Isotropy preservation is conditional, not a consequence of spherical symmetry alone. Boundary polarization and radial evolution remain unresolved.

## 4. Phase 8 dynamical gate

Phase 8 required:

* a coupled gauge-fixed Einstein–matter evolution system;
* independent constraint propagation;
* dynamic center data;
* outer characteristic/boundary data;
* a maintained admissible domain;
* a selected Riemann–Cartan junction.

None was established. The Phase 8 NO-GO for a solver is therefore correct for the investigated model.

## 5. Are the NO-GOs independent or overlapping?

They are distinct layers of the same research programme:

| Phase | NO-GO subject | Independent content |
|---|---|---|
| 6 | full Weyssenhoff matter closure | missing spin-current tensor and derivative stress |
| 7 | generic full Weyssenhoff solver | conditional reduced model only |
| 8 | coupled EC/matter dynamical formulation | missing gauge, constraints, center, boundary, junction |
| 9 | reduced matter causal domain | acoustic mode becomes imaginary before the bounce threshold |

They overlap because all depend on the same spin-fluid lineage. They are not the same finding:

* Phase 6 is a closure problem.
* Phase 8 is a dynamical-formulation problem.
* Phase 9 is a matter-characteristic problem.

A model could in principle fix the closure and still fail the causal bound, or have a different causal structure and still lack a boundary formulation. Phase 10 found no such completed model.

## 6. Findings

**CONFIRMED**

* Phase 5's 22 trapped samples and minimum `chi` reproduce.
* Phase 6's full-Weyssenhoff closure NO-GO is correctly scoped.
* Phase 7's isotropy preservation is conditional.
* Phase 8's coupled-system NO-GO is correctly scoped.

**CONFIRMED WITH QUALIFICATIONS**

* The Phase 5 trapped region is local initial data, not a black hole.
* The Phase 8 and Phase 9 NO-GOs are related but not identical.

**UNRESOLVED**

* A covariant inhomogeneous matter closure.
* A center-to-boundary dynamical formulation.
* A Riemann–Cartan junction.
* A time-evolved trapped region or bounce.

## 7. Verdict

The inhomogeneous-collapse work established spherical initial-data geometry and honest closure limits. It did not establish a collapse, a horizon, a bounce, or a universe formation. The Phase 10 independent recomputation supports the Phase 5 numerical diagnostics and the scoping of the Phase 6–8 NO-GOs.
