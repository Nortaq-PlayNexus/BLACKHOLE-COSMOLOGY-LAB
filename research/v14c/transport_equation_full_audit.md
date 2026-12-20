# Transport equation full audit

## Expressions

Project:

```text
nabla_l(u^l S_mn) = 2 u^r u_[m nabla_|l|(u^l S_{r|n])]
```

BHL Eq. (29):

```text
nabla_lambda(u^lambda S_mu nu) = 2 u^rho u_[mu nabla_|lambda|(u^lambda S_rho|nu])]
```

## Findings

| Question | Finding | Status |
|---|---|---|
| Antisymmetrization weight | Standard `1/2`; the factor 2 cancels it | STRUCTURAL MATCH |
| Index placement | Same | STRUCTURAL MATCH |
| Connection | BHL present it after torsion elimination; project does not specify | UNRESOLVED |
| Frenkel before or after variation | BHL say OK derives it; project imposes it | UNRESOLVED |
| Acceleration/shear/vorticity terms | Hidden in `nabla(uS)`; vanish at zero background spin but not for polarized background | CONDITIONAL |
| Boundary spin flux | Not included | UNRESOLVED |
| Complete for general polarized background | Not established | UNRESOLVED |

Expanding the antisymmetrized RHS with `X_rho nu=nabla_lambda(u^lambda S_rho nu)`:

```text
2 u^rho u_[mu X_rho|nu] = u^rho(u_mu X_rho nu-u_nu X_rho mu).
```

This identity is checked by the Phase 14C symbolic verification.

## Gate D

**CONDITIONAL.** The structural equation matches BHL Eq. (29). The derivative convention, variational order and boundary completeness are not established.
