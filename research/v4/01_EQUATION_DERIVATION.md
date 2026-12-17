# Phase 4 — independent closed-interior equation derivation

**Status:** derivation specification before numerical implementation
**Independent artifact:** `independent_closed_ec_derivation.py`

The derivation separates source quotations from transformations and
independent checks:

* **[Q]** equation/assumption read from an inspected source;
* **[T]** algebraic substitution or coordinate transformation;
* **[I]** independent derivation or symbolic verification performed for this
  phase.

## 1. Source starting point

**[Q]** Popławski (2021), arXiv `2008.02136v2`, equations (2)–(7), uses

```text
ds^2 = exp(nu)c^2 d tau^2
       - exp(lambda)dR^2
       - exp(mu)dOmega^2
```

and, after homogeneous pressure makes `nu` independent of `R`, chooses
the synchronous gauge `nu=0` and defines `r=exp(mu/2)`:

```text
ds^2 = c^2 d tau^2 - exp(lambda)dR^2 - r^2 dOmega^2.
```

The source's dot denotes differentiation with respect to `c*tau`.
Its equation (7) includes

```text
kappa*rho_eff =
 -exp(-lambda)/r^2 * (2*r*r_RR + r_R^2 - r*r_R*lambda_R)
 +1/r^2 * (r*r_dot*lambda_dot + r_dot^2 + 1)

-kappa*p_eff =
 1/r^2 * (-exp(-lambda)*r_R^2 + 2*r*r_ddot + r_dot^2 + 1)

2*r_dot_R - lambda_dot*r_R = 0.
```

Equation (8) integrates the last expression:

```text
exp(lambda) = r_R^2/(1+f(R)).
```

**[Q]** Its homogeneous spin-fluid specialization, equations (25)–(30), is

```text
f(R) = -sin(R)^2
r(tau,R) = a(tau)*sin(R)
dot(a)^2 + 1 = (kappa/3)*(h_star*T^4
                          - alpha*h_nf^2*T^6)*a^2
a*T = a0*T0.
```

The source then obtains the closed FLRW line element in equation (21).

## 2. Metric components and Tolman transformation

**[T]** Set

```text
r = a*sin(R)
r_R = a*cos(R)
r_RR = -a*sin(R)
lambda = 2*log(a)
lambda_R = 0
lambda_dot = 2*dot(a)/a.
```

The metric components in coordinates `(x,R,theta,phi)`, where `x=c*tau`,
are

```text
g_xx = 1
g_RR = -a^2
g_theta_theta = -a^2*sin(R)^2
g_phi_phi = -a^2*sin(R)^2*sin(theta)^2.
```

The inverse components are the reciprocal diagonal entries. The physical
areal radius is `r=a*sin(R)`, whereas `R` and `theta` are dimensionless
coordinates.

The radial first integral is independently checked:

```text
r_R^2/(1+f) = a^2*cos(R)^2/cos(R)^2 = a^2 = exp(lambda)
```

for `R<pi/2`.

## 3. Independent Einstein-tensor reduction

**[I]** Direct Christoffel, Ricci, and Einstein-tensor construction from the
metric gives the mixed components

```text
G^0_0 = 3*(dot(a)^2 + 1)/a^2
G^R_R = G^theta_theta = G^phi_phi
      = (2*a*ddot(a) + dot(a)^2 + 1)/a^2.
```

The off-diagonal components vanish. With

```text
T^mu_nu = diag(rho_eff, -p_eff, -p_eff, -p_eff)
```

the independent metric equations are therefore

```text
dot(a)^2 + 1 = (kappa/3)*rho_eff*a^2
(2*a*ddot(a) + dot(a)^2 + 1)/a^2 = -kappa*p_eff.
```

Eliminating the constraint from the second equation gives

```text
ddot(a)/a = -(kappa/6)*(rho_eff + 3*p_eff).
```

The sign is consistent with the source's equation (7) and the declared
`(+---)` convention.

The script records the symbolic components and their zero residuals; it does
not import `core` or the numerical engine.

## 4. Einstein–Cartan source reduction

**[Q]** Phase 3's source reconciliation selected the random-spin-fluid
average:

```text
s^2 = (hbar*c*n_f)^2/8
q = (kappa/4)*s^2
  = kappa*(hbar*c)^2*n_f^2/32
rho_eff = rho - q
p_eff = p - q.
```

**[T]** The source's ultrarelativistic relations

```text
rho = h_star*T^4
n_f = h_nf*T^3
p = rho/3
```

and `a*T=a0*T0` imply

```text
rho proportional to a^-4
n_f proportional to a^-3
q proportional to a^-6.
```

For the engine, the equivalent reference-density parameterization is

```text
rho(a) = rho_ref*(a/a_ref)^-4
n_f(a) = n_ref*(a/a_ref)^-3
q(a) = alpha_spin*n_f(a)^2.
```

This parameterization preserves the source convention while allowing
zero-spin and sensitivity experiments without assigning a physical SI
temperature.

## 5. Conservation identity

**[I]** Differentiate the effective source with respect to `x`:

```text
dot(rho) = -4*H_x*rho
dot(q)   = -6*H_x*q
dot(rho_eff) = -4*H_x*rho + 6*H_x*q.
```

Then

```text
dot(rho_eff) + 3*H_x*(rho_eff+p_eff)
 = (-4*H_x*rho + 6*H_x*q)
   + 3*H_x*(4*rho/3 - 2*q)
 = 0.
```

This is an identity of the declared closure. It does not establish the same
scaling in an inhomogeneous, particle-producing, or non-radiation Tolman
model.

## 6. Constraint preservation

Define

```text
C = dot(a)^2 + 1 - (kappa/3)*rho_eff*a^2.
```

Using the acceleration equation and the conservation identity:

```text
dot(C)
 = 2*dot(a)*ddot(a)
   - (kappa/3)*[dot(rho_eff)*a^2
                + 2*rho_eff*a*dot(a)]
 = 0.
```

Thus a constraint-consistent initial state remains on the constraint in the
exact continuum equations. The numerical engine integrates the evolution
equation without projection and reports the residual as a discretization
diagnostic.

## 7. Closed-curvature scaling and turning points

Substituting the reference laws into the constraint gives

```text
dot(a)^2 = -1 + A/a^2 - B/a^4
A = (kappa/3)*rho_ref*a_ref^4
B = (kappa/3)*q_ref*a_ref^6.
```

Writing `y=a^2`, turning points solve

```text
y^2 - A*y + B = 0.
```

The lower root is a bounce candidate and the upper root is a maximum-size
turnaround candidate. At a turning point:

```text
ddot(a)/a = (kappa/3)*(2*q-rho).
```

The lower root has positive acceleration when it is a genuine spin-supported
bounce; the upper root has negative acceleration for the usual two-root
branch. These analytic results are used as reference expectations, not as a
replacement for numerical convergence checks.

## 8. Geometry and local null diagnostics

**[I]** From the metric:

```text
proper radial distance = a*R
3-curvature = 6/a^2
g^ab*r_a*r_b = dot(a)^2*sin(R)^2 - cos(R)^2
2*m_MS/r = (1 + dot(a)^2)*sin(R)^2
```

Using radial null directions proportional to
`partial_x +/- a^(-1)*partial_R`, the expansion signs are

```text
theta_out = 2*(dot(a)*sin(R) + cos(R))/r
theta_in  = 2*(dot(a)*sin(R) - cos(R))/r.
```

The local apparent-horizon condition is `g^ab*r_a*r_b=0`, and a future
trapped sphere has both displayed expansions negative in the chosen
`R<pi/2` patch. No event-horizon statement follows.

## 9. Curvature convention

For the declared Riemann convention and signature, the metric-only
Levi–Civita scalars are

```text
R_LC = -6*(ddot(a)/a + (dot(a)^2 + 1)/a^2)
K_LC = 12*((ddot(a)/a)^2
           + ((dot(a)^2 + 1)/a^2)^2).
```

The minus sign in `R_LC` is consistent with the trace of
`G^mu_nu=kappa*T^mu_nu` for `(+---)`. The Kretschmann scalar is sign
insensitive. These are not full Riemann–Cartan invariants.

## 10. Derivation boundary

The derivation establishes the closed homogeneous effective equations under
the selected assumptions. It does not derive:

* the Weyssenhoff averaging from a new action;
* an inhomogeneous Tolman solution;
* a surface stress tensor or exterior junction;
* a global event horizon;
* a perturbation transfer rule.

Those items remain outside the Phase 4 model.
