# Phase 18: Frenkel preservation under acceleration

## Result: NEW DERIVATION from BHL Eq. (29) + Frenkel (conditional)

Start with BHL Eq. (29):

```text
D_u S_mn + Theta S_mn = 2 u^r u_[m D_u S_r|n].
```

In the rest frame `u^a=(1,0,0,0)`, `S_0i=0`, and `A^a=(0,A^i)`.

### Tilt component `(m,n)=(0,i)`

The left side is `D_u S_0i + Theta S_0i`; the right side is `D_u S_0i`. Therefore

```text
Theta S_0i = 0.
```

For `Theta != 0` this is an algebraic constraint `S_0i=0`. Differentiating it gives `Theta D_u S_0i + S_0i D_u Theta = 0`, hence `D_u S_0i=0` on the constraint.

### Contraction with `u^n` and `m=i`

Contracting Eq. (29) with `u^n` gives

```text
D_u(S_mn u^n) = S_mn A^n - u^r D_u S_rm.
```

For `m=i`, using `S_in u^n=0` and `S_i0=0`:

```text
0 - S_ij A^j = -D_u S_0i
=> D_u S_0i = S_ij A^j.
```

Combining with `D_u S_0i=0`:

```text
S_ij A^j = 0.
```

For `S_ij = epsilon_ijk s^k`, this is

```text
S_ij A^j = (A x s)_i = 0,
```

so the acceleration must be parallel to the spin vector (or the spin must vanish).

## Interpretation

- Geodesic flow (`A^a=0`) is always consistent.
- For nonzero expansion, a non-spin-aligned acceleration is inconsistent with the simultaneous assumptions `S_0i=0` and BHL Eq. (29).
- The resolution is not determined: it could require tilt `S_0i != 0`, a modified supplementary condition, or an additional spin equation.
- When `Theta=0`, the first constraint is empty and this argument does not apply.

This is a tilt/Frenkel consistency condition, not a proof that spin conservation requires geodesic flow.

## Classification

- Established literature: BHL Eq. (29).
- Independently reproduced: the antisymmetrization contraction.
- New derivation: the `Theta != 0` tilt-consistency condition.
- Conditional: on ideal BHL transport, Frenkel, and nonzero expansion.
- Unresolved: which modification restores consistency for non-parallel acceleration.
