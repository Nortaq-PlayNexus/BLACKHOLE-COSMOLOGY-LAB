# Full spin-tensor evolution under the BHL transport equation

## Starting equation

BHL arXiv:0706.2367v2 Eq. (29):

```text
nabla_l(u^l S_mn)
  = 2 u^r u_[m nabla_|l|(u^l S_{r|n])].
```

## Expansion

```text
nabla_l(u^l S_mn) = D_u S_mn + Theta S_mn
nabla_l(u^l S_rn) = D_u S_rn + Theta S_rn.
```

The expansion term on the right is

```text
2 Theta u^r u_[m S_r|n]
  = Theta u^r (u_m S_rn - u_n S_rm)
  = 0
```

by Frenkel (`S_ab u^b=0`). Therefore

```text
D_u S_mn + Theta S_mn
  = 2 u^r u_[m D_u S_r|n].
```

## Local rest frame

Take `u^a=(1,0,0,0)` and `S_0i=0`. For spatial `m,n`, both `u_m` and `u_n` vanish, so the right side is zero. Hence

```text
D_u S_ij + Theta S_ij = 0.
```

Each independent spatial spin component is parallel transported and volume-diluted. There is no shear, vorticity or acceleration source in the ideal BHL equation. The Frenkel condition removes tilt (`S_0i=0`) at this order.

## Consequences

- `S^2=(1/2)S_ijS^ij` obeys `D_u S^2+2 Theta S^2=0`.
- With `n_f proportional to a^-3`, `S^2 proportional to n_f^2`.
- Spin orientation in an orthonormal comoving frame is constant up to a common scale; any apparent rotation comes from the frame, not from a physical torque in Eq. (29).
- Tilt is not generated under the ideal equation if it is initially zero.

## Closure variables

A minimal accelerated Weyssenhoff model uses:

```text
u^a, n_f, rho, p, S_ij
number conservation
raw energy conservation
effective radial momentum conservation
spin transport Eq. (29)
equation of state
```

Frenkel is the supplementary condition. Thermodynamic and boundary data are still required.

## Principal symbol

The spin equation has `M_t=I`, `M_x=0` in the local frame. The derivative spin stress couples into the acoustic rows algebraically through a spatial spin gradient. The determinant is block triangular:

```text
det = (-lambda)^m * lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The nonzero acoustic speeds are unchanged. The zero-speed sector can be defective if the spin-acoustic coupling does not annihilate the acoustic null vector. Real eigenvalues therefore do not establish strong hyperbolicity.

## Classification

- **Independently reproduced:** the contraction and the rest-frame tensor reduction from BHL Eq. (29) plus Frenkel.
- **Conditional:** closure of the matter system with the listed variables.
- **Unresolved:** strong hyperbolicity of the zero-speed sector, constraint quotient, boundary data.
- **Not established:** a full Einstein–Cartan principal symbol.

## Phase 15 compatibility

The magnitude result supports the `s=2` closure: `S^2 proportional to n_f^2`. It does not determine spin orientation or strong hyperbolicity. Phase 15 remains mathematically valid in its declared reduced family.

## Next step

Audit Pasmatsiou–Tsagas–Barrow’s 1+3 propagation and constraint equations against this tensor evolution, and determine whether their kinematic identities impose additional restrictions on tilt or shear.
