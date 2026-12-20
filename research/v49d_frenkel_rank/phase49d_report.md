# Phase 49D report

## Decision: PARTIAL / C

## First differentiated Frenkel: exact rank

Conventions as in Phase 49C. In the local rest frame `u=(1,0,0,0)`, `S_0i=0`, and

```text
u^nu Q_alpha_nu_beta + (nabla_alpha u^nu) S_nu_beta = 0.
```

The first term is `Q_alpha_0_beta`. The second is nonzero only for spatial `nu`, and `S_nu_beta` is nonzero only for spatial `nu,beta`.

- `beta=0`: identically zero, since `S_i0=0` and `Q_alpha_00=0`.
- `beta=j`: for each `alpha=0..3` and `j=1,2,3`,
  ```text
  Q_alpha_0j = -(nabla_alpha u^i) S_ij.
  ```

These are 12 equations for 12 distinct components `Q_alpha_0j`. The constraint matrix is therefore rank **12**. The remaining spatial components `Q_alpha_ij` (alpha=0..3; i<j) number **12**. Total: 24 = 12 fixed + 12 free.

Classification: **A** under the stated definitions.

## Second differentiated Frenkel

Not completed. The full expansion contains `H`, `nabla nabla u`, `nabla u` and `Q`. Its constraint rank and null space are **C**.

## Divergence H contractions

Not extracted or reduced. **C.**

## Classifications

```text
First differentiated Frenkel rank:        A (rank 12)
First remaining component count:          A (12 spatial Q_alpha_ij)
Second differentiated Frenkel rank:       C
Second remaining component count:         C
Local realizability of residual freedom:  C
Exact second-derivative contractions:     C
Dependence on residual freedom:           C
Complete divergence identity:             C
Complete PBO conservation:                C
```

No **D** decision is awarded.

## Files

```text
research/v49d_frenkel_rank/phase49d_report.md
```

## Publication

No commit, push, Zenodo upload or publication was performed.
