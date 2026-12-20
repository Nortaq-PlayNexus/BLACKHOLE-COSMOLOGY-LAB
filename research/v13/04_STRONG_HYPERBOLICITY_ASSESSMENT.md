# Phase 13 — strong-hyperbolicity assessment

## 1. Criteria

For a first-order system

```text
M_t partial_t u + M_x partial_x u = 0
```

with `M_t` invertible, strong hyperbolicity requires:

1. every eigenvalue of `M_t^{-1}M_x` is real;
2. the eigenvectors span the full space;
3. the eigenvector matrix is uniformly bounded over propagation directions;
4. equivalently, there is a positive-definite symmetrizer giving an energy estimate;
5. constraints propagate and are preserved.

Real eigenvalues alone are not sufficient.

## 2. Known controls

### Wave control

For variables `(u,v,q)` with

```text
M_t = I
M_x = [[0,0,0],
       [0,0,1],
       [0,1,0]]
```

the eigenvalues are `0,+1,-1`, the eigenvectors are complete, and `S=I` is a positive symmetrizer. The audit verifies this. This is a strongly hyperbolic control.

### Defective control

For

```text
M_t = I
M_x = [[0,1],[0,0]]
```

the only eigenvalue is `0`, with a 2x2 Jordan block. The audit solves the symmetrizer equations and finds that every candidate has `s11=0`, so no positive-definite symmetrizer exists. This is a weakly hyperbolic but not strongly hyperbolic control.

## 3. Reduced EC–Weyssenhoff system

The reduced acoustic block has

```text
c_s^2 = [w*(1+w)rho-2*q]/W.
```

It is hyperbolic only where `W>0` and `c_s^2>0`. In the bounce region `c_s^2<0`, so even weak hyperbolicity fails there.

The covariance and spin modes are zero-speed. Their coupling to the acoustic zero mode can produce Jordan blocks. The audit shows that constraints or gauge quotients can remove the block in controlled examples, but no full constraint algebra establishes that they do so physically.

The independent audit's result is:

```text
wave control strongly hyperbolic:        yes
defective control strongly hyperbolic:    no
full EC-Weyssenhoff strongly hyperbolic:  not established
```

## 4. Uniform bounds over directions

For the reduced FLRW block the acoustic symbol is isotropic. For anisotropic covariance, the background scalar `n^T Pi n` is direction-dependent, and a full anisotropic symbol would be needed to test uniform bounds. It is not available. No claim of uniform boundedness is made.

## 5. Constraint propagation

The gravitational constraints of Phase 5 exist, but a constraint-preserving evolution and the spin-current constraint algebra are not established. Without them, a hyperbolicity proof would be incomplete even if the principal matrix were diagonalizable.

## 6. Parameter regions

| Region | Status |
|---|---|
| `0<=w<1`, `x` below causal bound | reduced acoustic block hyperbolic |
| bounce region `x>(1+3w)/4` | acoustic block elliptic (`c_s^2<0`) |
| `W=0` | degenerate |
| `W<0` | wrong-sign/ghost-like acoustic branch |
| anisotropic covariance | background anisotropic; full symbol not built |
| nonzero polarization | factorization fails |
| non-ideal transport | not closed |

## 7. Result

**NOT ESTABLISHED.** There is no proof of strong hyperbolicity for the fully constrained Einstein–Cartan–Weyssenhoff system. The controlled examples show that the zero-speed defect can be removed by valid reductions or can persist, and the reduced acoustic block already fails in the bounce region. The physical conclusion is formulation-dependent.
