# Phase 9 — independent reconstruction of Phase 8

## 1. Phase 8 record verified

```text
Phase 8 branch:        research/v8-dynamical-collapse
Phase 8 final commit:  5c7a13a
Phase 8 starting base: 64a8d58
Phase 8 decision:      C, NO-GO for a dynamical solver
Phase 8 solver:        not implemented
```

The Phase 8 artifact manifest hashes 31 files and matches the working tree.
The Phase 8 final report explicitly withholds claims of collapse, singularity
avoidance, a dynamical bounce, a horizon, an exterior, a separate universe and
a baby universe.

The two inequalities under audit appear in
`research/v8/06_BOUNCE_ANALYSIS.md`:

```text
causal sound-speed bound: q <= w*(1+w)*rho/2
positive-acceleration threshold: q > (1+3*w)*rho/4
```

For radiation `w=1/3` these become `q<=2*rho/9` and `q>rho/2`.

## 2. Model reconstructed

The selected source is the random-spin/Weyssenhoff reduction:

```text
signature:  (+---)
kappa:      8*pi*G/c^4
s^2:        (hbar*c*n_f)^2/8
q:          kappa*s^2/4 = kappa*(hbar*c)^2*n_f^2/32
rho_eff:    rho-q
p_eff:      p-q
p:          w*rho
```

The declared matter equations are

```text
D_t(n_f) + n_f*Theta = 0
D_t(rho) + (rho+p)*Theta = 0
D_t(q) + 2*q*Theta = 0
D_t(rho_eff) + (rho_eff+p_eff)*Theta = 0
```

The last line is an identity of the first three together with
`q proportional to n_f^2`; it is not a derivation of the full Weyssenhoff
spin-current equations.

## 3. Causal bound reconstructed

In a local inertial frame, with perturbations

```text
X = (delta n_f, delta rho, delta v)
W = rho_eff+p_eff = (1+w)*rho-2*q
```

the principal matrices are

```text
M_t = [[1,          0, 0],
       [-2*alpha*n, 1, 0],
       [0,          0, W]]

M_x = [[0,          0, n],
       [0,          0, W],
       [-2*alpha*n, w, 0]]
```

and

```text
det(M_x-lambda*M_t)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The nonzero acoustic roots satisfy

```text
c_s^2 = [w*(1+w)*rho-2*q] / [(1+w)*rho-2*q].
```

For `W>0`:

```text
c_s^2 >= 0  <=>  q <= w*(1+w)*rho/2
c_s^2 <= 1  <=>  w <= 1.
```

For radiation,

```text
c_s^2 = [4*rho/9-2*q] / [4*rho/3-2*q]
      = [2-9*x] / [6-9*x],   x=q/rho.
```

The causal bound is `x<=2/9`.  At `x=2/9`, `c_s^2=0`; for
`2/9<x<2/3`, `c_s^2<0`; at `x=2/3`, `W=0`; for `x>2/3`, `W<0` and
`c_s^2>1`.

## 4. Bounce threshold reconstructed

For FLRW,

```text
H^2+k/a^2 = (kappa/3)*rho_eff
d(rho_eff)/dt + 3*H*(rho_eff+p_eff) = 0.
```

Differentiating the constraint and using conservation gives

```text
a_ddot/a = -(kappa/6)*(rho_eff+3*p_eff)
         = -(kappa/6)*[(1+3*w)*rho-4*q].
```

Positive acceleration therefore requires

```text
q > (1+3*w)*rho/4.
```

This is necessary at a turning point.  It is not sufficient: a bounce also
requires `H=0`, a solution through the turn, and regularity conditions.

## 5. Comparison table

| Phase 8 statement | Independent Phase 9 result | Status |
|---|---|---|
| `q<=2*rho/9` for radiation | Reproduced exactly for the reduced matter block | Confirmed with scope qualification |
| `q>rho/2` for positive acceleration | Reproduced as a necessary condition | Confirmed; not sufficient |
| Gap `(1-w)*(1+2*w)/4` | Reproduced algebraically | Confirmed |
| Bounds incompatible for `0<=w<1` | Confirmed; `w=1` is a degenerate meeting | Confirmed |
| "Causal domain" | Principal-symbol hyperbolicity plus subluminality of the matter block | Needs qualification |
| "Sufficient bound" | In fact exact for the matter block under `W>0` | Sharpened |
| Effective versus ordinary density | Both inequalities use raw `rho` and `q` | No confusion found |

## 6. Same density, frame, average and slice?

The two inequalities refer to the same raw energy density `rho`, the same spin
correction `q`, the same comoving flow and the same ensemble reduction.  The
causal bound is local; the acceleration threshold is evaluated on a
homogeneous FLRW slice.  There is no mismatch of density definition.

A possible error would be to replace `rho` by `rho_eff` in the sound-speed
formula.  That replacement is not made by Phase 8 and is mathematically wrong.
At a flat turning point `rho_eff=0`, but

```text
c_s^2(x=1) = w+2,
```

which is `7/3` for radiation, not zero.  The effective density is the
gravitational source, not the normalization of the matter characteristics.

## 7. Corrections to scope, not to algebra

No algebraic error was found in the two Phase 8 inequalities.  Three scope
corrections are required:

1. The "causal domain" is a condition on the reduced matter principal symbol,
   not a proof that the complete Einstein–Cartan spacetime is causal.
2. The "bounce threshold" is a necessary positive-acceleration condition, not
   a bounce criterion.
3. At `w=1`, the two bounds meet at `x=1` where `W=0`; this is a degenerate
   boundary, not an admissible regular bounce.

## 8. Reconstruction verdict

The Phase 8 inequalities are independently confirmed for the selected
reduced model.  They are incompatible for `0<=w<1`.  The result does not
generalize to every Einstein–Cartan matter action, and it does not establish a
collapse or a bounce in either direction.
