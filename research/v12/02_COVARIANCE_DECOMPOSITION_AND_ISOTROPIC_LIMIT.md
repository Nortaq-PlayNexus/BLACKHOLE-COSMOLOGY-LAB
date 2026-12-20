# Phase 12 — covariance decomposition and isotropic limit

## 1. Definitions

In the fluid rest frame, spatial spin is a vector `s^i` related to the bivector by

```text
S_ij = epsilon_ijk s^k
(1/2) S_ij S^ij = s_i s^i.
```

The second moment is

```text
C_ij = <s_i s_j>
     = (sigma_s^2/3) h_ij + Pi_ij,
h_ij = spatial projector,
Pi_ij = Pi_ji,  Pi^i_i = 0,
sigma_s^2 = C^i_i.
```

The decomposition is exact and unique: `Pi_ij=C_ij-(sigma_s^2/3)h_ij`.

## 2. Positivity

`C_ij` is a covariance matrix, so it must be positive semidefinite. If `lambda_i` are the eigenvalues of `Pi_ij`, then

```text
C >= 0  <=>  sigma_s^2/3 + lambda_i >= 0 for every i.
```

A positive `sigma_s^2` alone is not enough: a sufficiently negative traceless part makes `C` indefinite. The audit records both a PSD witness and an indefinite counterexample.

## 3. Isotropic limit

Set `Pi_ij=0`. Then

```text
C_ij = (sigma_s^2/3) h_ij.
```

With the project's random-spin convention

```text
sigma_s^2 = s^2 = (hbar*c*n_f)^2/8,
q = kappa*s^2/4
  = kappa*(hbar*c)^2*n_f^2/32.
```

The isotropic variance is exactly the existing `q`. It shifts

```text
rho_eff = rho-q
p_eff   = p-q
W       = (1+w)*rho-2*q.
```

It does not introduce a new derivative structure. The acoustic polynomial remains

```text
lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

## 4. Anisotropic covariance

For `Pi_ij!=0`, the trace of the covariance is unchanged, so the isotropic `q` is unchanged at the trace level. The traceless part can contribute a traceless effective stress.

If the quadratic torsion correction maps covariance to stress through a linear algebraic map `L`, then

```text
U_ab[ C ] = U_ab[isotropic] + L_ab^ij Pi_ij.
```

The second term is an anisotropic stress, not a derivative term. Its exact coefficient depends on the spin action and is not fixed in Phase 12.

## 5. Background consistency

A nonzero traceless stress implies

```text
p_r != p_t.
```

A single FLRW scale factor requires `p_r=p_t` in the background. Therefore a model with anisotropic covariance cannot consistently be treated as homogeneous FLRW at the background level. It needs an anisotropic (for example Bianchi or LTB-like) geometry. That geometry is not constructed in Phase 12.

## 6. Classification

| Statement | Result |
|---|---|
| Decomposition is exact and unique | CONFIRMED |
| `C` PSD conditions are as stated | CONFIRMED |
| Isotropic variance equals `q` under the selected convention | CONFIRMED |
| Anisotropic covariance changes the trace part of the stress | REJECTED (trace-free) |
| Anisotropic covariance can produce anisotropic stress | CONFIRMED algebraically |
| Anisotropic covariance is consistent with a single FLRW scale factor | REJECTED |
| Directional acoustic speeds in an anisotropic background | NOT ESTABLISHED |

## 7. Conclusion

Finite isotropic variance is already represented by `q(n_f)`. Anisotropic covariance is a genuinely different background source, but its principal-symbol consequences cannot be decided in the FLRW block alone.
