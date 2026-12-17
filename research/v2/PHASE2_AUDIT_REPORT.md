# BLACKHOLE COSMOLOGY LAB — Research Phase 2

## Independent validation and feasibility audit

**Date:** 2026-12-17  
**Branch:** `research/v2-independent-validation`  
**Baseline:** v1.0 commit `e83cb21` on `development/v1-implementation`  
**Scope:** audit first; no major model implementation performed

## 1. Executive conclusion

The v1 Einstein–Cartan bounce is numerically reproducible **for the
Popławski effective spin-fluid convention** used by the code:

```text
rho_eff = rho - alpha*n_f^2
p_eff   = p   - alpha*n_f^2
alpha   = kappa*(hbar*c)^2/32
s^2     = (hbar*c*n_f)^2/8
```

An independent transcription and direct `scipy.integrate.solve_ivp`
integration reproduced the v1 event time, bounce scale factor, and
acceleration. The result is a conditional numerical result, not evidence that
Einstein–Cartan cosmology or the black-hole-origin hypothesis is physically
confirmed.

The audit also found a **material source-convention discrepancy** that must be
resolved before v2 presents the cited publications as one unified derivation:
Cubero & Popławski (2020), arXiv:1906.11824, displays a different effective
pressure sign and coefficient in its equations (4)–(5) than Popławski (2016)
and Popławski (2021). v1 follows the latter convention, not both conventions.
The v1 implementation is therefore preserved unchanged, while its combined
provenance claim is marked for correction in v2.

The full Tolman-metric collapse model is feasible as a staged research
project, but a complete implementation cannot honestly be called validated
until radial regularity, initial data, surface conditions, horizon
classification, and Einstein–Cartan junction conditions are specified. A
consistent collapse-to-expanding-interior match has **not** been established
by this audit.

No perturbation or observational prediction code should be added until a
background action/matter convention and a perturbation prescription are
fixed. The roadmap below is a plan, not a result.

## 2. Baseline protection

The branch was created from the clean v1.0 tip:

```text
e83cb21 validation: add independent checks, sweeps, and final UI refinements
```

No files in `core/`, `app/`, `database/`, or the v1 experiment engine were
modified for this audit. The only current research artifacts are this report
and the independent reproduction under `research/v2/`.

The v1 regression suite still reports:

```text
24 passed, 14 dependency deprecation warnings
```

The warnings originate in the installed Matplotlib/PyParsing dependency
stack; they are not scientific validation failures.

## 3. Audited source record

### 3.1 Sources used for the effective bounce equations

1. **Popławski (2016), “Universe in a black hole in Einstein–Cartan
   gravity,” Astrophysical Journal 832, 96, arXiv:1410.3881.**
   The inspected HTML version gives the effective spin-fluid equations in
   equations (9)–(12), including the random-spin average
   `s^2=(hbar*c*n_f)^2/8`, the coefficient
   `alpha=kappa*(hbar*c)^2/32`, and the same negative correction to density
   and pressure.
   * https://arxiv.org/html/1410.3881v2
   * https://doi.org/10.3847/0004-637X/832/2/96

2. **Popławski (2021), “Gravitational collapse of a fluid with torsion into a
   universe in a black hole,” JETP 132, 374, arXiv:2008.02136.**
   Equation (1) repeats the same effective density/pressure convention.
   Equations (2)–(14) give the Tolman-metric collapse system; equations
   (22)–(30) derive the homogeneous spin-fluid specialization and reduced
   scale-factor equation.
   * https://arxiv.org/html/2008.02136v2
   * https://doi.org/10.1134/S1063776121030092

3. **Cubero & Popławski (2020), “Analysis of big bounce in Einstein–Cartan
   cosmology,” CQG 37, 025011, arXiv:1906.11824.**
   This source was inspected because v1 lists it as an effective-fluid
   cross-check.
   * https://arxiv.org/html/1906.11824v1
   * https://doi.org/10.1088/1361-6382/ab5cb9

4. **Popławski (2021), “A nonsingular, anisotropic universe in a black hole
   with torsion and particle production,” GRG 53, 18, arXiv:2007.11556.**
   This source is relevant to the shear, Kantowski–Sachs limitation, and
   particle-production roadmap, not a direct validation of the homogeneous
   v1 bounce.
   * https://arxiv.org/html/2007.11556v2
   * https://doi.org/10.1007/s10714-021-02790-7

5. **Planck Collaboration (2020), “Planck 2018 results. VI. Cosmological
   parameters,” A&A 641, A6, arXiv:1807.06209.**
   This supplies observational reference constraints, not a prediction for
   the v1 background ODE.
   * https://arxiv.org/abs/1807.06209
   * https://doi.org/10.1051/0004-6361/201833910

6. **SciPy `solve_ivp` API documentation.**
   Its event semantics state that roots are found from sign changes over
   solver steps; multiple crossings within one step can be missed. This is
   relevant to interpreting an event as a candidate diagnostic rather than a
   physical proof.
   * https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html

### 3.2 Source-convention discrepancy

The inspected Cubero–Popławski paper states in its equations (4)–(5):

```text
epsilon_tilde = epsilon - alpha*n_f^2
p_tilde       = p + alpha*n_f^2
alpha         = (9/16)*kappa*(hbar*c)^2
```

The inspected Popławski 2016 and 2021 sources state instead:

```text
epsilon_tilde = epsilon - alpha*n_f^2
p_tilde       = p - alpha*n_f^2
alpha         = (1/32)*kappa*(hbar*c)^2
```

These are not interchangeable coefficient/sign choices. They imply different
continuity relations and different acceleration equations. The difference
may reflect different matter/spin-tensor conventions or approximations, but
this audit does not infer equivalence without a derivation. v1's
`core/equations/einstein_cartan.py` agrees with the Popławski 2016/2021
convention and does not implement the Cubero–Popławski convention.

**Audit disposition:** provenance inconsistency confirmed; no v1 source code
was changed. v2 should represent the conventions as separate named models or
remove the unsupported cross-check wording after a reviewed reconciliation.

## 4. Independent re-derivation of the v1 convention

The following derivation is the one actually audited numerically. It is in
normalized units with `G=c=hbar=1`, `kappa=8*pi`, and a dimensionless
normalized scale factor.

### 4.1 Effective source

For random spin orientation, use

```text
s^2 = n_f^2/8
q   = kappa*s^2/4 = (kappa/32)*n_f^2 = alpha*n_f^2.
```

For conserved fermion number and separately conserved radiation:

```text
n_f(a) = n_f0*(a/a0)^(-3)
rho_r(a) = rho_r0*(a/a0)^(-4)
p_r(a) = rho_r(a)/3
q(a) = alpha*n_f(a)^2
```

The Popławski convention then gives

```text
rho_eff(a) = rho_r(a) - q(a)
p_eff(a)   = p_r(a)   - q(a).
```

### 4.2 Constraint and evolution equations

For the flat, zero-cosmological-constant v1 experiment:

```text
H^2       = kappa*rho_eff/3
adot      = a*H
addot/a   = -kappa*(rho_eff + 3*p_eff)/6
```

The code's second-order ODE is therefore

```text
d(a)/dt       = adot
d(adot)/dt    = a*[-kappa*(rho_eff + 3*p_eff)/6].
```

The independently derived conservation identity is

```text
d(rho_eff)/dt + 3*H*(rho_eff + p_eff) = 0.
```

It follows because `d(rho_r)/dt=-4*H*rho_r` and
`d(q)/dt=-6*H*q`. The two spin terms cancel exactly in the effective
continuity equation.

### 4.3 Analytic bounce check for the selected default

For the v1 default:

```text
a0 = 1
rho_r0 = 1
q0 = alpha*n_f0^2 = 0.04
k = Lambda = 0
adot0 = -sqrt[kappa*(1 - 0.04)/3]
```

At `H=0`, the flat Friedmann constraint gives `rho_r=q`, hence

```text
a_b = a0*sqrt(q0/rho_r0) = 0.2.
```

At this point `p_eff=-2*rho_r/3`, so

```text
addot/a = kappa*rho_r/3 > 0.
```

The positive acceleration confirms a local minimum of `a` for this
homogeneous ODE. It does not confirm a regular Einstein–Cartan spacetime,
the validity of the spin-fluid approximation, or a black-hole origin.

### 4.4 Units and coefficient audit

The normalized code uses:

```text
G = 1
c = 1
hbar = 1
kappa = 25.132741228718345
alpha = 0.7853981633974483
```

Within that normalization, `kappa*rho` and `H^2` have inverse-length-squared
units, `a` is dimensionless, and `n_f` is a normalized inverse-volume
quantity. The coefficient reduction from `s^2` to `alpha*n_f^2` is
algebraically correct for the Popławski convention.

This is not an SI calibration. In particular, the v1 number `rho_r0=1` and
the selected `q0=0.04` are normalized experiment parameters, not measured
energy densities or a derived physical fermion abundance.

### 4.5 Initial-condition and constraint audit

The default initial condition is constructed from the flat Friedmann
constraint, with the negative branch selected to represent contraction. It
does not use the source's physical temperature or black-hole mass scales.
The model API permits a user-supplied velocity that is inconsistent with the
constraint; such a configuration should be classified by its residual rather
than silently repaired. The default itself is consistent.

## 5. Independent numerical reproduction

The independent implementation is:

```text
research/v2/independent_ec_audit.py
```

It imports no `core` module. It independently defines the source terms,
second-order ODE, events, analytic bounce, continuity residual, and
constraint residual, then calls SciPy directly.

Command:

```powershell
.\.venv\Scripts\python.exe research\v2\independent_ec_audit.py `
  --output research\v2\audit_artifacts\independent_ec_reproduction.json
```

### 5.1 Direct reproduction result

| Quantity | Independent result |
|---|---:|
| Solver | DOP853 |
| `rtol`, `atol` | `1e-10`, `1e-12` |
| Solver status | success, status 0 |
| Function evaluations | 1313 |
| Initial constraint residual | `1.78e-15` |
| Analytic bounce `a_b` | `0.2` |
| Detected bounce time | `0.18509730966402893` |
| Detected bounce `a` | `0.20000000000063267` |
| Bounce `a` absolute error | `6.33e-13` |
| Bounce velocity | `-1.33e-15` |
| Bounce acceleration | `1047.197551173409` |
| Exact continuity residual maximum | `6.14e-12` |
| Constraint residual maximum | `3.71e-7` |
| Scale-floor events | `0` |

The v1 model path independently run with the same default configuration
returned the same bounce time, bounce state, and acceleration. Its validation
report was `PASS`, with a relative constraint residual of approximately
`4.01e-9`. This is a reproduction of numerical behavior, not an independent
confirmation of the physical assumptions.

### 5.2 Solver cross-check

The same independent equations were integrated with four solver choices,
without changing the model:

| Method | Bounce time | Bounce `a` | Max constraint residual | Status |
|---|---:|---:|---:|---|
| RK45 | `0.18509730966158622` | `0.19999999999620016` | `8.09e-7` | success |
| DOP853 | `0.18509730966402893` | `0.20000000000063267` | `3.71e-7` | success |
| Radau | `0.18509730966225285` | `0.19999999999986046` | `4.81e-8` | success |
| BDF | `0.18509730934818000` | `0.20000000005890530` | `5.52e-6` | success |

The event time spread is below `3.2e-10` in normalized time. BDF has a larger
constraint residual than the other methods but still reaches the requested
interval successfully under this configuration. This cross-check supports
numerical reproducibility of the ODE, not uniqueness of the physical model.

## 6. Priority 2 — Tolman-metric collapse feasibility

### 6.1 What the cited collapse paper actually supplies

Popławski (2021), arXiv:2008.02136, starts from the Tolman metric

```text
ds^2 = exp(nu)c^2 dTau^2
       - exp(lambda)dR^2
       - exp(mu)(dtheta^2 + sin^2(theta)dphi^2).
```

For homogeneous pressure, the paper uses a synchronous comoving gauge and
sets `r=exp(mu/2)`, giving

```text
ds^2 = c^2 dTau^2 - exp(lambda)dR^2 - r^2 dOmega^2.
```

Its equations (7)–(11) provide the radial/time system and first integrals,
including

```text
exp(lambda) = r'^2/(1+f(R))

rdot^2 = f(R) + (kappa/r)*integral_0^R(rho_eff*r^2*r') dR.
```

The spin-fluid thermodynamic relation is given in equations (22)–(24).
The paper then makes the special homogeneous ansatz

```text
f(R) = -sin^2(R)
r(Tau,R) = a(Tau)*sin(R)
```

and obtains equations (25)–(30), including `a^3*T^3=constant` without
particle production and the reduced closed-universe equation

```text
adot^2 + 1 =
  (kappa/3) * [
      h_star*T0^4*a0^4/a^2
      - alpha*h_nf^2*T0^6*a0^6/a^4
  ].
```

### 6.2 Feasibility assessment

There are three different scopes that must not be conflated:

1. **v1 reduced ODE:** one homogeneous scale factor plus a radius diagnostic.
   This is already implemented and explicitly labelled reduced.
2. **Paper-faithful homogeneous Tolman specialization:** retain `R`,
   `r=a(Tau)sin(R)`, `lambda=2 log(a)`, surface radius/mass relations,
   radial regularity, and horizon diagnostics. This is a feasible next
   implementation and is the recommended first v2 model.
3. **General inhomogeneous Tolman/Einstein–Cartan collapse:** evolve radial
   profiles and the arbitrary functions in the Tolman construction, enforce
   center and surface conditions, and solve the coupled radial/time system.
   This is a substantially larger initial-boundary-value problem. It should
   not be represented as a small extension of the current FLRW class.

A paper-faithful homogeneous specialization can be independently tested
against the source's reduced equation and the spinless Oppenheimer–Snyder/
closed-FLRW limit. A general model cannot be accepted until it also passes:

* regular center conditions (`r=0`, finite density, finite curvature, no
  shell crossing);
* `r'>0` and `1+f(R)>0` where required by the coordinate gauge;
* positive raw thermodynamic density and a clearly documented interpretation
  of any negative effective density;
* conservation and Hamiltonian/Einstein constraint residuals;
* zero-spin/GR and pressureless analytic limits;
* independent radial-resolution and time-resolution convergence;
* event-horizon versus apparent-horizon distinction;
* a reviewed surface/junction treatment.

**Decision:** feasible in staged form; not safe to implement as a claimed
“full Tolman solution” before the surface and matching specification is
approved.

## 7. Priority 3 — Collapse-to-expanding-interior matching

### 7.1 What can be said from the homogeneous ansatz

For the paper's homogeneous ansatz, the same positive `a(Tau)` can describe
contraction, a turning point, and expansion if the ODE remains regular and
`a` never reaches zero. In that limited sense, no separate numerical
matching surface is required at the bounce: it is a continuation of one
interior solution.

That statement is weaker than matching a black-hole interior to a parent
exterior or proving that the post-bounce region is a complete closed
universe.

### 7.2 Unresolved boundary problem

The collapse paper relates the surface mass to a Schwarzschild radius and
uses an event-horizon criterion, but those relations do not by themselves
constitute a complete Darmois–Israel junction calculation for a
spin-fluid boundary. A no-surface-layer matching requires continuity of the
induced metric and extrinsic curvature. For an ordinary perfect-fluid
interior matched to vacuum, the boundary pressure/normal flux condition is
also central. A homogeneous relativistic pressure generally does not vanish
at a finite surface.

In Einstein–Cartan theory, the effective stress tensor and the torsion/spin
current boundary behavior must be derived together. The audit did not find a
source-backed v1-ready condition that proves a smooth match for the
homogeneous nonzero-pressure sphere to a Schwarzschild exterior.

Possible future formulations, each requiring separate equations, are:

* a pressure profile that reaches the required boundary condition;
* a finite transition layer or surface stress;
* a nonvacuum or radiating exterior;
* a restricted interior-only study with the exterior treated only as a
  specified mass/horizon background.

None is selected automatically. The appropriate result at this stage is
**INCONCLUSIVE / NOT IMPLEMENTED**, not a favorable match.

### 7.3 Required matching audit before implementation

1. State the interior and exterior metrics and signature conventions.
2. Define the boundary hypersurface and its evolution.
3. Derive first and second fundamental forms on both sides.
4. Include the effective EC stress and torsion/spin boundary terms.
5. Decide whether a thin shell or flux is allowed.
6. Distinguish apparent, trapped, and global event horizons.
7. Verify the GR dust limit against Oppenheimer–Snyder matching.
8. Verify that the post-bounce continuation does not introduce a
   distributional curvature or an untracked surface source.

## 8. Priority 4 — perturbation and observational roadmap

This section is a research plan only. No perturbation spectrum, likelihood,
or observational preference is produced by v2 audit work.

### Stage A — fix the background theory

* Choose one source convention and state the matter action/spin tensor.
* Decide whether torsion is algebraically eliminated or retained as an
  auxiliary field in the perturbation derivation.
* Specify the equation of state, fermion-number evolution, temperature
  evolution, particle-production law, and any entropy source.
* Complete the background constraints and matching before perturbing.

### Stage B — derive perturbations

* Derive scalar, vector, and tensor perturbations from the selected action or
  covariant field equations rather than perturbing only the background ODE.
* Specify gauge-invariant variables and gauge constraints.
* Include perturbations of the spin density/fermion number and any torsion
  auxiliary variables.
* Determine whether anisotropic stress, non-adiabatic pressure, or
  spin-shear couplings are present.
* Derive regular initial conditions and a well-defined transfer prescription
  through the bounce. A numerical sign change in `H` is not itself a
  perturbation matching rule.
* Check ghost, gradient, tachyonic, and strong-coupling conditions in every
  claimed parameter region.

### Stage C — numerical perturbation engine

* Build an independent linearized constraint solver before adding a
  Boltzmann hierarchy.
* Validate the perturbation equations in GR, zero-spin, zero-shear, and
  long-wavelength limits.
* Compare a standard GR branch against a trusted Einstein–Boltzmann code such
  as CLASS or CAMB.
* Add adaptive integration across the bounce, transfer matrices, and
  resolution/convergence reports.
* Keep all parameter combinations, failed integrations, and unstable modes;
  do not optimize only for a favorable spectrum.

### Stage D — observables and statistical analysis

At minimum, a claim of observational prediction would require calibrated
outputs for:

* CMB temperature and polarization spectra (`TT`, `TE`, `EE`, and where
  relevant `BB`);
* CMB lensing;
* matter power spectrum and growth;
* BAO and supernova distance relations;
* primordial scalar/tensor spectra and spectral indices;
* BBN and effective relativistic degrees of freedom;
* gravitational-wave or other early-universe constraints where applicable.

The Planck 2018 values (`H0`, `Omega_m`, `sigma8`, and the acoustic scale)
are reference data within a specified base-ΛCDM analysis. They cannot be
treated as predictions of the v1 background or used to tune a bounce
parameter without a mapping from model parameters to a full likelihood.

The statistical protocol should be:

1. pre-register priors and nuisance parameters;
2. define the likelihood and data cuts before scanning;
3. sample the complete permitted parameter space;
4. report posterior mass, failed/unstable regions, and prior sensitivity;
5. compare against a baseline ΛCDM model with the same data;
6. report negative, inconclusive, and tension outcomes;
7. reserve “compatible” for a quantitatively defined, calibrated test.

## 9. Findings and gates

| Priority | Finding | Status |
|---|---|---|
| 1. EC audit | Popławski 2016/2021 convention independently reproduced; source citation conflict with Cubero 2020 recorded | Numerical reproduction complete; provenance correction required |
| 2. Full Tolman EC collapse | Feasible as staged homogeneous specialization; general radial model is an IBVP, not a small ODE extension | Research design only; no implementation |
| 3. Interior matching | Bounce continuation is plausible only for the restricted homogeneous ODE; exterior/junction consistency not established | Inconclusive / not implemented |
| 4. Perturbations/observations | Requires an action-level perturbation derivation and a Boltzmann/likelihood pipeline | Roadmap only |

### Explicit negative results

* The audit did not validate the Cubero–Popławski 2020 convention against the
  v1 convention; it found that the displayed equations differ.
* The audit did not prove a full Tolman solution, a global event horizon, a
  nonsingular spacetime extension, or a smooth exterior match.
* The audit did not calculate particle production, perturbation transfer,
  CMB spectra, `sigma8`, or a calibrated `H0`.
* No parameter scan was used to select a favorable result.

## 10. Recommended next gate

Before major implementation, approve a written v2 model specification that
chooses:

1. the exact EC spin-fluid convention and source set;
2. whether Phase 2A means the paper-faithful homogeneous Tolman
   specialization or the general radial problem;
3. the exterior and junction conditions, including whether surface layers are
   allowed;
4. the validation limits and independent reference solutions;
5. the perturbation/matter action to be used later.

Until those decisions are made, the scientifically correct branch state is
**audit complete, implementation deferred**.
