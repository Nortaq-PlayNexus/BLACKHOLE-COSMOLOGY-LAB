# Phase 19: covariant Frenkel audit

## Source equation

BHL arXiv:0706.2367v2 Eq. (29), with `S_ab=-S_ba`, `S_ab u^b=0`, `u^2=1`:

```text
nabla_l(u^l S_mn) = 2 u^r u_[m nabla_|l|(u^l S_r|n)].
```

## Covariant derivation

Expand the left side:

```text
D_u S_mn + Theta S_mn = 2 u^r u_[m D_u S_r|n].
```

Define `C_m = S_mn u^n`. Then

```text
D_u C_m = (D_u S_mn)u^n + S_mn A^n.
```

Contracting the transport equation with `u^n` gives the identity

```text
(D_u S_mn)u^n = -u^r D_u S_rm,
```

so

```text
D_u C_m = -u^r D_u S_rm + S_mn A^n.
```

This is an identity on the Frenkel surface; it does **not** by itself determine `D_u C_m`.

## Rest-frame components

With `u=(1,0,0,0)`, `S_0i=0`, `A^a=(0,A^i)`:

- the `(0,i)` component of Eq. (29) gives `Theta S_0i = 0`;
- for `Theta != 0`, this enforces `S_0i=0`; differentiating that constraint gives `D_u S_0i=0`;
- preservation of `C_i=-S_0i` then requires `S_ij A^j=0`.

For `S_ij=epsilon_ijk s^k`, the last condition is `A x s = 0`: acceleration parallel to the spin vector.

## Correction to Phase 18

Phase 18 wrote `D_u S_0i = S_ij A^j` as if it followed directly from Eq. (29). It follows only after assuming `D_u C_i=0`, which is precisely the preservation condition being tested. The final necessary condition `S_ij A^j=0` survives for `Theta != 0` and `S_0i` constrained to zero, but the intermediate inference must be labelled conditional, not independent.

## Tetrad transport

The condition `S_mn A^n=0` is a tensor equation. A change of spatial tetrad rotates its components but cannot make a nonzero vector zero. Phase 18’s `D_u S_0i=0` came from differentiating the algebraic constraint `Theta S_0i=0`, not from a tetrad connection term. A Fermi-Walker or parallel-transported tetrad changes component expressions, not the tensor condition.

## Expansion-free branch `Theta=0`

When `Theta=0`, the algebraic constraint is empty. Frenkel preservation requires

```text
D_u C_i = -D_u S_0i + S_ij A^j = 0.
```

This can be satisfied by a nonzero tilt evolution

```text
D_u S_0i = S_ij A^j,
```

so there is no acceleration-parallel restriction in this branch. But Eq. (29) does not determine `D_u S_0i`; an additional supplementary-condition evolution equation or initial-data rule is required. The branch is degenerate, not decided.

## Supplementary conditions

The Frenkel condition `S_ab u^b=0` is not interchangeable with the Tulczyjew-Dixon condition `S_ab p^b=0`. They use different reference vectors and imply different spin degrees of freedom. No Tulczyjew condition was inserted into the BHL model; that would require a separate derivation.

## Minimum accelerated closure

The current equations are insufficient for generic accelerated flow. The minimum additional input is one of:

- an explicit evolution equation for the supplementary condition;
- a modified spin-current transport law with a derived torque;
- a different, derived supplementary condition.

No such term is invented here.

## Spin magnitude

The contraction `D_u S^2+2 Theta S^2=0` remains valid on the Frenkel surface under BHL Eq. (29), independent of the tilt ambiguity. Hence `S^2 proportional to n_f^2` for `n_f proportional to a^-3`. This supports the Phase 15 `s=2` magnitude closure. It does not establish orientation consistency or strong hyperbolicity.

## Classification

- Independently reproduced: the magnitude contraction.
- New correction: Phase 18’s tilt inference is conditional; the `Theta != 0` parallel-acceleration condition is a necessary preservation condition if tilt is fixed to zero.
- Conditional result: `Theta=0` allows compensating tilt evolution.
- Unresolved: the complete accelerated Weyssenhoff matter system and its constrained principal symbol.
