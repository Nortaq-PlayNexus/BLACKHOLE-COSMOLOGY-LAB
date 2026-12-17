# Phase 7 — investigation results

## 1. Executive result

The audited equations do admit a **conditional covariant statistical
closure**, but they do not determine a unique generic inhomogeneous
Weyssenhoff model.

The conditional closure is:

```text
<S_ab>=0,
<S_ab S_cd>=(s^2/3)(h_ac h_bd-h_ad h_bc),
common ideal flow,
commuting regular ensemble average,
s^2=(hbar*c*n_f)^2/8,
q=kappa*(hbar*c)^2*n_f^2/32,
Q=0,
p_r=p_t=p-q.
```

Under these declarations, ideal spin transport preserves the isotropic
second moment, and the linear derivative stress has zero ensemble mean.

## 2. Findings register

| ID | Finding | Classification | Evidence |
|---|---|---|---|
| F7-01 | Minimal Cartan torsion is algebraic for the selected ECSK action | SOURCE-SUPPORTED | reports 01–02; S1–S3 |
| F7-02 | Selected scalar correction remains `q=kappa*(hbar*c)^2*n_f^2/32` | VERIFIED | reports 01–02; audit |
| F7-03 | Ideal density-level spin transport gives `D_u(s^2)+2Theta*s^2=0` | DERIVED | report 03; audit |
| F7-04 | Isotropic second moment is preserved under common-flow/passive/commuting-average assumptions | CONDITIONAL | reports 03–04 |
| F7-05 | Spherical symmetry alone does not force isotropic spin correlations | VERIFIED NEGATIVE | report 04; negative audit |
| F7-06 | Full spin stress can carry heat flux and anisotropic stress | SOURCE-SUPPORTED | report 05; BHL Eq. (5)/(24) |
| F7-07 | General spherical conservation includes `Q` and `p_r-p_t` terms | VERIFIED | report 05; audit |
| F7-08 | Model B scalar ensemble source is a consistent reduced source under its assumptions | CONDITIONAL-GO | reports 04–07 |
| F7-09 | Raw and effective radial Euler equations cannot both be imposed generically | VERIFIED NEGATIVE | report 06; negative audit |
| F7-10 | Model B matter block has `c_spin^2=[w(1+w)rho-2q]/[(1+w)rho-2q]` | VERIFIED LOCALLY | report 08; audit |
| F7-11 | Full Model A principal symbol is not established | UNRESOLVED | report 08 |
| F7-12 | Riemann–Cartan exterior matching remains boundary-data dependent | UNRESOLVED | report 08; S9–S10 |
| F7-13 | No collapse solver is authorized or implemented | VERIFIED PROCESS OUTCOME | all phase artifacts |

## 3. Direct answers

| Question | Answer |
|---|---|
| Does the audited model have a covariant inhomogeneous closure? | Yes, conditionally as Model B; no unique generic closure follows without the additional ensemble assumptions. |
| Is isotropic spin averaging preserved? | Derived for the ideal common-flow moment model; not proved for an unspecified medium or boundary. |
| What is the full spherical source? | It is parameterized by `rho`, `p_r`, `p_t`, and `Q`; the divergence equations are (9)–(10) in report 05. |
| Is the scalar perfect source exact per realization? | No. It is an ensemble mean under declared assumptions. |
| Is the reduced model locally hyperbolic? | Only inside the domain `W!=0` and `0<=c_spin^2<=1`; the full Einstein-gauge theorem is not supplied here. |
| Is a numerical collapse solver built? | No, by design. |
| Is a black hole/bounce/baby-universe claim established? | No. |

