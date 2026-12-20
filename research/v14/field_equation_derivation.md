# Phase 14 field-equation derivation inventory

## Conventions

```text
signature: (+---)
kappa:     8*pi*G/c^4
action:    S=(1/c)*integral[-R*sqrt(-g)/(2*kappa)+L_m] d^4x
torsion:   S^a_bc = Gamma^a_[bc]
spin:      s^a_bc, antisymmetric in b,c
metricity: nabla_a g_bc = 0
```

These are the project conventions recorded in Phases 3–7 and audited in Phase 10.

## 1. Metric field equation

```text
G_ab[LC] = kappa*(T_ab + U_ab[s])
```

`U_ab` is quadratic in the spin tensor. This is the torsion-eliminated Einstein–Cartan equation used by the project. The exact index form depends on the spin normalization.

## 2. Connection field equation

```text
S^j_(ik) - S_i*delta^j_k + S_k*delta^j_i
  = -(kappa/2)*s^j_(ik)
```

This is the Cartan equation. It is algebraic in torsion for the minimal ECSK action.

## 3. Torsion elimination

For the minimal action the connection equation contains no derivative of torsion. Torsion can be substituted into the metric equation, producing the quadratic spin correction `U_ab[s]`. The elimination is exact at the level of the field equations provided the spin tensor is prescribed and the matter action does not contain independent torsion derivatives.

## 4. Matter equations

For the selected Weyssenhoff random-spin branch:

```text
q       = kappa*(hbar*c)^2*n_f^2/32
rho_eff = rho-q
p_eff   = p-q
D_t(n_f) + n_f*Theta = 0
D_t(rho) + (rho+p)*Theta = 0
D_t(q) + 2*q*Theta = 0
D_t(rho_eff) + (rho_eff+p_eff)*Theta = 0
```

The last identity is conditional on the first three and `q proportional to n_f^2`.

## 5. Spin-current evolution

The recorded Weyssenhoff transport equation is

```text
nabla_l(u^l S_mn)
  = 2*u^r*u_[m*nabla_|l|(u^l S_{r|n]}).
```

With the Frenkel condition `S_ab*u^b=0`, the independent spatial spin has three components in the rest frame. At zero background spin the principal part is advective; a nonzero background spin introduces velocity-gradient couplings.

## 6. Diffeomorphism and local Lorentz identities

The matter stress and spin tensors satisfy the divergence identities of the selected action. The explicit spherical conservation equations used by the project are

```text
D_t(rho)+(rho+p_r)*H_r+2*(rho+p_t)*H_perp
  +D_r(Q)+2*Q*(U/R+a_r)=0

D_t(Q)+2*Q*(H_r+H_perp)+D_r(p_r)
  +(rho+p_r)*a_r+2*(p_r-p_t)*U/R=0.
```

They are exact Bianchi identities for the displayed source, not a matter closure.

## 7. Constraint equations

The spherical Hamiltonian, radial momentum and mixed constraints are recorded in Phase 5:

```text
G^t_t = kappa*rho_eff
G^t_r = -kappa*A*Q/N
G^r_r = -kappa*p_r
G^theta_theta = -kappa*p_t.
```

The closed FLRW reduction gives

```text
H^2+k/a^2=(kappa/3)*rho_eff
a_ddot/a=-(kappa/6)*(rho_eff+3*p_eff).
```

## 8. Independent component counts

```text
metric g_ab:                  10 components
torsion S^a_bc (antisym b,c):  24 components
spin s^a_bc:                   24 components before the matter model
Weyssenhoff S_ab:              6 components
Frenkel S_ab*u^b=0:             3 independent spatial components
spin covariance C_ij:          6 (1 variance + 5 traceless)
```

Torsion is determined algebraically by the Cartan equation; it is not an independent propagating field in minimal ECSK.

## 9. What is not derived here

* The complete spin-current principal part from a specified matter action.
* The gauge-fixed Einstein–Cartan evolution system.
* The constraint propagation equations.
* A Riemann–Cartan junction prescription.

These are missing physical inputs, not algebraic loose ends. No equation was inserted to fill them.

## Classification

**FACT:** the action, signature and Cartan structure are those of the project.

**DERIVATION:** torsion elimination produces a quadratic spin source.

**CONDITIONAL RESULT:** the scalar matter identities hold under the declared reduction.

**UNRESOLVED:** the full spin-current evolution and constrained principal symbol.
