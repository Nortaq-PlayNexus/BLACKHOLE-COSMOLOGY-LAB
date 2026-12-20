# Spin notation and normalization

| Quantity | Definition | Type | Source | Status |
|---|---|---|---|---|
| spin tensor | `S_ab=-S_ba`, `S_ab u^b=0` | density-level bivector | project; BHL | CONDITIONAL |
| project invariant | `s^2=(1/2)S_ab S^ab` | quadratic scalar | Phase 7 | DEFINITION |
| BHL invariant | `S^2=(1/2)S_mn S^mn>=0` | quadratic scalar | BHL Eq. (22) | DEFINITION |
| ensemble covariance | `C_abcd=<S_ab S_cd>` | ensemble average | Phase 12 | CONDITIONAL |
| rest-frame covariance | `C_ij=(sigma_s^2/3)h_ij+Pi_ij` | 3x3 symmetric | Phase 12 | DEFINITION |
| project spin correction | `q=kappa s^2/4` | effective source | Phase 3/7 | CONDITIONAL |
| BHL spin correction | `kappa S^2` | effective source | BHL Eq. (24), (28) | SOURCE-DISPLAYED |
| project effective source | `rho_eff=rho-q`, `p_eff=p-q` | isotropic fluid | Phase 7 | CONDITIONAL |
| Dirac correction | `q_D=9*kappa*(hbar*c)^2*n^2/16` | separate branch | Poplawski 1111.4595 | SEPARATE |

The two quadratic invariants have the same algebraic definition. That does not prove that BHL's `S_ab` and the project's `S_ab` are the same tensor.

Define `S_ab(BHL)=lambda*S_ab(project)`. Then `S^2(BHL)=lambda^2*s^2(project)` and

```text
spin-correction ratio (BHL/project) = 4*lambda^2.
```

The displayed coefficients agree only if `lambda=1/2`. This is a conversion condition, not an established value.

The project unit is geometrized (`G=c=hbar=1`). The spin invariant has the same dimension as `q` and `rho` only after the `kappa` factor is included.
