# Phase 3 report 07 — Implementation decision

**Final classification: C**

## 1. Decision key

For this phase the requested A/B/C choices are defined as:

* **A — proceed with full implementation:** add the full Tolman
  Einstein–Cartan collapse, matching, and downstream physics now.
* **B — proceed with a limited new model:** add at least the
  paper-faithful homogeneous Tolman specialization as a research model while
  explicitly deferring matching and perturbations.
* **C — defer production-model expansion:** preserve v1 and add no new
  production physics until the convention, action/closure, and boundary
  specification is approved.

The result is **C**.

## 2. Reasons for C

The Phase 3 work establishes useful facts:

* the v1 random-spin-fluid equations are independently reproducible;
* the Cartan-to-spin-fluid coefficient reduction is algebraically
  consistent;
* the normalized bounce is stable across independent solvers and
  tolerances;
* the displayed positive-pressure/`9/16` equations belong to a distinct
  Dirac-spinor reduction;
* swapping that pressure sign into the v1 component laws violates effective
  continuity;
* the cited Tolman paper supplies a homogeneous specialization but not a
  completed exterior/junction specification;
* a perturbation/observation pipeline needs an action-level closure.

Those results are sufficient to protect v1 and correct its provenance
language. They are not sufficient to select one source branch for a new
production model or to claim a collapse-to-baby-universe match.

## 3. Rejected alternatives

### A — rejected

Full Tolman implementation would encode unapproved choices for radial
regularity, initial profiles, surface conditions, torsion boundary data,
horizon semantics, and exterior matching. It would risk turning a
paper-faithful ansatz into an unsupported validated model.

### B — deferred, not denied

A homogeneous Tolman research prototype is technically feasible and is the
next possible implementation lane. It is deferred because it still needs a
written choice of effective matter branch, thermodynamic closure, surface
interpretation, and validation limits. This report does not treat feasibility
as approval.

## 4. Required v2 specification gate

Before changing production physics, approve a versioned specification that
states:

1. exact source convention and matter action/spin tensor;
2. definition and evolution of `n_f`, temperature, entropy, and particle
   production;
3. metric signature, units, coordinate gauge, and parameter calibration;
4. whether the target is the homogeneous Tolman specialization or a general
   radial initial-boundary-value problem;
5. center, surface, and initial conditions;
6. exterior metric or explicit interior-only scope;
7. Riemann–Cartan junction and torsion/spin boundary conditions;
8. thin-shell/flux policy;
9. apparent/trapped/event-horizon definitions;
10. GR dust, zero-spin, closed-FLRW, conservation, constraint, resolution,
    and independent-reference tests;
11. later perturbation action, variables, bounce transfer rule, and
    observational likelihood plan.

## 5. Allowed work after this decision

The following are allowed without changing v1:

* source and equation audits under `research/v3/`;
* independent symbolic and numerical tests;
* a separately labelled prototype in a later approved phase;
* specification and test-fixture drafting;
* preservation of negative and unresolved results.

The following remain out of scope:

* replacing the v1 coefficient or pressure sign;
* calling the homogeneous bounce a black-hole collapse result;
* implementing a full Tolman match;
* adding perturbation or observational predictions;
* pushing the branch remotely.

## 6. Final status

**Audit complete; production implementation deferred.** The branch contains
the seven reports, independent scripts, generated artifacts, and tests. The
v1 branch and production files remain protected.
