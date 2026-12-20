# Phase 12 — principal symbol and strong hyperbolicity

## 1. Block system

Write the principal system as

```text
M_t d_t X + M_x d_x X = lower order,

M_t = [[A, 0],
       [C_t, I]]

M_x = [[B, D],
       [C_x, 0]]
```

where `X` contains the acoustic variables and the covariance modes are the second block.

For ideal covariance transport:

```text
C_t = 0   (no velocity time-derivative in the covariance equation)
C_x = 0   (advective covariance principal part)
```

Then

```text
det(M_x-lambda*M_t)
  = det(-lambda*I) det(B-lambda*A)
  = (-lambda)^m det(B-lambda*A).
```

The coupling `D` does not change the determinant. The covariance modes contribute `m` zero-speed factors.

## 2. Acoustic polynomial

The acoustic block is

```text
det(B-lambda*A)
  = lambda*[-W*lambda^2+w*(1+w)*rho-2*q],
W = (1+w)*rho-2*q.
```

The nonzero speeds are

```text
c_s^2 = [w*(1+w)*rho-2*q]/W.
```

This is the Phase 9 expression. The covariance does not add a nonzero root.

## 3. Weak versus strong hyperbolicity

A first-order system is:

* **weakly hyperbolic** if every eigenvalue of the principal symbol is real;
* **strongly hyperbolic** if, in addition, the principal symbol is diagonalizable with a uniformly bounded eigenvector matrix (or admits a positive-definite symmetrizer).

Real eigenvalues alone do not imply strong hyperbolicity.

## 4. Jordan-block counterexample

The nilpotent matrix

```text
J = [[0,1,0],
     [0,0,1],
     [0,0,0]]
```

has the single real eigenvalue `0`, but geometric multiplicity `1` and a Jordan chain of length 3. It is not diagonalizable.

A simpler coupled zero-speed sector is

```text
M_t = I,
M_x = [[0,0,0],
       [0,0,d],
       [0,0,0]].
```

For `d!=0`, the eigenvalue is `0` with a Jordan block; for `d=0` the matrix is diagonal. The audit records both.

In the full system, `D!=0` and the acoustic polynomial has a `lambda=0` root. Unless `D` annihilates the acoustic null vector or a constraint removes the spin mode, the zero-speed sector is not diagonalizable. Therefore strong hyperbolicity is **not established**.

## 5. Negative controls

* A shear source in the covariance equation gives `C_x!=0`; the Schur complement becomes `B-lambda*A+D*C_x/lambda`, which changes the roots.
* A nonzero background polarization gives a velocity-gradient term in `B`, changing the acoustic polynomial.
* A spin time-derivative coupling `C_t!=0` invalidates the block factorization.

## 6. Results

| Statement | Result |
|---|---|
| Nonzero acoustic roots unchanged by covariance modes | CONFIRMED WITH QUALIFICATIONS |
| Covariance modes contribute zero-speed factors | CONFIRMED |
| All eigenvalues real | CONDITIONAL (acoustic block can fail in the bounce region) |
| Eigenvectors complete | NOT ESTABLISHED |
| Strong hyperbolicity | NOT ESTABLISHED |
| Full well-posedness | NOT ESTABLISHED |

## 7. Interpretation

The factorization result of Phase 11 is correct for the nonzero acoustic determinant, but it does not prove strong hyperbolicity. The zero-speed Jordan block is a separate and previously overlooked issue. It matters for initial-value well-posedness even though it does not change `c_s^2`.
