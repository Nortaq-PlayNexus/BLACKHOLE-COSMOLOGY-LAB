# Phase 11 — principal-symbol factorization

## 1. Block form

Let `X` be the acoustic variables `(delta n, delta rho, delta v)` and let `Y` be the spin perturbations. Write the principal system as

```text
M_t partial_t [X;Y] + M_x partial_x [X;Y] = lower order,

M_t = [[A, 0],
       [C_t, I]]

M_x = [[B, D],
       [C_x, 0]].
```

For the ideal unpolarized ensemble:

* `C_t=0`: the spin equation has no velocity time-derivative coupling;
* `C_x=0`: the spin principal part is advection with zero spatial propagation in the local fluid frame;
* `D` represents the derivative spin stress coupling into the acoustic equations.

## 2. Determinant lemma

```text
(M_x-lambda*M_t)
  = [[B-lambda*A, D],
     [C_x,        -lambda*I]].
```

For `C_x=0`:

```text
det(M_x-lambda*M_t)
  = det(-lambda*I) * det(B-lambda*A)
  = (-lambda)^m det(B-lambda*A).
```

The coupling `D` does not enter. The spin determinant contributes only the zero-speed factor `(-lambda)^m`.

If `C_x!=0`, the Schur complement is

```text
(-lambda)^m det(B-lambda*A + D*C_x/lambda),
```

so a spin equation with its own spatial derivative could change the acoustic roots. In the ideal zero-background case, `C_x=0`.

## 3. Acoustic block

The acoustic block is the Phase 9 block:

```text
A = [[1,          0, 0],
     [-2*alpha*n, 1, 0],
     [0,          0, W]]

B = [[0,          0, n],
     [0,          0, W],
     [-2*alpha*n, w, 0]]

W = (1+w)*rho-2*q.
```

```text
det(B-lambda*A)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q].
```

The nonzero acoustic speeds are

```text
c_s^2 = [w*(1+w)*rho-2*q]/W.
```

The quadratic spin perturbation `delta q=q'(n) delta n` is part of this block; it is not a separate spin mode.

## 4. Full determinant

```text
det(M_x-lambda*M_t)
  = (-lambda)^m * lambda * [-W*lambda^2+w*(1+w)*rho-2*q].
```

The acoustic roots are unchanged. The spin sector contributes `m` zero-speed advective modes.

## 5. Negative controls

### Nonzero spin time coupling

If `C_t!=0`, the determinant is no longer the product above. The symbolic audit computes a generic example and shows a nonzero difference.

### Nonzero background spin

If the background spin is nonzero, the stress decomposition produces a velocity-gradient term in the acoustic block `B`. The audit models this as an added `S0` entry and shows that the acoustic determinant changes.

Both controls demonstrate that the invariance is a consequence of the stated assumptions, not a universal property of spinning matter.

## 6. Interpretation

The factorization is a structural result about the averaged ideal Weyssenhoff system at linear order. It does not prove that the spin perturbations are dynamically irrelevant in every sense. They can carry initial data and can source heat flux in individual realizations. They do not add an acoustic characteristic speed under the declared assumptions.

## 7. Summary

| Claim | Result |
|---|---|
| Spin sector factorizes when `C_t=C_x=0` | yes |
| Derivative coupling `D` changes acoustic roots | no |
| Spin adds `m` zero-speed modes | yes |
| Factorization survives `C_t!=0` | no |
| Factorization survives nonzero background spin | no |
| Factorization establishes full spin dynamics | no |
