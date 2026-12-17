# Phase 5 — covariant spherical equations

**Status:** geometric equations independently derived; matter evolution is
conditional on the closure stated in `00_MODEL_SPECIFICATION.md`.

Equation labels distinguish evidence:

* **[Q]** quoted or conventionally defined from an inspected source;
* **[T]** algebraic transformation;
* **[I]** independently derived or symbolically checked in Phase 5.

## 1. Conventions

The signature is `(+---)`, `kappa=8*pi*G/c^4`, and the normalized engine sets
`G=c=hbar=1`. The Levi–Civita Riemann convention used by the independent
script is

```text
R^rho_sigma_mu_nu =
    partial_mu Gamma^rho_nu_sigma
  - partial_nu Gamma^rho_mu_sigma
  + Gamma^rho_mu_lambda Gamma^lambda_nu_sigma
  - Gamma^rho_nu_lambda Gamma^lambda_mu_sigma.
```

The candidate metric is

```text
g_mu_nu = diag(N^2, -A^2, -R^2, -R^2 sin(theta)^2).
```

The functions `N(t,r)`, `A(t,r)`, and `R(t,r)` are positive where the chart
is used. The symbol `R` in this document is the areal-radius function, not a
Ricci scalar.

## 2. Kinematic abbreviations

Define

```text
D_t f   = N^(-1) partial_t f
D_r f   = A^(-1) partial_r f
U       = D_r R = R_r/A
H_r     = D_t A/A = A_t/(N*A)
H_perp  = D_t R/R = R_t/(N*R)
a_r     = D_r(log N) = N_r/(A*N).
```

`H_r` and `H_perp` are the radial and tangential eigenvalues of the
expansion tensor of the comoving normal flow. The fluid expansion and shear
scalar convention are

```text
Theta   = H_r + 2*H_perp
sigma^2 = (H_r - H_perp)^2/3.
```

## 3. Independently derived Einstein components

Direct construction of the Christoffel symbols, Ricci tensor, and mixed
Einstein tensor for the metric above gives [I]:

```text
G^t_t =
    (1-U^2)/R^2
  + H_perp^2 + 2*H_r*H_perp
  - 2*D_r(U)/R
```

```text
G^r_r =
    (1-U^2)/R^2
  + 2*D_t(H_perp) + 3*H_perp^2
  - 2*a_r*U/R
```

```text
G^theta_theta = G^phi_phi =
    D_t(H_perp) + D_t(H_r)
  + H_perp^2 + H_r^2 + H_r*H_perp
  - D_r(U)/R - D_r(a_r) - a_r^2 - a_r*U/R
```

The mixed component is

```text
G^t_r = -2*A/(N*R) * (D_t(U) - a_r*R*H_perp).
```

The last equation is the radial-temporal constraint when the source has no
heat flux:

```text
D_t(U) - a_r*R*H_perp = 0.
```

The independent derivation artifact records residuals for all four displayed
components. The equations reduce to the Phase 4 closed FLRW tensor under
`N=1`, `A=a(t)`, and `R=a(t) sin(r)`.

## 4. Effective source equations

Under the declared local isotropic random-spin average [Q/T/I]:

```text
T^mu_nu_eff =
    diag(rho_eff, -p_eff, -p_eff, -p_eff)
```

and

```text
G^t_t       = kappa*rho_eff
G^r_r       = -kappa*p_eff
G^theta_theta = -kappa*p_eff
G^t_r       = 0.
```

The code does not infer `p_r=p_t` from spherical symmetry. It is a separate
matter-closure assumption. A future anisotropic model must replace the source
with independent `p_r` and `p_t` and rederive all equations.

## 5. Matter conservation

For

```text
T^mu_nu = diag(rho_eff, -p_r_eff, -p_t_eff, -p_t_eff)
```

the independently expanded Levi–Civita divergence gives [I]:

```text
D_t(rho_eff)
 + (rho_eff+p_r_eff)*H_r
 + 2*(rho_eff+p_t_eff)*H_perp
 = 0
```

and

```text
D_r(p_r_eff)
 + (rho_eff+p_r_eff)*a_r
 + 2*(p_r_eff-p_t_eff)*U/R
 = 0.
```

The isotropic reduction is

```text
D_t(rho_eff) + (rho_eff+p_eff)*Theta = 0
D_r(p_eff)  + (rho_eff+p_eff)*a_r = 0.
```

These are effective-source Bianchi identities. They do not by themselves
prove separate conservation of raw fermion number and spin orientation.

## 6. Initial constraints in areal-radius gauge

On `t=t0`, set `R=r` and define the physical areal velocity

```text
V(r) = D_t R(t0,r).
```

Then

```text
H_perp = V/r
H_r    = V_r
```

when the mixed constraint is imposed in the comoving chart. The Hamiltonian
constraint is

```text
(1-U^2)/r^2 - 2*U*U_r/r
 + (V/r)^2 + 2*V_r*V/r
 = kappa*rho_eff.
```

With `z=U^2`, the regular first-order radial equation is

```text
(r*z)_r = 1 + r^2*((V/r)^2 + 2*V_r*V/r - kappa*rho_eff).
```

The center condition is `z(0)=1`. The engine evaluates the integral from
`r=0`, then computes `A=z^(-1/2)`. A nonpositive `z` means that this
areal-radius chart has failed on the requested slice; it is not labelled a
curvature singularity.

## 7. Quasi-local mass and null geometry

The Misner–Sharp definition in the selected signature is [Q/T]:

```text
1 - 2*m_MS/R = -g^ab*(partial_a R)*(partial_b R).
```

Therefore

```text
chi := -g^ab*R_a*R_b = U^2 - V^2
2*m_MS/R = 1 - chi = 1-U^2+V^2.
```

Choose future radial null vectors

```text
k_out^mu = (1/N, +1/A, 0, 0)
k_in^mu  = (1/N, -1/A, 0, 0).
```

Their expansions in this normalization are [I]

```text
theta_out = 2*(V+U)/R
theta_in  = 2*(V-U)/R.
```

The local apparent-horizon condition is `chi=0`, equivalently one expansion
vanishes. A future trapped sphere requires both expansions to be negative.
An event horizon is not determined by these local expressions.

## 8. Curvature scope

The intrinsic scalar curvature of an areal initial slice
`dl^2=A(r)^2 dr^2+r^2 dOmega^2` is [I]

```text
^(3)R = 2*(1-U^2)/r^2 - 4*D_r(U)/r.
```

The four-dimensional Ricci scalar and Kretschmann scalar contain
`D_t(H_r)`, `D_t(H_perp)`, and other second-time data. Since Phase 5 does not
have an evolution system, it does not fabricate those scalars from a radial
profile. Four-dimensional curvature diagnostics are `NOT IMPLEMENTED`.
