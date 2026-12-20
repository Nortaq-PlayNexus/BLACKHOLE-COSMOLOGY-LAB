# Spin conservation and acceleration: independent check

## Source claim

Negreanu (2018), Chapter 4, p. 107, reports that in the Obukhov–Korotky formulation spin is conserved if and only if the fluid elements have no acceleration. This is a secondary-source statement; the original OK paper was not accessed.

## Independent derivation from the BHL transport equation

Use the Weyssenhoff/Frenkel conditions

```text
S_mn = -S_nm,   S_mn u^n = 0,   u^2 = 1,
S^2 = (1/2) S_mn S^mn,
```

and the BHL (arXiv:0706.2367v2) spin field equation (29):

```text
nabla_l(u^l S_mn)
  = 2 u^r u_[m nabla_|l|(u^l S_{r|n])].
```

Contract both sides with `S^mn`.

### Left side

```text
S^mn nabla_l(u^l S_mn)
  = u^l nabla_l S^2 + 2 Theta S^2
  = D_u S^2 + 2 Theta S^2.
```

### Right side

Let `Y_rn = nabla_l(u^l S_rn)`. The antisymmetrized term is

```text
2 u^r u_[m Y_r|n] S^mn
  = 2 u^r u_m S^mn Y_rn.
```

Expand `Y_rn = u^l nabla_l S_rn + Theta S_rn`. The expansion term is proportional to

```text
u^r S_rn = 0
```

by Frenkel. The remaining term is proportional to

```text
u_m S^mn = 0
```

by Frenkel. Therefore the right side vanishes identically.

## Result

```text
D_u S^2 + 2 Theta S^2 = 0
=> S^2 proportional to a^(-6) proportional to n_f^2
   (for n_f proportional to a^(-3)).
```

This derivation holds for **any acceleration**, because the acceleration is carried by `u^r`, and the Frenkel contraction removes it.

## Interpretation

**DERIVATION:** under BHL Eq. (29) plus Frenkel, the density-level spin magnitude scales with volume dilution regardless of acceleration. It supports the project’s `q proportional to n_f^2` magnitude scaling.

**UNRESOLVED:** Negreanu’s “spin conserved iff no acceleration” statement must refer to a different notion: spin-per-particle, spin-vector orientation, or a specific OK conservation law. Without the original OK text we cannot identify which.

The secondary claim does **not** invalidate the Phase 15 closure theorem or the magnitude scaling used by the project. It may constrain spin orientation/tilt, which is a separate question.

## Classification

- Established literature: BHL Eq. (29), Frenkel condition.
- Independently reproduced: the contraction identity above.
- Secondary-source dependent: the acceleration restriction.
- Unresolved: whether OK’s statement concerns direction, per-particle spin, or another current.
