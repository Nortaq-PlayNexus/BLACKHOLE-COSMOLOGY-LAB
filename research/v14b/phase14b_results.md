# Phase 14B results

## Overall decision

### **UNRESOLVED**

The variational matter model could not be completely reconstructed from the accessible full texts. The project’s transport equation is structurally confirmed against BHL Eq. (29), but its normalization and derivative convention are not proven identical. The random-spin effective source remains a statistical reduction.

This is not a NO-GO for Einstein–Cartan theory.

## Gate summary

| Gate | Result | Explanation |
|---|---|---|
| GATE 1: complete variational matter model reconstructed? | **UNRESOLVED** | Obukhov–Korotky and Ray–Smalley full texts were unavailable. BHL and the 2022 PN paper were inspected, but they are not substitutes for the variational sources. |
| GATE 2: reproduces project transport equation? | **PASS WITH QUALIFICATIONS** | The project equation matches BHL Eq. (29) term by term under the standard antisymmetrization convention. Derivative convention and variational order remain unresolved. |
| GATE 3: reproduces random-spin normalization and effective density/pressure? | **CONDITIONAL** | The project’s `s^2=(hbar*c*n_f)^2/8` is a Popławski statistical average. BHL display `kappa*S^2`, different from the project’s `kappa*s^2/4` unless the spin normalizations differ. No conversion is established. |
| GATE 4: unaveraged matter evolution system closed? | **UNRESOLVED** | BHL gives a source-grounded effective system, but the project’s full closure, thermodynamics, boundary and constraint algebra are not implemented. |
| GATE 5: reproducible matter-sector principal symbol derived? | **UNRESOLVED** | The zero-background-spin matter block factorizes, but the nonzero-spin and constrained sectors are not derived. |

## What is established

**FACT**

* The project transport equation is structurally the BHL Eq. (29) equation.
* BHL Eq. (24) has the same derivative-stress structure recorded by the project.
* BHL’s effective source uses `rho_s=rho-kappa*S^2`, `p_s=p-kappa*S^2`.
* The 2022 PN paper uses EC conservation laws with separate energy-momentum and spin equations.
* The Frenkel condition leaves three independent spatial spin components.

**CONDITIONAL RESULT**

* At zero background spin, the matter principal block factorizes into the acoustic polynomial and zero-speed spin modes.
* The project’s scalar `q` normalization is internally consistent with its chosen `s^2`, but not shown to equal BHL’s `S^2` normalization.

**UNRESOLVED**

* Full Obukhov–Korotky action and equations.
* Full Ray–Smalley action and equations.
* Exact normalization conversion between BHL and the project.
* Whether the project transport equation uses the full Riemann–Cartan or torsion-eliminated derivative.
* Constraint algebra and gauge-fixed EC evolution.
* Full matter–gravity principal symbol.

## Literature access limitation

The IOP PDF endpoint for Obukhov–Korotky returned an HTML access page, and the Ray–Smalley NTRS record did not expose a full-text PDF. No equation numbers or page references for those papers are claimed.

## Next highest-value step

Obtain the full Obukhov–Korotky and Ray–Smalley texts through a library or publisher access, then reconstruct their actions and compare normalizations. Without that, the project can only proceed with a clearly labelled BHL-based effective model, not with a claim that it is the full variational Weyssenhoff theory.

## Reproducibility

The source register is `sources/source_register.json`. The comparison uses the full-text BHL and 2022 PN HTML pages retrieved on 2026-12-20; no historical artifact was modified.
