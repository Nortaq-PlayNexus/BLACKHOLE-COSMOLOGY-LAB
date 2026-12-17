# Phase 7 — random-spin and correlation analysis

## 1. Moments must not be conflated

At each spacetime point distinguish

```text
M1_ab       = <S_ab>,
C_abcd      = <S_ab S_cd>,
<T_ab(S)>   = ensemble average of the nonlinear stress.
```

The identities

```text
M1_ab = 0,
C_abcd = isotropic,
```

do not follow from the scalar relation `q=alpha*n_f^2`. Conversely, an
isotropic `C_abcd` does not by itself set a derivative term linear in `S_ab`
to zero unless averaging and differentiation commute.

## 2. Isotropic second moment

With

```text
h_ab = g_ab-u_a u_b
```

and all spin indices spatial, the isotropic bivector correlation is

```text
C_abcd
  = (s^2/3)(h_ac h_bd-h_ad h_bc).                   (1)
```

In a comoving orthonormal frame let `S_ij=epsilon_ijk sigma_k`. Then

```text
<sigma_i sigma_j> = (s^2/3) delta_ij,
(1/2)<S_ij S^ij> = s^2.                             (2)
```

The factor `1/3` is fixed by the spin-scalar contraction. The independent
SymPy audit checks both the tensor form and the contraction.

The selected fermionic reduction is

```text
s^2 = (hbar*c*n_f)^2/8,
q   = kappa*s^2/4
    = kappa*(hbar*c)^2*n_f^2/32.                   (3)
```

## 3. What spherical symmetry permits

Spherical symmetry of the macroscopic fields leaves a preferred radial
direction at every noncentral point. A spin-vector covariance can therefore
be axisymmetric rather than isotropic:

```text
<sigma_i sigma_j>
 = diag(sigma_parallel^2,
        sigma_perp^2,
        sigma_perp^2)                              (4)
```

in a radial orthonormal basis. Isotropy is the additional condition
`sigma_parallel^2=sigma_perp^2`. A radial mean polarization is also
compatible with the local isotropy group unless it is excluded by the
ensemble definition. Thus neither zero mean nor isotropic correlations are
consequences of spherical symmetry alone.

The distinction is physically important:

* anisotropic `C` changes the quadratic torsion correction into different
  radial and tangential terms;
* a nonzero `M1` permits a macroscopic spin orientation and derivative
  stress;
* a radial gradient of a zero-mean realization can produce nonzero
  realization-level flux even when the ensemble-mean flux vanishes.

## 4. Does ideal transport preserve the isotropic moment?

For the density-level transport equation derived in
`03_SPIN_TRANSPORT_DERIVATION.md`,

```text
P P D_u S + Theta*S = 0,
```

the correlation obeys

```text
P^4 D_u C + 2 Theta*C = 0.                           (5)
```

The isotropic expression (1) solves (5) if:

1. all realizations share the same `u^a`;
2. `D_u` commutes with the ensemble average;
3. there are no collision/torque/source terms;
4. the spatial frame is treated covariantly rather than held fixed while
   the flow shears;
5. boundary data do not inject a non-isotropic incoming population.

Under these conditions, the isotropic second moment is a consistent
statistical reduction even in an inhomogeneous radial flow. This is a
conditional result, not an unconditional property of “random spins.”

## 5. Averaging the derivative stress

The BHL source contains terms linear in the spin and its spatial derivative:

```text
q_a^(S) = -D^b S_ab + 2 a^b S_ab,
pi_ab^(S) =
    -2 sigma_(a^c S_b)c
    +2 omega_(a^c S_b)c.                             (6)
```

For deterministic `u`, `a`, `sigma`, and `omega`, the following implication
is valid under a smooth commuting ensemble average:

```text
<S_ab>=0
  => <D^c S_ac>=D^c<S_ac>=0
  => <q_a^(S)>=0,
     <pi_ab^(S)>=0.                                  (7)
```

The scalar quadratic term does not vanish; it is precisely what supplies
the selected `q`. Equation (7) is the formal reason the statistical model
can reduce to a scalar perfect source.

It fails or becomes incomplete if any of the following is present:

* spin-dependent velocity fields;
* a nonzero polarization mean;
* a collision/torque term correlated with `S`;
* nonsmooth/distributional boundary data;
* a noncommuting limit between spatial averaging and differentiation;
* a spin-current or diffusion term not represented by `u^a S_bc`.

## 6. Register of assumptions

| Assumption | Consequence | Status |
|---|---|---|
| `M1_ab=0` at the initial surface | no mean spin vector | explicit model input |
| `C_abcd` isotropic initially | scalar quadratic correction | explicit model input |
| common `u^a` for all members | linear transport closes on moments | explicit model input |
| collisionless/passive ideal transport | no new orientation source | conditional |
| average commutes with `D_u` and `D_r` | derivative stress averages as expected | conditional regularity assumption |
| comoving material boundary | no spin/number inflow | boundary choice |
| fixed `s^2/n_f^2` | selected coefficient persists | initial-data plus transport condition |

## 7. Result

The earlier blanket statement “isotropy preservation is unresolved” can be
refined:

* **For the explicitly stated ideal statistical moment model:** preservation
  is derived conditionally from the tensor transport equation.
* **For an unspecified full Weyssenhoff medium:** preservation remains
  unresolved because the ensemble, microscopic flow, collision law, and
  boundary prescription have not been selected.

This refinement justifies a conditional theoretical model but does not
justify relabelling every scalar trajectory as a generic Weyssenhoff solution.

