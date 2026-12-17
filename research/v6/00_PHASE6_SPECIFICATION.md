# Phase 6 — dynamical inhomogeneous Einstein–Cartan collapse

**Project:** `BLACKHOLE-COSMOLOGY-LAB`
**Branch:** `research/v6-dynamical-ec-collapse`
**Starting Phase 5 HEAD:** `a71006c4dc1bc5bd4f64f6d267fe4342c8c057b7`
**Model identifier:** `V6-DYNAMICAL-INHOMOGENEOUS-EC-GATE-1`
**Decision:** **NO-GO**

## 1. Mission

Phase 6 asks whether the Phase 5 regular spherical initial slices can be
extended to an actual radially inhomogeneous Einstein–Cartan collapse
evolution containing the audited random-spin/Weyssenhoff fluid.

The scientific gate is deliberately prior to numerical implementation. A
numerical trajectory is not evidence of a physical collapse unless the
covariant matter equations, constraints, gauge, boundary data, and
well-posedness properties have first been established.

## 2. Preservation boundary

The Phase 5 repository state was verified before this phase:

* current HEAD was `a71006c`;
* historical v1, v3, v4, and v5 tests passed;
* v4 and v5 artifact manifests passed;
* `pip check` and compilation passed;
* pre-existing untracked `research/zenodo/` files were not modified.

Phase 6 changes are isolated under `research/v6/`. No GUI, production code,
historical report, or remote repository is changed.

## 3. Selected convention

Only the audited random-spin/Weyssenhoff branch is considered:

```text
s^2       = (hbar*c*n_f)^2/8
q         = kappa*s^2/4 = kappa*(hbar*c)^2*n_f^2/32
rho_eff  = rho - q
p_eff    = p - q
```

The minimally coupled Dirac-spinor branch with `p_eff=p+q` and
`alpha=9*kappa*(hbar*c)^2/16` is not substituted or used as a coefficient
option.

The signature is `(+---)`, `kappa=8*pi*G/c^4`, and normalized demonstrations
use `G=c=hbar=1`. The Levi–Civita curvature convention is the one recorded in
the Phase 5 independent derivation.

## 4. Hard scientific gate

The gate required:

1. an exact Cartan/torsion equation and source convention;
2. a covariant Weyssenhoff spin tensor and Frenkel condition;
3. a transport equation for the spin sector;
4. radial and tangential effective stresses and any heat flux;
5. matter and spin conservation;
6. a compatible spherical initial-value formulation;
7. characteristic or other well-posedness evidence;
8. center and outer-boundary conditions.

The first two gravitational/matter ingredients and the scalar homogeneous
reduction are established under the cited assumptions. The full
inhomogeneous matter closure is not.

## 5. Gate result

**NO-GO:** the scalar Phase 5 relation `q=q(n_f)` is a conditional local
isotropic-average closure. It does not establish that the full Weyssenhoff
spin-current transport preserves:

* zero mean spin;
* isotropic spin correlations;
* vanishing spin-derivative terms;
* equal radial and tangential effective pressures;
* zero heat flux;
* compatible surface spin flux.

The inspected Weyssenhoff dynamics contains a spin-derivative contribution to
the effective stress and a separate spin-transport equation. No
action-level/kinetic prescription was selected that reduces those equations to
the Phase 5 scalar closure during radial evolution.

## 6. Authorized Phase 6 scope

The phase therefore contains only:

* a source and equation audit;
* an equation inventory and closure-deficit record;
* independent symbolic checks of established identities;
* independent reproduction of the Phase 5 trapped initial slice;
* blocked experiment configurations;
* reports and machine-readable artifacts.

No `research/v6/engine/` evolution solver is created. This is intentional:
adding a method-of-lines implementation before the gate passes would be a
fictional dynamical model.

## 7. Scientific classification vocabulary

The reports use:

* **VERIFIED** — independently reproduced under stated assumptions;
* **SUPPORTED** — consistent with evidence but not independently established
  in full;
* **CONDITIONAL** — depends on an explicit additional assumption;
* **UNRESOLVED** — insufficient mathematical or numerical evidence;
* **REJECTED** — contradicted by the equations or validation;
* **NOT TESTED** — not investigated because the gate blocked implementation.

The final verdict is in `12_PHASE6_FINAL_SCIENTIFIC_VERDICT.md`.
