# Phase 11 — negative controls and scope limits

## 1. Why controls are needed

The Phase 11 result is an invariance under a list of assumptions. An invariance claim without controls can be mistaken for a general theorem. The controls below show which assumptions actually matter.

## 2. Assumption/effect table

| Assumption | What fails if it is dropped | Classification |
|---|---|---|
| `<S_ab>=0` | Mean derivative stress is nonzero; shear/vorticity terms can enter the acoustic block | essential |
| Isotropic second moment | Anisotropic spin variance can generate effective anisotropic stress | unresolved |
| `<D S>=D<S>` | A nonzero averaged spin-gradient source appears | essential |
| Ideal Weyssenhoff transport | Collision, torque or diffusion terms can couple spin to velocity | unresolved |
| No boundary spin flux | Surface polarization can change the interior source | unresolved |
| `q=alpha*n_f^2` | A different `q(n)` changes both the symbol and the conservation law | model-specific |
| Linearization in `S` | Higher spin moments can contribute | unresolved |
| Local inertial frame | Curvature couplings are lower order for the principal symbol | standard |
| `C_t=0` | A spin time-derivative coupling changes the determinant | verified counterexample |
| `C_x=0` | A spin spatial derivative could enter the Schur complement | verified structurally |

## 3. Nonzero spin time coupling

The audit constructs

```text
M_t = [[A, 0],
       [0, c_t]]
```

with a generic acoustic block and shows that the determinant differs from the factorized result when `c_t!=0`. A matter model in which the spin equation contains a velocity time derivative would therefore need a new principal-symbol analysis.

## 4. Nonzero background spin

With `S_background!=0`, the stress terms

```text
4 u_(a a^c S_b)c,  -2 sigma_(a^c S_b)c,  +2 omega_(a^c S_b)c
```

can contribute at first order in `delta u`. The audit models a velocity-gradient entry in the acoustic block and shows that the determinant changes. A polarized ensemble is therefore not covered.

## 5. Noncommuting average

If

```text
<D S> != D<S>,
```

the averaged derivative stress is a source even when `<S>=0`. This is a microscopic closure issue: an action or kinetic model must determine whether the average commutes. Phase 11 does not assume a specific noncommutative correction.

## 6. Anisotropic second moment

The Phase 7 isotropic correlation

```text
<S_ab S_cd>=(s^2/3)(h_ac h_bd-h_ad h_bc)
```

is a model assumption. An anisotropic covariance can generate different radial and tangential effective stresses. Phase 8 already recorded an axisymmetric covariance example with the same scalar `s^2` but unequal radial/tangential variances. That case is not covered by the factorization.

## 7. Boundary spin

A finite material surface can carry spin and torsion jumps. The principal symbol in the interior does not determine the boundary data. This remains a separate boundary-value problem.

## 8. What the controls establish

* The factorization is not an accident of notation; it depends on specific structural zeros.
* The most important vulnerabilities are background polarization and nonideal/ noncommuting spin dynamics.
* The result should be cited as a conditional lemma, not as a full Weyssenhoff theorem.

## 9. Summary

```text
unpolarized + commuting + ideal + isotropic:  factorization holds
polarized or nonideal:                        not covered
full tensor closure:                          BLOCKED
```
