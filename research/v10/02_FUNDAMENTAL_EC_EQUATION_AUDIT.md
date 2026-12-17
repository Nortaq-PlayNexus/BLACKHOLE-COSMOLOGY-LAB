# Phase 10 — fundamental Einstein–Cartan equation audit

## 1. Conventions audited

The project uses

```text
signature:  (+---)
kappa:      8*pi*G/c^4
units:      G=c=hbar=1 where numerical
metric:     g_ab, mostly minus spatial part
matter:     T^a_b = diag(rho, -p_r, -p_t, -p_t) before reduction
```

The mixed-index convention matters: with `(+---)`, a perfect fluid has `T^t_t=rho` and `T^r_r=-p`. The project's spherical equations in Phases 5–9 use that convention consistently.

No SI conversion is inferred from the normalized numerical experiments.

## 2. Einstein–Cartan structure

The minimal ECSK action is

```text
S = (1/c) integral [ -R*sqrt(-g)/(2*kappa) + L_m ] d^4x.
```

Variation with respect to the connection gives the Cartan equation

```text
S^j_(ik) - S_i*delta^j_k + S_k*delta^j_i
  = -(kappa/2)*s^j_(ik),
```

where `S^j_(ik)` is torsion, `S_i=S^k_(ik)`, and `s^j_(ik)` is the canonical spin tensor.

The equation is algebraic in torsion. Substituting it into the metric equation gives

```text
G_ab[LC] = kappa*(T_ab+U_ab[s]),
```

with `U_ab` quadratic in spin. This structure is source-supported by the inspected primary literature (Popławski arXiv:1111.4595v2 Eq. (1)–(2); arXiv:1410.3881v2 Sec. 2; Hehl et al. 1974). Phase 10 does not claim a new derivation of the complete torsion algebra from an action; it audits the conventions and the reduced consequences used by the project.

## 3. Two matter branches

The project contains two genuinely different reductions.

### Weyssenhoff/random-spin branch

```text
s^2     = (hbar*c*n_f)^2/8
q       = kappa*s^2/4
        = kappa*(hbar*c)^2*n_f^2/32
rho_eff = rho-q
p_eff   = p-q
```

Source: Popławski arXiv:1410.3881v2 Sec. 3 Eqs. (4)–(9).

### Dirac-spinor branch

```text
q_D     = 9*kappa*(hbar*c)^2*n_f^2/16
rho_eff = rho-q_D
p_eff   = p+q_D
```

Source: Popławski arXiv:1111.4595v2 Eq. (10); Cubero–Popławski arXiv:1906.11824v1 Eqs. (4)–(7).

For the same `n_f`,

```text
q_D/q = 18.
```

That ratio does **not** make the branches interchangeable. Their pressure corrections have opposite signs and their conservation laws differ.

## 4. Coefficient consistency

The Phase 10 symbolic audit verifies

```text
kappa*((hbar*c*n_f)^2/8)/4
  = kappa*(hbar*c)^2*n_f^2/32.
```

The selected source therefore uses `q=alpha*n_f^2` consistently, with `alpha=kappa*(hbar*c)^2/32`, given the declared `s^2`.

The Dirac coefficient is verified algebraically as `q_D=18*q` only under the same number-density normalization. The physical `n_f` definitions in the two source conventions are not proven identical.

## 5. Effective conservation

For the selected branch, with separately conserved raw radiation and fermion number,

```text
D_t(rho)+(rho+p)*Theta=0
D_t(n_f)+n_f*Theta=0
D_t(q)+2*q*Theta=0
```

imply

```text
D_t(rho-q)+(rho+p-2*q)*Theta=0.
```

The Phase 10 audit checks this identity. It is a conditional scalar identity, not a derivation of the full spin-current dynamics.

For the Dirac branch, retaining the same raw component laws would leave

```text
D_t(rho-q_D)+(rho_eff+p_eff)*Theta = 6*H*q_D,
```

which is why that branch requires its own thermodynamic evolution law.

## 5. FLRW geometry check

The Phase 10 audit constructs the closed FLRW metric with lapse `N(t)` directly from Christoffel symbols and the Ricci tensor. It verifies

```text
G^t_t = 3*(H^2+k/a^2),   H=a_dot/(N*a).
```

It then independently verifies that the constraint

```text
H^2+k/a^2=(kappa/3)*rho
```

plus conservation gives

```text
a_ddot/a=-(kappa/6)*(rho+3*p).
```

This is the geometric core used by the bounce analysis. It passes.

## 6. Index and unit checks

* `kappa*rho` has dimension `length^-2`; `kappa*rho*c^2` has `time^-2`.
* In normalized units `c=1`, the numerical equations are dimensionally consistent.
* `q` has the same dimension as `rho` and `p`.
* The spin correction enters both density and pressure with the same sign in the Weyssenhoff branch.
* The Dirac branch has a negative density correction and a positive pressure correction.

The Phase 3 dimensional audit is consistent with these statements.

## 7. Matter-model comparison

| Formulation | Source | Effective source | Causal status |
|---|---|---|---|
| Weyssenhoff random spin | selected | `rho-q`, `p-q` | reduced matter block fails before bounce |
| Dirac spinor | separate | `rho-q_D`, `p+q_D` | no regular bounce for `w>=0` |
| Kinetic spin hydrodynamics | context only | not closed | blocked |
| Anisotropic effective matter | phenomenological | independent `p_r,p_t,Q` | conditional, not equivalent |

They are not combined.

## 8. Findings

**CONFIRMED**

* The selected coefficient `q=kappa*(hbar*c)^2*n_f^2/32` follows from the declared `s^2`.
* The Weyssenhoff and Dirac branches are distinct.
* The FLRW constraint and acceleration identity are correct in the project convention.
* The effective continuity identity holds under the declared closure.

**CONFIRMED WITH QUALIFICATIONS**

* The Cartan algebraic-elimination structure is source-supported, but the full torsion algebra is not independently rederived from an action here.
* The scalar source is an ensemble reduction, not the full Weyssenhoff stress.
* The `q_D/q=18` statement is normalization-dependent.

**UNRESOLVED**

* A complete action-level derivation of the selected spin current and its derivative stress.
* A unique physical selection between the matter branches.
* Riemann–Cartan junction conditions at a finite surface.

## 9. Verdict

No material equation error was found in the audited reduced EC equations. The fundamental caveat is scope: the project has a consistent reduced effective-fluid model, not a complete derivation of every Weyssenhoff source term. That caveat was already present in Phases 6–9 and is confirmed here.
