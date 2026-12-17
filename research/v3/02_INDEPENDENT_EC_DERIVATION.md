# Phase 3 report 02 — Independent Einstein–Cartan derivation

**Purpose:** derive the selected effective equations from the Cartan equation
through the FLRW source without importing the production implementation.

## 1. Conventions

The derivation uses signature `(+---)`, metric compatibility, and

```text
kappa = 8*pi*G/c^4.
```

The numerical specialization later sets `G=c=hbar=1`. A semicolon denotes
the full Riemann–Cartan covariant derivative and a colon denotes the
Levi–Civita derivative. Antisymmetrization includes the usual factor
`1/2`.

The distinction between a quoted equation and an independent step is marked
as follows:

* **[Q]** equation or assumption displayed by an inspected source;
* **[T]** algebraic transformation of [Q];
* **[I]** independent derivation/check in this report or its scripts.

## 2. Cartan equation and algebraic torsion

**[Q]** For the action

```text
S = (1/c) integral [ -R*sqrt(-g)/(2*kappa) + L_m ] d^4x,
```

variation with respect to the connection/contortion gives the Cartan equation

```text
S^j_(ik) - S_i*delta^j_k + S_k*delta^j_i
    = -(kappa/2)*s^j_(ik),
```

where `S^j_(ik)` is the torsion tensor, `S_i=S^k_(ik)`, and `s^j_(ik)`
is the canonical spin tensor. Popławski (2016), Section 2 eq. (1), and
Popławski (2012), eq. (1), use this algebraic relation.

**[I]** Because the equation is linear and algebraic in torsion, the
connection has no independent propagating torsion mode in this minimal ECSK
action. Substitution into the metric equation produces a Levi–Civita
Einstein tensor sourced by the ordinary stress tensor plus a term quadratic
in spin:

```text
G_(ik) = kappa*(T_(ik) + U_(ik)).
```

The complete index expression for `U_(ik)` depends on the placement and
normalization of the spin tensor. The derivation below starts from the
source's spin-fluid specialization rather than silently changing that
normalization.

## 3. Random-spin fluid reduction

**[Q]** The macroscopic spin-fluid approximation uses

```text
s_(ijk) = s_(ij)*u_k,
s_(ij)*u^j = 0,
s^2 = (1/2)*s_(ij)*s^ij > 0.
```

Popławski (2016), Section 3 eqs. (4)–(7), gives after substitution an
effective source containing

```text
epsilon - (kappa/4)*s^2
p       - (kappa/4)*s^2
```

plus a derivative term linear in the spin tensor. **[Q]** For random spin
orientations the derivative term averages to zero. **[T]** Therefore define

```text
q_spin = (kappa/4)*s^2.
rho_eff = rho - q_spin
p_eff   = p   - q_spin.
```

For an unpolarized fermion population, the cited spin-fluid average is

```text
s^2 = (hbar*c*n_f)^2/8.
```

**[I]** Substitution gives

```text
q_spin = kappa*(hbar*c)^2*n_f^2/32
       = alpha_spin*n_f^2,
alpha_spin = kappa*(hbar*c)^2/32.
```

This is the convention used by v1.

## 4. Dirac-spinor reduction kept separate

**[Q]** For a minimally coupled Dirac field, the spin tensor is completely
antisymmetric. Popławski (2012), eqs. (4)–(9), gives a combined
torsion-eliminated term proportional to

```text
(3/4)*kappa*s^l*s_l*g^(ik).
```

With signature `(+---)`, a purely spatial comoving spin pseudovector has
`s^l*s_l = -|s|^2`. The source's Dirac average is

```text
<|s|^2> = (3/4)*(hbar*c*n_f)^2.
```

**[T]** Writing the correction as `-q_D*g^(ik)` and matching a perfect-fluid
tensor gives

```text
rho_eff = rho - q_D
p_eff   = p   + q_D
q_D     = 9*kappa*(hbar*c)^2*n_f^2/16.
```

This is the branch displayed in Cubero–Popławski (2020) equations (4)–(5).
It is not obtained by changing a sign in the random-spin-fluid tensor.

## 5. FLRW reduction for the v1 branch

For a flat FLRW background with no cosmological constant, **[Q/T]** the
effective Einstein equations reduce to

```text
H^2 = (kappa/3)*rho_eff
a_dot = a*H
a_ddot/a = -(kappa/6)*(rho_eff + 3*p_eff).
```

For separately conserved radiation and fermion number,

```text
rho = rho0*(a/a0)^(-4)
p   = rho/3
n_f = n0*(a/a0)^(-3)
q   = alpha_spin*n_f^2 = q0*(a/a0)^(-6).
```

**[I]** The effective continuity equation follows directly:

```text
d(rho-q)/dt + 3*H[(rho-q)+(p-q)]
 = (-4*H*rho + 6*H*q) + 3*H*(4*rho/3 - 2*q)
 = 0.
```

This cancellation is the key closure condition for the selected branch.

## 6. Analytic bounce

At a flat turning point, `H=0`, so the first constraint requires

```text
rho(a_b) = q(a_b).
```

Using the powers above:

```text
rho0*(a_b/a0)^(-4) = q0*(a_b/a0)^(-6)
=> a_b = a0*sqrt(q0/rho0).
```

At this point,

```text
rho_eff = 0,
p_eff = rho/3 - rho = -2*rho/3,
a_ddot/a = kappa*rho/3 > 0.
```

This proves a local minimum for the selected mathematical ODE if the
constraint and source closure remain valid. It does not prove a regular
four-dimensional EC spacetime, a finite-surface match, or a black-hole
origin.

## 7. Why the alternative needs a different closure

If one instead uses `rho_eff=rho-q_D`, `p_eff=p+q_D` while retaining the
same `rho(a)` and `n_f(a)`, then

```text
d(rho_eff)/dt + 3*H*(rho_eff+p_eff) = 6*H*q_D.
```

The Bianchi identity is not satisfied by that copied set of component laws.
The Dirac branch can be studied with a temperature/thermodynamic relation
such as the one displayed in Cubero–Popławski equations (6)–(12), but that is
a different dynamical system. The independent numerical script therefore
records the copied version as inconsistent rather than calling its
floor-limited trajectory a bounce.

## 8. Verification boundary

The exact algebra and dimension checks are implemented in
`independent_symbolic_ec_audit.py`. The numerical specialization is in
`independent_bounce_sensitivity.py`. Neither imports `core`, so agreement
with the v1 result is a reproduction of the stated effective equations, not
an independent derivation of the complete ECSK field theory.
