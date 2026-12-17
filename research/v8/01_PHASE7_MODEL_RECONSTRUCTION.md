# Phase 8 — Phase 7 model reconstruction

## 1. Fixed convention

Phase 8 retains only the audited random-spin/Weyssenhoff branch:

```text
signature:       (+---)
kappa:           8*pi*G/c^4
s^2:             (hbar*c*n_f)^2/8
q:               kappa*s^2/4
                 = kappa*(hbar*c)^2*n_f^2/32
rho_eff:         rho-q
p_eff:           p-q
```

The minimally coupled Dirac-spinor branch with `p_eff=p+q` and its distinct
coefficient is not substituted.

## 2. Statistical assumptions

The scalar source is a declared ensemble reduction. It requires all of the
following:

1. a common macroscopic four-velocity for the ensemble;
2. a Frenkel-type spatial spin tensor;
3. zero first spin moment, `<S_ab>=0`;
4. an initially isotropic second moment,
   `<S_ab S_cd>=(s^2/3)(h_ac h_bd-h_ad h_bc)`;
5. ideal density-level spin transport;
6. commuting, sufficiently regular averaging and differentiation;
7. fixed transported `s^2/n_f^2=(hbar*c)^2/8`;
8. particle-number conservation;
9. no unmodelled torque, diffusion, collision polarization, or boundary
   injection;
10. a declared raw equation of state, here `p=w*rho`;
11. `Q=0` and `p_r=p_t=p-q` as ensemble-mean consequences;
12. effective, rather than simultaneous raw and effective, radial conservation.

These are model assumptions. None follows from spherical symmetry alone.

## 3. Conditions for an isotropic effective source

Under the assumptions above, the linear derivative-spin terms have zero
ensemble mean and the averaged source is

```text
<T^a_b> =
    diag(rho-q, -(p-q), -(p-q), -(p-q)).
```

Thus the reduced source is isotropic only while the averaging hypotheses
remain valid. A radial gradient does not by itself invalidate the reduction,
but it makes the required common-flow transport, commuting-average, and
boundary assumptions operational rather than decorative.

The full realization-level source can instead contain

```text
Q != 0,
p_r != p_t,
```

because spin divergence, acceleration, shear, vorticity, and orientation
correlations are available. A zero ensemble mean does not remove a
non-commuting derivative or a boundary layer.

## 4. Independent scalar identities

Let

```text
Theta = H_r + 2 H_perp,
q = alpha*n_f^2,
alpha = kappa*(hbar*c)^2/32.
```

The declared matter equations are

```text
D_t(n_f) + n_f*Theta = 0,
D_t(rho) + (rho+p)*Theta = 0,
D_t(q) + 2*q*Theta = 0,
D_t(rho_eff) + (rho_eff+p_eff)*Theta = 0,
p = w*rho.
```

The final identity is exact after the first three are assumed. It is not a
new derivation of the full spin-current dynamics.

## 5. Local matter symbol

For

```text
X = (delta n_f, delta rho, delta v)
W = rho_eff+p_eff = (1+w)*rho - 2*q,
```

the Phase 7 local principal matrices are

```text
M_t = [[1,       0, 0],
       [-2*a*n,  1, 0],
       [0,       0, W]],

M_x = [[0,  0, n],
       [0,  0, W],
       [-2*a*n, w, 0]].
```

Their characteristic determinant is

```text
det(M_x-lambda*M_t)
 = lambda * (-lambda^2*W + w*(1+w)*rho - 2*q).
```

The two nonzero matter speeds therefore satisfy

```text
c_spin^2 =
  [w*(1+w)*rho - 2*q] / [(1+w)*rho - 2*q].
```

This is a matter-block result only. It is not the principal symbol of a
gauge-fixed Einstein–Cartan system.

## 6. Reconstruction verdict

The independent Phase 8 audit reproduces the coefficient, transport
identities, source divergence, homogeneous reduction, and local symbol.
Therefore the Phase 7 *algebraic/statistical reduction* is internally
consistent.

That result does not pass the dynamical gate. The reconstruction does not
supply a radial gauge, constraint-propagating Einstein formulation, maintained
center, outer characteristic data, or Riemann–Cartan boundary prescription.
