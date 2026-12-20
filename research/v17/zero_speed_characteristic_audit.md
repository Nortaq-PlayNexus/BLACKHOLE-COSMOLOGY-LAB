# Zero-speed characteristic audit

## Matter variables

```text
acoustic: (delta n, delta rho, delta v)          3
spin:     delta S_i after Frenkel                 3
covariance: sigma_s^2 and Pi_A                   6
total                                            12
```

## Principal matrices

```text
M_t = diag(A_acoustic, I_9)
M_x = [[B_acoustic, D_spin, D_covariance],
       [0,          0,      0],
       [0,          0,      0]]
```

```text
det = (-lambda)^9 * lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

When `c_s^2 != 0`, the acoustic block has exactly one zero eigenvector `e0`. On the zero-speed generalized eigenspace, the nilpotent part maps spin/covariance to `e0` and maps `e0` to zero. Hence `N^2=0` and Jordan blocks have size at most 2. A size-2 block is still enough to violate strong hyperbolicity.

The geometric multiplicity is `10 - rank(D restricted to the zero sector)`. Constraints that remove the spin directions in the image of `D` can restore diagonalizability; constraints that do not, cannot.

At `c_s^2=0` the acoustic block has a further zero mode and chains can be longer. This boundary needs a separate treatment.

## What is established

- The nonzero acoustic speeds are unchanged by the zero-speed sector.
- Real eigenvalues do not imply diagonalizability.
- The maximal Jordan block size in the interior is 2 under the stated block structure.

## What is not established

- The full constrained quotient.
- The symmetrizer/uniform bound.
- Whether the physical spin directions lie in the kernel of `D`.
