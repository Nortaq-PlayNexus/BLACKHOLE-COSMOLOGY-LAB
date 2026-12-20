# Phase 13 — Jordan-chain analysis

## 1. Unconstrained zero-speed matrix

For

```text
M_t = I
M_x = [[0,0,0],
       [0,0,1],
       [0,0,0]]
```

the eigenvalue is `0` with:

```text
algebraic multiplicity: 3
geometric multiplicity: 2
null space: span{(1,0,0),(0,1,0)}
Jordan blocks: one 2x2 block and one 1x1 block
diagonalizable: no
```

The defect is real: the eigenbasis is incomplete.

## 2. Effect of constraints and gauge

The controlled reductions in the audit give:

| Reduction | Spectrum or Jordan form |
|---|---|
| Remove spin mode | zero matrix, diagonalizable |
| Remove coupled acoustic mode | zero matrix, diagonalizable |
| Gauge quotient by the chain subspace | diagonalizable in the example |
| Naive `y3=y2` substitution | eigenvalue `1` (incorrect) |
| Propagated `y3=y2` constraint | `z=0`, zero matrix |
| Projection `P=diag(1,0,0)` | diagonalizable |

The chain can therefore be removed by a constraint or a gauge quotient, but only if that reduction is mathematically legitimate. The naive example shows that an illegitimate reduction can also remove it while changing the physics.

## 3. Physical versus gauge character

Matrix data alone cannot distinguish:

* a physical Jordan chain;
* a gauge artifact;
* a constraint artifact;
* an incomplete variable choice.

A constraint algebra, conserved charges, or a well-defined quotient is required.

For the full Einstein–Cartan–Weyssenhoff system, that algebra is not available. The physical character is therefore **undecided**.

## 4. Anisotropic covariance

For a traceless covariance `Pi`, the scalar

```text
n^T Pi n
```

depends on the propagation direction `n` when `Pi!=0`. The audit records a witness where two directions differ. This is a genuine background anisotropy: it is not compatible with a single FLRW scale factor. Direction-dependent characteristic speeds would require solving the anisotropic background and its full principal symbol; that is not done.

## 5. Seeded covariance sweep

A seeded sweep of 100 random symmetric covariances was made positive-semidefinite by choosing `sigma_s^2/3 >= -min(eigenvalue(Pi)) + epsilon`. All 100 passed the PSD check. This tests the positivity condition, not hyperbolicity.

Seed: `0`. The sweep is deterministic.

## 6. Frenkel reduction

The Frenkel condition `S_ab u^b=0` sets `S_0i=0` in the rest frame, leaving three independent spatial spin components. The audit verifies this count. The spin covariance is a symmetric 3x3 matrix (six components), decomposed into one variance and five trace-free anisotropy components.

## 7. Result

**INCONCLUSIVE for the physical system; CONDITIONAL for the controlled class.**

The zero-speed Jordan block is not intrinsic from matrix data alone. It can be removed by a valid constraint or gauge quotient, or retained on a physical quotient. No full constraint algebra exists to decide which happens in the Einstein–Cartan–Weyssenhoff system.
