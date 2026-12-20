# Phase 20: variational origin of the Weyssenhoff spin closure

## Decision

**UNRESOLVED.** No complete variational matter action could be reconstructed from the sources actually inspected.

## What is established

- BHL arXiv:0706.2367v2 present the spin field equation as Eq. (29) and the effective stress as Eq. (24). They do not derive Eq. (29) from an action in that paper; they attribute the effective-GR reduction with Frenkel to Obukhov–Korotky.
- Negreanu (2018), Chapter 4, transcribes an OK Lagrangian, Eq. (4.6), and OK field equations, Eqs. (4.2)-(4.9). This is a secondary transcription, not the original paper.
- The direct OK 1987, Ray–Smalley 1983 and Ray–Smalley 1987 full texts remain inaccessible. APS endpoints return 403; the third-party Ray–Smalley and de Ritis PDF host resets the connection.

## Frenkel evolution

For `C_a=S_ab u^b`:

```text
D_u C_m = (D_u S_mn)u^n + S_mn A^n.
```

The BHL transport equation gives only the identity

```text
(D_u S_mn)u^n = -u^r D_u S_rm,
```

so `D_u C_m` is not determined without an extra equation. Initial imposition of Frenkel is not preservation.

In the rest frame the `(0,i)` component gives `Theta*S_0i=0`. For `Theta!=0` and tilt fixed to zero, preservation requires `S_ij A^j=0` (acceleration parallel to spin). For `Theta=0`, tilt can evolve as `D_u S_0i=S_ij A^j`; an extra supplementary-condition equation is still needed.

## Minimum missing input

One of:

1. a primary variational formulation with the complete matter variables, multipliers and spin current;
2. a derived multiplier equation enforcing the supplementary condition;
3. a constitutive spin-torque law from an identified microscopic model.

No such term was invented.

## Stress tensor

The relations `rho_s=rho-kappa*S^2`, `p_s=p-kappa*S^2` are displayed in BHL and in Negreanu's transcription of OK. Their normalization relative to the project's `q=kappa*s^2/4` is unresolved unless the spin tensors are related by a proven conversion.

## Phase 15

The magnitude contraction

```text
D_u S^2 + 2*Theta*S^2 = 0
```

remains valid on the Frenkel surface under BHL Eq. (29). It supports `S^2 proportional to n_f^2` and the `s=2` reduced closure. It does not establish orientation consistency or strong hyperbolicity.

## Classification

- Established literature: BHL Eqs. (24), (29); Negreanu's transcription of OK.
- Independently reproduced: the magnitude contraction and the Frenkel-preservation identity.
- Conditional: the `Theta!=0` parallel-acceleration requirement with fixed zero tilt.
- Unresolved: the complete action, multiplier equation, supplementary-condition evolution and constrained principal symbol.
