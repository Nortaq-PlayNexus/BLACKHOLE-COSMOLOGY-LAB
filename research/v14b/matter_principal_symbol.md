# Matter-sector principal symbol

This is the matter sector only. It is not the complete gravitational principal symbol.

## Variables

```text
X = (delta n_f, delta rho, delta v, delta S_ij)
```

with `delta S_ij` the three independent spatial spin perturbations after Frenkel in the rest frame.

## Zero-background-spin block

At `<S_ij>=0` under ideal transport:

```text
M_t = [[1,          0, 0, 0],
       [-2*alpha*n, 1, 0, 0],
       [0,          0, W, 0],
       [0,          0, 0, I]]

M_x = [[0,          0, n, 0],
       [0,          0, W, 0],
       [-2*alpha*n, w, 0, D],
       [0,          0, 0, 0]]
```

where `W=(1+w)rho-2q`, `q=alpha*n^2`, and `D` is the linear derivative-spin coupling. The spin block has `M_t=I`, `M_x=0`; its velocity coupling is in the third row of `M_x`.

The determinant is

```text
det(M_x-lambda*M_t)
  = (-lambda)^m * lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The acoustic polynomial is unchanged. The spin sector contributes zero-speed modes. This reproduces the Phase 11/12 structural result.

## Nonzero background spin

If `<S_ab>!=0`, the spin-transport RHS contains `nabla u * S_background`, and the stress decomposition contains acceleration, shear and vorticity terms multiplied by the background spin. These add velocity-derivative couplings to the spin rows and to the acoustic block. The block-triangular factorization then fails.

The exact coupled matrix depends on:

* background spin orientation and magnitude;
* the spin supplementary condition;
* the derivative convention (Riemann–Cartan or torsion-eliminated);
* the equation of state and thermodynamics;
* boundary conditions.

It is not derived in the project.

## Constraint sector

The gravitational Hamiltonian and momentum constraints are known from Phase 5. The spin constraint algebra and gauge-fixed evolution equations are not. A matter-sector symbol cannot decide the full constrained spectrum.

## Gate

**GATE 5: CONDITIONAL / UNRESOLVED.**

* Conditional: the zero-background-spin matter block is explicitly assembled and factorizes.
* Unresolved: the nonzero-background, fully constrained matter–gravity symbol.
* No claim is made about the full Einstein–Cartan principal symbol.
