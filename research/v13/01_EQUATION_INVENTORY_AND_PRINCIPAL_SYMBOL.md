# Phase 13 — equation inventory and available principal symbol

## 1. Inventory

| Equation | Source | Class |
|---|---|---|
| Einstein–Cartan field equations with algebraic torsion elimination | Hehl et al. 1974; Popławski sources; Phases 2–7 | A |
| Weyssenhoff stress decomposition and spin transport | BHL arXiv:0706.2367, Eqs. (24) and (29) | A/C |
| Selected random-spin source `rho_eff=rho-q`, `p_eff=p-q`, `q=kappa*(hbar*c)^2*n_f^2/32` | Phase 3, Phase 7 | A/C |
| Effective matter conservation | Phase 7 Bianchi identity | B |
| Spherical Hamiltonian, radial-momentum and mixed constraints | Phase 5 geometry | A |
| FLRW constraint and acceleration identity | Phase 4; Phase 10 audit | A |
| Reduced matter principal symbol | Phase 7; Phases 9–12 | A under the declared closure |
| Spin covariance decomposition | Phase 12 | C |
| Ideal covariance transport | Phase 7/12 | C |
| Gauge choice and center/boundary conditions | not selected | D |
| Riemann–Cartan junction | not selected | D |

Class A: derived from an action or field equation. B: conservation identity. C: phenomenological closure. D: approximation or background restriction.

## 2. Available reduced symbol

In a local inertial frame, with `X=(delta n, delta rho, delta v)` and `W=(1+w)rho-2q`:

```text
M_t = [[1,0,0],[-2*alpha*n,1,0],[0,0,W]]
M_x = [[0,0,n],[0,0,W],[-2*alpha*n,w,0]]

det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q]
c_s^2 = [w*(1+w)*rho-2*q]/W.
```

Adding covariance modes `Y` with `M_t(Y)=I` and `M_x(Y)=0` gives

```text
det = (-lambda)^m * lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The covariance modes are zero-speed.

## 3. Gravitational constraints

The Phase 5 spherical constraints include

```text
G^t_t = (1-U^2)/R^2+H_perp^2+2*H_r*H_perp-2*D_r(U)/R = kappa*rho_eff
G^t_r = -2A/(N R)*[D_t(U)-a_r*R*H_perp] = -kappa*A*Q/N
G^r_r = (1-U^2)/R^2+2*D_t(H_perp)+3*H_perp^2-2*a_r*U/R = -kappa*p_r
G^theta_theta = ... = -kappa*p_t.
```

For the isotropic reduced source `Q=0`, `p_r=p_t=p_eff`, these are the Phase 5/7 equations. For the general anisotropic covariance source, `p_r!=p_t` and `Q` may be nonzero.

## 4. What cannot be assembled

A complete principal symbol for the physical system would require:

* the full spin-current principal part from a specified action;
* a gauge-fixed evolution system with lapse/shift or areal gauge conditions;
* constraint propagation equations;
* center and outer boundary data;
* a Riemann–Cartan junction;
* a closure for spin covariance and higher moments.

These are absent. The available reduced symbol is therefore a **matter-block** symbol, not the full gravitational–matter–spin–constraint symbol.

## 5. Comparison with Phases 11 and 12

* Phase 11 showed the derivative stress does not add a nonzero acoustic mode under the ideal unpolarized ensemble.
* Phase 12 showed covariance modes are zero-speed and raised the Jordan-block issue.
* Phase 13 shows the Jordan block can be removed by a constraint or gauge quotient in controlled examples, but cannot be classified as physical without the full constraint algebra.

## 6. Result

**CONDITIONAL / BLOCKED.** The reduced matter symbol is explicitly assembled. The full constrained Einstein–Cartan–Weyssenhoff principal symbol is not available from the repository's established equations, and no equation was invented to complete it.
