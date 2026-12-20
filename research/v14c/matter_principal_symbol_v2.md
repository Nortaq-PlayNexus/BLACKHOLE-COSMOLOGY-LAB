# Matter-sector principal symbol v2

This is not the full Einstein-Cartan principal symbol.

## Variable ordering

```text
X = (delta n, delta rho, delta v, delta S_a, delta Pi_A)
```

- `delta S_a`: independent spatial spin perturbations (three after Frenkel).
- `delta Pi_A`: five traceless covariance components.
- `sigma_s^2` is an algebraic/thermodynamic variable in this reduced treatment.

## Principal matrices

At zero background spin and ideal transport:

```text
M_t = diag( A_acoustic, I_spin, I_covariance )
M_x = [[ B_acoustic, D_spin, D_covariance ],
       [ 0,           0,      0 ],
       [ 0,           0,      0 ]]
```

with the acoustic block

```text
A_acoustic = [[1,          0, 0],
              [-2*alpha*n, 1, 0],
              [0,          0, W]]

B_acoustic = [[0,          0, n],
              [0,          0, W],
              [-2*alpha*n, w, 0]]

W = (1+w)*rho-2*q.
```

## Determinant

```text
det(M_x-lambda*M_t)
  = (-lambda)^m * lambda * [-W*lambda^2+w*(1+w)*rho-2*q].
```

## Multiplicities

```text
eigenvalue 0: algebraic multiplicity m+1
acoustic zero mode: multiplicity 1 in the polynomial
spin/covariance modes: m zero-speed modes
nonzero acoustic roots: +/(-) sqrt([w*(1+w)*rho-2*q]/W)
```

The geometric multiplicity of the zero sector depends on the derivative couplings `D_spin` and `D_covariance`. A nonzero coupling can produce a Jordan block even though the nonzero acoustic roots are unchanged.

## Parameter dependence

- `c_s^2` depends on `w` and `x=q/rho`.
- The Jordan structure depends on the derivative couplings and on any nonzero background spin.
- Anisotropic covariance adds the PSD constraint `sigma_s^2/3+eigenvalue(Pi)>=0`.

## Constraints not included

- Gravitational Hamiltonian and momentum constraints.
- Spin constraint algebra.
- Gauge conditions.
- Boundary/junction conditions.

## Gate F

**CONDITIONAL.** A reproducible matter-sector symbol is established for the zero-background-spin ideal block. The fully constrained symbol is not.
