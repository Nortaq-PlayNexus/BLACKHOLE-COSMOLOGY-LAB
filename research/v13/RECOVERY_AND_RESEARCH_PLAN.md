# Phase 13 recovery and mathematical research plan

## 1. Control state

```text
starting HEAD:       418cec1
starting branch:     research/v13-constrained-principal-symbol
Zenodo published:    8.0.0, record 25442142
Phase 12 commit:     83e723c
Publication commit:  418cec1
remote:              none configured
push/publish:        not performed in this recovery task
```

The Phase 13 branch is not a completed phase. Its files are untracked and no Phase 13 commit exists.

## 2. Zenodo inventory

All untracked files under `research/zenodo/` were enumerated and hashed. Details are in `recovery/zenodo_inventory.json`.

```text
files enumerated: 67
REPRODUCIBLE_BUILD_ARTIFACT: 53
REQUIRED_EVIDENCE:          10
OBSOLETE_SUPERSEDED:         4
TEMPORARY:                   0
```

Classification rule: categories describe provenance, not permission to delete. Every file is marked `RETAIN`.

Examples:

* Required evidence: the original v2-v4 archive, historical API records, manifests, upload instructions, publication receipts and the controlled browser screenshot.
* Reproducible build artifacts: locally rebuilt archive parts, stage bundles, build/upload scripts and their manifests.
* Obsolete/superseded: the single-file v2-v10 archive, the single-file metadata/manifest, and the intermediate v2 draft record. They are retained for provenance.
* No file was deleted or renamed.

## 3. Phase 13 recovery

Only three files existed when the Phase 13 attempt was interrupted:

```text
research/v13/artifacts/preservation_pre_receipt.json
research/v13/validation/run_phase13_validation.py
research/v13/verification/independent_phase13_audit.py
```

### Completed

* Branch created from `83e723c`.
* Pre-preservation receipt written with the starting HEAD and protected manifest hashes.
* Standalone symbolic audit written and executed: **11 checks, PASS, no failures**.
* The audit established controlled facts about constraint/gauge removal of the Phase 12 Jordan block, naive constraint substitution, known hyperbolic and defective controls, the Frenkel spin count and a naive degree-of-freedom count.

### Incomplete

* `validation/run_phase13_validation.py` was adapted from Phase 12 but was not executed.
* No Phase 13 artifacts, SHA-256 manifest, source bibliography, experiment register or test suite exist.
* No Phase 13 report suite exists beyond this recovery document.
* No Phase 13 commit exists.

### Unstarted

* Complete gravitational-matter-spin principal symbol.
* Constraint algebra and gauge reduction of the full system.
* Jordan-chain analysis in the fully constrained formulation.
* Symmetrizer or strong-hyperbolicity proof.
* Direction-dependent and parameter-dependent tests.
- Final Phase 13 scientific decision.

## 4. Commit integrity

```text
83e723c exists: yes
83e723c subject: research(v12): audit spin covariance and strong hyperbolicity
83e723c ancestor of HEAD: yes

418cec1 exists: yes
418cec1 subject: docs(zenodo): record version 8.0.0 publication
418cec1 ancestor of HEAD: yes
```

## 5. Manifest verification

```text
Phase 11 SHA-256 manifest: 24 files, PASS, no hash failures
Phase 12 SHA-256 manifest: 24 files, PASS, no hash failures
```

The Phase 11 and Phase 12 evidence remains intact.

## 6. Remote configuration

`git remote -v` and the remote configuration are empty. No GitHub remote is configured in this working copy. No remote URL was invented and nothing was pushed.

## 7. Published-research preservation

No published report, production file, historical manifest or Zenodo file was modified during this recovery task. The only new files are this report and the Zenodo inventory under `research/v13/recovery/`.

## 8. Phase 13 mathematical research plan

The objective is to decide whether the Phase 12 zero-speed Jordan block is a genuine obstruction of the constrained physical Einstein–Cartan–Weyssenhoff system or an artifact of an unconstrained variable choice.

### Step 1 — variable and equation inventory

Identify, with provenance:

* gravitational variables: lapse, shift, spatial metric, extrinsic curvature or equivalent first-order variables;
* gauge variables and gauge conditions;
* matter variables: `rho`, `p`, `n_f`, `u^a`;
* spin variables: `S_ab` with the Frenkel condition;
* covariance variables: `sigma_s^2` and `Pi_ij`;
* torsion variables and their algebraic elimination;
* constraints: Hamiltonian, momentum, matter, spin and torsion;
* constitutive relations and equations of state.

For each equation mark: derived from the action, derived from a conservation identity, or assumed phenomenologically.

### Step 2 — full principal symbol

Linearize the governing equations and retain only the highest derivative terms. Assemble

```text
M_t partial_t X + M_x partial_x X = 0
```

or the corresponding multidirectional `M(k)` form. Include metric, fluid, spin, covariance, constraint and gauge rows. Record every eliminated variable and every gauge choice.

Compare the full symbol to:

* the Phase 11 reduced matter block;
* the Phase 12 covariance block;
* the Phase 13 controlled matrices.

### Step 3 — constraint algebra

Classify each constraint as first-class, second-class, gauge-generating or physical. Compute the constraint propagation equations. Determine which apparent Jordan chains lie along gauge orbits and which descend to the physical quotient.

A constraint that is merely substituted into one equation is not propagated; Phase 13's audit already shows that this can change the spectrum.

### Step 4 — Jordan-chain analysis

For every zero-speed eigenvalue:

* algebraic multiplicity;
* geometric multiplicity;
* Kronecker/Jordan block sizes;
* whether each chain is gauge, constraint, or physical;
* dependence on background spin, covariance, wave direction and transport parameters.

Use explicit symbolic examples, not generic matrix assertions.

### Step 5 — strong hyperbolicity

Establish, in order:

1. reality of all eigenvalues;
2. completeness of eigenvectors on the constrained quotient;
3. uniform boundedness of the eigenvector matrix over wave directions;
4. existence of a positive-definite symmetrizer, or an equivalent energy estimate;
5. constraint propagation and preservation.

Real eigenvalues alone are not enough. A weakly hyperbolic system with a Jordan block is not strongly hyperbolic.

### Step 6 — formulation and gauge sensitivity

Repeat the analysis in at least two admissible formulations or gauges. Determine whether any defect is:

* intrinsic;
* gauge;
* variable-choice;
* a consequence of an incomplete constraint treatment;
* a consequence of an insufficient matter closure.

Do not call a gauge-dependent counterexample a physical pathology.

### Step 3/Step 7 validation

* Independent symbolic verifier written separately.
* Known hyperbolic controls (wave, Maxwell-like, vacuum GR gauge).
* Deliberately defective Jordan controls.
* Constraint-preserving and constraint-violating negative controls.
* Randomized admissible parameter tests with recorded seeds.
* Regression against Phases 11 and 12.
* All historical suites unmodified.

## 9. Decision points

```text
A. Strong hyperbolicity established under explicit conditions.
B. Strong hyperbolicity fails in the fully constrained formulation.
C. Depends on formulation or closure.
D. Insufficient information.
```

No decision is made in this recovery report. The existing Phase 13 audit is a controlled-matrix result only; it does not establish the physical constrained case.

## 10. Stop point

This report stops before implementing the full principal-symbol analysis. No new scientific result is claimed in the recovery step.
