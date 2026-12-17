# Phase 8 — dynamical equations and closure gate

## 1. General spherical geometry

Use

```text
ds^2 = N(t,r)^2 dt^2
     - A(t,r)^2 dr^2
     - R(t,r)^2 dOmega^2
```

and define

```text
D_t = N^(-1)*partial_t,
D_r = A^(-1)*partial_r,
U = D_r(R),
H_r = D_t(A)/A,
H_perp = D_t(R)/R,
a_r = D_r(log N).
```

The independently reconstructed Levi–Civita components are

```text
G^t_t =
    (1-U^2)/R^2
    + H_perp^2 + 2*H_r*H_perp
    - 2*D_r(U)/R,

G^r_r =
    (1-U^2)/R^2
    + 2*D_t(H_perp) + 3*H_perp^2
    - 2*a_r*U/R,

G^theta_theta =
    D_t(H_perp) + D_t(H_r)
    + H_perp^2 + H_r^2 + H_r*H_perp
    - D_r(U)/R - D_r(a_r) - a_r^2 - a_r*U/R.
```

For a general spherical source, `G^t_r` is not zero when heat flux is
present. Phase 7 gives

```text
G^t_r = -2*A/(N*R) * [D_t(U)-a_r*R*H_perp]
       = -kappa*A*Q/N.
```

## 2. General source conservation

The source variables before statistical reduction are

```text
(rho, p_r, p_t, Q).
```

The independent Bianchi equations are

```text
D_t(rho)
 + (rho+p_r)*H_r
 + 2*(rho+p_t)*H_perp
 + D_r(Q)
 + 2*Q*(U/R+a_r) = 0,

D_t(Q)
 + 2*Q*(H_r+H_perp)
 + D_r(p_r)
 + (rho+p_r)*a_r
 + 2*(p_r-p_t)*U/R = 0.
```

They are exact identities for the displayed source form. They are not a
matter closure.

## 3. Conditional reduced equations

The explicit statistical model imposes

```text
Q=0,
p_r=p_t=p-q,
q=alpha*n_f^2,
p=w*rho.
```

Its matter equations are

```text
D_t(n_f) + n_f*(H_r+2*H_perp) = 0,
D_t(rho-q) + (rho+p-2*q)*(H_r+2*H_perp) = 0,
D_r(p-q) + (rho+p-2*q)*a_r = 0.
```

The raw Euler equation must not be imposed simultaneously. Doing so leaves
the residual

```text
D_r(q) + 2*q*a_r,
```

which is not zero for a generic inhomogeneous profile.

## 4. Why the dynamical gate still fails

The equations above are a conditional matter block plus geometric identities,
not a complete Phase 8 initial-value system. The following pieces are not
selected and verified together:

* a gauge-fixed evolution system that remains regular through a trapped
  region;
* an independent set of geometric evolution variables and constraints;
* propagation of the Hamiltonian and radial momentum constraints;
* a center treatment for all evolved fields and spin moments;
* incoming characteristic data at the outer boundary;
* a finite material surface or smooth-tail policy;
* a Riemann–Cartan junction prescription, surface spin, and torsion jump;
* a proof that the declared statistical ensemble remains valid under the
  actual radial solution and boundary evolution;
* a coupled Einstein–matter characteristic analysis.

The Phase 7 symbol cannot be relabelled as the full coupled principal symbol.
The Phase 5 areal/no-shift slice is an initial-data gauge, not a demonstrated
global evolution gauge.

## 5. Second-gate decision

The reduced matter identities are **CONDITIONALLY RECONSTRUCTED**, but the
Phase 8 coupled dynamical system is **NOT ESTABLISHED**. The solver gate is
therefore **NO-GO**.

This is a no-go for the present claimed collapse calculation, not a theorem
that every perfect-fluid or Einstein–Cartan formulation is ill-posed.
