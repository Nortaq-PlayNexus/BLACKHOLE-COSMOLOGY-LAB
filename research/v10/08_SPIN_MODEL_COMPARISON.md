# Phase 10 — spin-model comparison

## 1. Comparison rule

Each formulation keeps its own action, coefficient, pressure sign, conservation law and averaging assumptions. A coefficient is never transplanted from one to another.

| Model | Source | Effective source | Conservation | Causal result | Defensible bounce? |
|---|---|---|---|---|---|
| A Weyssenhoff random spin | selected | `rho-q`, `p-q`, `q=kappa*(hbar*c)^2*n^2/32` | raw radiation + number gives effective continuity | `x<=w(1+w)/2` before `x>(1+3w)/4` | no for `0<=w<1` |
| B Dirac spinor | separate | `rho-q_D`, `p+q_D`, `q_D=9*kappa*(hbar*c)^2*n^2/16` | needs its own thermodynamic law | `c_D^2=w+2*x_D` | no regular turn for `w>=0` |
| C kinetic/statistical spin hydro | context | not selected | requires kinetic equation and collision term | not derived | blocked |
| D anisotropic effective matter | phenomenological | `(rho,p_r,p_t,Q)` | two Bianchi identities | requires new constitutive theory | conditional, not equivalent |

## 2. Model A — selected Weyssenhoff reduction

Equations:

```text
rho_eff = rho-q
p_eff   = p-q
q       = alpha*n_f^2, alpha=kappa*(hbar*c)^2/32
W       = (1+w)*rho-2*q
c_s^2   = [w*(1+w)*rho-2*q]/W.
```

Energy conditions:

```text
WEC x<=1
NEC x<=(1+w)/2
SEC x<=(1+3w)/4
DEC x<=(1+w)/2 for 0<=w<=1.
```

The causal bound is stricter than NEC and SEC for `0<=w<1`. At the causal bound all standard conditions hold. The acceleration threshold is the SEC boundary.

Result: no common causal/acceleration point for `0<=w<1`. At `w=1` the meeting is degenerate at `W=0`.

## 3. Model B — Dirac spinor

Source-derived form:

```text
rho_eff = rho-q_D
p_eff   = p+q_D
q_D     = alpha_D*n_f^2
alpha_D = 9*kappa*(hbar*c)^2/16.
```

If the same number density is used, `q_D=18*q_A`, but the pressure sign is opposite. The effective enthalpy is

```text
W_D = (1+w)*rho
```

and the acoustic speed is

```text
c_D^2 = w+2*q_D/rho.
```

The acceleration coefficient is

```text
(1+3w)+2*q_D/rho.
```

For `w>=0`, `q_D>=0`, it is strictly positive, so `a_ddot<0`. The spin correction enhances attraction. There is no positive-acceleration turn for nonnegative `w`.

The inspected source (arXiv:1111.4595v2) describes its own event as a cusp with a discontinuous expansion scalar, not a smooth regular turn. A cusp requires a distributional analysis and is not a `C^2` bounce.

For exotic `w<0`, an algebraic acceleration window can appear, but no thermodynamic closure or physical matter interpretation is established here. It is not claimed as a bounce.

## 4. Model C — kinetic/statistical spin hydrodynamics

A defensible kinetic model would need:

* a distribution function on phase space and spin;
* a spin kinetic equation;
* a collision/relaxation term;
* a power-counting scheme;
* an equation of state;
* a dissipative constitutive closure;
* initial and boundary data;
* a derivation of isotropy or of anisotropy and heat flux.

Existing spin-hydrodynamic work supplies framework context, not a unique cosmological closure for this project. Without those equations, `q(n_f)` and the principal symbol cannot be derived.

Status: **BLOCKED**. This is not evidence for or against a bounce.

## 5. Model D — anisotropic effective matter

The general spherical source has

```text
(rho, p_r, p_t, Q)
```

and the exact conservation equations

```text
D_t(rho)+(rho+p_r)*H_r+2*(rho+p_t)*H_perp
  +D_r(Q)+2*Q*(U/R+a_r)=0

D_t(Q)+2*Q*(H_r+H_perp)+D_r(p_r)
  +(rho+p_r)*a_r+2*(p_r-p_t)*U/R=0.
```

This model has more freedom than the isotropic Weyssenhoff reduction. It can make one expansion scalar turn while another contracts. It is not equivalent to Weyssenhoff, and it must not be used to claim a Weyssenhoff bounce.

Without a constitutive theory for `p_r`, `p_t`, `Q`, the model can be tuned to produce almost any local behavior. That is not evidence for a physical bounce. Energy conditions and characteristic speeds must be rederived for each choice.

Status: **CONDITIONAL**, no regular bounce established.

## 6. Other established formulations

The variational spinning-fluid literature includes distinct formulations (Obukhov–Korotky 1987; Ray–Smalley 1987; de Oliveira 1993). They differ in their equations of state and constitutive choices. None is silently adopted here.

Junction formulations (Arkuszewski et al. 1975; Bressange 2000; Khakshournia–Mansouri 2020) show that a finite-surface match depends on torsion jumps and possible surface spin. They do not supply a unique exterior.

The geometric Cauchy result of Luz–Mena (2025) applies to sufficiently regular prescribed matter. It does not close the Weyssenhoff matter system.

## 7. Literature claims versus established results

A published bounce claim is not automatically a proof of physical consistency. For each source, Phase 10 records:

* what equation was actually derived;
* which convention was used;
* whether the source establishes a regular turn or a formal/cusp event;
* whether the matter closure is causal;
* whether a junction or exterior is supplied.

The strongest literature-supported statement is that a homogeneous spin-fluid turn is algebraically possible in reduced FLRW models. The literature does not establish a causal, regular, inhomogeneous black-hole-to-universe transition.

## 8. Findings

**CONFIRMED**

* The selected Weyssenhoff model has no causal positive-acceleration point for `0<=w<1`.
* The Dirac branch is distinct and has no regular bounce for `w>=0`.
* The anisotropic effective model is not equivalent to Weyssenhoff.

**UNRESOLVED**

* Whether a kinetic spin-hydrodynamic model can provide a causal closure.
* Whether a different spin averaging can move the causal bound.
* Whether any anisotropic constitutive model is physically motivated.

**UNSUPPORTED**

* Treating a published homogeneous bounce as a proven physical bounce.
* Mixing the Dirac and Weyssenhoff coefficients.

## 9. Verdict

No physically defensible alternative matter formulation in this audit provides a regular causal bounce. The alternatives either fail, are blocked by missing equations, or evade the scalar inequality only by introducing underived new freedoms.
