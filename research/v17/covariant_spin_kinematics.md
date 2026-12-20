# Covariant spin kinematics

## Rest-frame result

From BHL Eq. (29) and Frenkel:

```text
D_u S_mn + Theta S_mn = 2 u^r u_[m D_u S_r|n]
D_u S_ij + Theta S_ij = 0   (local rest frame, spatial i,j).
```

This is a covariant advection statement for the spin bivector, not a statement that all orientation observables are constant.

## Distinctions

- `D_u` is the covariant derivative along the fluid.
- The projected derivative `D_a` differs from the full derivative by acceleration terms.
- Fermi-Walker transport contains `u_(a A_b)`; parallel transport does not.
- A rotating orthonormal tetrad can show apparent rotation even when the spin vector is parallel transported.
- The shear eigenframe can rotate relative to the spin vector even when the spin bivector is transported.

## Where acceleration re-enters

Pasmatsiou et al. Eq. (62) contains `s^a A_a` and `s^{a(bc)} A_a u_b u_c`. These are spin-orientation couplings in the Raychaudhuri equation, not terms in the magnitude identity `D_u S^2+2 Theta S^2=0`.

## Frenkel preservation

Frenkel is `S_ab u^b=0`. Differentiating:

```text
D_u(S_ab u^b) = (D_u S_ab)u^b + S_ab A^b.
```

The second term need not vanish for arbitrary spin and acceleration. Preservation is therefore not automatic; it requires the transport equation to enforce it or a separate supplementary-condition evolution. This remains **UNRESOLVED** for the full accelerated model.

## Classification

- Independently reproduced: magnitude contraction under BHL Eq. (29)+Frenkel.
- Established literature: acceleration-spin terms in the EC Raychaudhuri equation.
- Unresolved: Frenkel preservation under acceleration and the complete orientation equations.
