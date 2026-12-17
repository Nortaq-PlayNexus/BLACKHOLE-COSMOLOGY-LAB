# Phase 7 — spherical closure and conservation

## 1. General equations

For the metric and kinematic variables in
`05_EFFECTIVE_STRESS_ENERGY_DECOMPOSITION.md`, the source variables are

```text
(rho, p_r, p_t, Q).
```

The two nontrivial effective Bianchi equations are

```text
D_t(rho)
 +(rho+p_r)H_r
 +2(rho+p_t)H_perp
 +D_r(Q)
 +2Q(U/R+a_r)=0,                                    (1)
```

```text
D_t(Q)
 +2Q(H_r+H_perp)
 +D_r(p_r)
 +(rho+p_r)a_r
 +2(p_r-p_t)U/R=0.                                  (2)
```

These equations are exact for the displayed mixed source. They are not a
matter closure: four source functions are present, and the Weyssenhoff
spin-current equations must determine the missing combinations.

## 2. Conditional statistical closure

The explicit Phase 7 statistical reduction uses the raw variables

```text
p=w*rho,
q=alpha*n_f^2,
alpha=kappa*(hbar*c)^2/32,
rho_0=rho-q,
p_0=p-q,
W=rho_0+p_0=(1+w)rho-2q.                            (3)
```

The declared equations are:

```text
D_t(n_f)+n_f*(H_r+2H_perp)=0,                        (4)
D_t(rho_0)+W*(H_r+2H_perp)=0,                        (5)
D_r(p_0)+W*a_r=0,                                   (6)
Q=0,  p_r=p_t=p_0.                                  (7)
```

Equation (5) follows from the raw energy equation and (4) if the selected
spin-per-particle ratio is transported:

```text
D_t(rho)+(rho+p)Theta=0,
D_t(q)+2q Theta=0
  => (5).                                           (8)
```

Equation (6) is the **effective** radial Euler equation. It must not be
replaced by raw perfect-fluid Euler conservation simultaneously. If one
also imposes

```text
D_r(p)+(rho+p)a_r=0,                                (9)
```

then subtracting (6) from (9) requires

```text
D_r(q)+2q*a_r=0.                                    (10)
```

That condition is not true for a generic inhomogeneous profile. The spin
sector supplies the difference as an effective radial force. The independent
negative test records this overconstraint explicitly.

## 3. Closure inventory

| Variable/equation | Full Weyssenhoff | Statistical moment model |
|---|---|---|
| `n_f` | number current plus possible microphysics | conserved comoving current |
| `rho,p` | equation of state/thermodynamics required | `p=w*rho` declared |
| spin magnitude | tensor transport | `s^2/n_f^2` fixed and transported |
| spin orientation | tensor/kinetic dynamics | common-flow passive transport |
| correlation | hierarchy/kinetic closure | isotropic second moment |
| derivative stress | explicit spin divergence/shear terms | zero only in ensemble mean |
| `Q,p_r,p_t` | independent until reduced | `0,p_0,p_0` by assumption |
| radial boundary | spin-current and junction data | comoving no-flux plus source boundary data |

## 4. Einstein constraints

The general geometric equations in the project convention are

```text
G^t_t =
    (1-U^2)/R^2
  + H_perp^2 + 2 H_r H_perp
  - 2 D_r(U)/R,                                     (11)
```

```text
G^r_r =
    (1-U^2)/R^2
  +2D_t(H_perp)+3H_perp^2
  -2a_r U/R,                                        (12)
```

```text
G^theta_theta =
    D_t(H_perp)+D_t(H_r)+H_perp^2+H_r^2+H_rH_perp
  -D_r(U)/R-D_r(a_r)-a_r^2-a_r U/R.                 (13)
```

The mixed equation is

```text
G^t_r = -2A/(N R)
        [D_t(U)-a_r R H_perp]
       = -kappa*A Q/N.                              (14)
```

When `Q=0`, (14) returns the Phase 5/6 mixed constraint. When `Q` is
retained, setting the bracket to zero would incorrectly discard the matter
flux.

## 5. Initial and center data

At an initial slice in areal gauge `R=r`, define `V=D_t R`. Then

```text
H_perp=V/r,
H_r=partial_r V
```

only after the zero-flux mixed constraint and the chosen comoving gauge have
been imposed. With nonzero `Q`, the mixed equation is modified by (14).

A smooth center requires the conditions in report 05. A finite material
surface requires a declared worldtube, surface stress/spin prescription, and
normal/tangential junction conditions; a finite radius by itself is not a
boundary solution.

## 6. Closure verdict

The statistical equations (4)–(7) are a closed **reduced** matter model
once an equation-of-state parameter and admissible data are chosen. They are
not an automatic reduction of every Weyssenhoff ensemble. The full model
remains open because the source moments, derivative stress, and boundary
variables are not fixed by `q(n_f)` alone.

