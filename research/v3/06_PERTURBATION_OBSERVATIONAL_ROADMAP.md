# Phase 3 report 06 — Perturbation and observational roadmap

**Status:** roadmap only; no perturbation spectrum, likelihood, or
observational prediction was produced.

## 1. Why the background choice comes first

The two reconciled effective sources have different stress tensors,
coefficients, and conservation closures. A perturbation calculation cannot
start from the v1 scale-factor ODE alone because it would not specify:

* a matter action or a covariant spin tensor;
* whether torsion is retained as an auxiliary variable or eliminated before
  variation;
* the equation of state and entropy/temperature variables;
* fermion-number conservation or production;
* spin-density perturbations and their averaging;
* boundary/transfer conditions at a bounce;
* a matched exterior, if the collapse interpretation is retained.

Selecting an effective background after tuning a desired spectrum would not
resolve these missing definitions.

## 2. Stage A — fix the theory and background

The minimum written specification should:

1. choose the random-spin-fluid or Dirac-spinor branch;
2. state the action, signature, stress tensor, spin tensor, and averaging
   prescription;
3. define `n_f`, temperature, entropy, and any particle-production source;
4. derive the background conservation equations from that same choice;
5. complete the homogeneous/Tolman constraint and boundary audit;
6. state the allowed parameter domain and physical units.

The two branches should be tested independently rather than hidden behind a
single `alpha` parameter.

## 3. Stage B — covariant linearization

Derive scalar, vector, and tensor perturbations from the selected action or
covariant field equations. At minimum this requires:

* gauge-invariant variables and gauge constraints;
* perturbations of energy density, pressure, temperature, and fermion number;
* spin-current and torsion auxiliary perturbations;
* any anisotropic stress, spin–shear coupling, or nonadiabatic pressure;
* regular initial data in the contracting phase;
* an explicit transfer/matching rule through `H=0`;
* checks for ghosts, gradient instabilities, tachyonic growth, and strong
  coupling.

An event where the numerical background changes the sign of `H` is not, by
itself, a perturbation matching prescription.

## 4. Stage C — independent numerical engine

Build the smallest verifiable solver first:

1. a linearized constraint solver on the selected background;
2. GR/zero-spin and zero-shear limits;
3. long-wavelength and subhorizon checks where applicable;
4. independent time-step and state-vector convergence;
5. bounce transfer matrices and failed-mode records;
6. comparison of the GR branch with a trusted Einstein–Boltzmann
   implementation such as CLASS or CAMB.

Only after these tests pass should a Boltzmann hierarchy or a broad parameter
scan be considered. Unstable and failed integrations must remain in the
record.

## 5. Stage D — observables

A claim of observational prediction would require a calibrated mapping from
model parameters to at least:

* primordial scalar and tensor spectra;
* CMB `TT`, `TE`, `EE`, and relevant `BB`;
* CMB lensing;
* matter power spectrum and growth;
* BAO and supernova distances;
* BBN and effective relativistic degrees of freedom;
* gravitational-wave or other early-universe constraints.

Planck 2018 values are reference data within a specified base-ΛCDM
analysis. They are not predictions of the normalized v1 background and must
not be used as an implicit calibration of `rho0`, `n_f0`, or `q0`.

## 6. Statistical protocol

Before any scan:

1. preregister priors and nuisance parameters;
2. define likelihoods, data cuts, and theory-error treatment;
3. sample the complete permitted parameter domain;
4. preserve posterior mass in failed, unstable, and non-bouncing regions;
5. compare with a GR/ΛCDM baseline using the same data;
6. report prior sensitivity and negative/inconclusive outcomes;
7. reserve “compatible” for a quantitative, calibrated test.

## 7. Current negative results

Phase 3 did not calculate a power spectrum, CMB spectrum, growth history,
`sigma8`, calibrated `H0`, a likelihood, or a perturbation transfer through
the bounce. The existing observational comparison remains a normalized
background diagnostic only. Adding perturbation code before the convention,
action, and matching gates are satisfied would create results with no
defined physical provenance.
