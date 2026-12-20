# Phase 14 spin-current closure audit

## What is known

For the Weyssenhoff/Frenkel model:

```text
S_ab = -S_ba
S_ab*u^b = 0
s^2 = (1/2)*S_ab*S^ab
s^2 = (hbar*c*n_f)^2/8
q = kappa*s^2/4
```

In the rest frame `u^a=(1,0,0,0)`, the Frenkel condition sets `S_0i=0`, leaving the three independent components of `S_ij`. The spin second moment is a symmetric 3x3 matrix:

```text
C_ij = <s_i s_j>
     = (sigma_s^2/3)*h_ij + Pi_ij,
```

with one variance and five trace-free covariance components.

## What is derived conditionally

Under the ideal projected transport equation

```text
nabla_l(u^l S_mn)
  = 2*u^r*u_[m*nabla_|l|(u^l S_{r|n]}),
```

the scalar moments satisfy

```text
D_u(s^2) + 2*Theta*s^2 = 0
D_u(C_abcd) + 2*Theta*C_abcd = 0
```

when the average commutes with the derivative and no spin source or boundary flux is present. The principal part at zero background spin is advective; velocity-gradient couplings require a nonzero background polarization.

## What is not derived

* A complete spin-current tensor from a specified matter action.
* The derivative spin stress with all its radial, tangential, heat-flux and acceleration terms.
* The evolution of the traceless covariance under shear.
* The boundary spin current and surface junction conditions.
* A gauge-fixed spin constraint algebra.

These are missing physics. The project's own Phase 6 inventory records them as unresolved.

## Defensible alternatives kept separate

| Model | Spin-current content | Status |
|---|---|---|
| Weyssenhoff random-spin reduction | ideal transport, zero mean, isotropic second moment | conditional |
| Dirac spinor | different coefficient and pressure sign; requires its own thermodynamics | separate branch |
| Kinetic spin hydrodynamics | needs a kinetic equation and collision term | blocked |
| General anisotropic effective matter | independent p_r, p_t, Q | phenomenological, not Weyssenhoff |

The models are not combined.

## Consequence for the principal symbol

The reduced acoustic block is available:

```text
det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q]
W = (1+w)*rho-2*q.
```

The complete gravitational–matter–spin–constraint principal matrix is not available. Its construction requires the missing spin-current principal part and a gauge-fixed EC evolution system. A Jordan-block result in a toy reduction cannot be promoted to a physical characteristic defect.

## Classification

**FACT:** the Frenkel condition leaves three spatial spin components.

**CONDITIONAL RESULT:** the covariance transport identities hold under the stated ensemble assumptions.

**UNRESOLVED:** the full spin-current principal part and its constraint algebra.

**NO-GO NOT ESTABLISHED:** the missing closure is not proof that Einstein–Cartan theory fails.
