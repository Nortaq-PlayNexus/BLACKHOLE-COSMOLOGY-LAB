# Transport equation reconciliation

## The two expressions

Project record:

```text
nabla_l(u^l S_mn)
  = 2*u^r*u_[m*nabla_|l|(u^l S_{r|n]}).
```

BHL arXiv:0706.2367v2, Eq. (29):

```text
nabla_lambda(u^lambda S_mu_nu)
  = 2*u^rho*u_[mu*nabla_|lambda|(u^lambda S_{rho|nu]}).
```

## Term-by-term comparison

| Item | Project | BHL Eq. (29) | Result |
|---|---|---|---|
| LHS derivative | `nabla_l` | `nabla_lambda` | same |
| LHS current | `u^l S_mn` | `u^lambda S_mu_nu` | same |
| RHS prefactor | `2` | `2` | same |
| RHS velocity | `u^r` | `u^rho` | same |
| Antisymmetrized free indices | `[m ... n]` | `[mu ... nu]` | same |
| Antisymmetrized derivative index | `|l|` | `|lambda|` | same, excluded from bracket |
| Antisymmetrization weight | implicit `1/2` | implicit `1/2` | same if standard convention |

Expanding the bracket with weight `1/2`:

```text
2*u^rho*u_[mu*X_{rho|nu]}
  = u^rho*(u_mu*X_{rho nu} - u_nu*X_{rho mu}),
X_{rho nu} = nabla_lambda(u^lambda S_rho_nu).
```

The project expression has the same expansion.

## Unresolved points

1. **Derivative convention.** BHL present Eq. (29) in the effective GR description after torsion elimination. Whether `nabla` there is the Levi-Civita derivative or the full Riemann–Cartan derivative is not resolved by the inspected text. The project equation does not state it explicitly either.
2. **Frenkel before or after variation.** BHL state that the Frenkel condition arises from a rigorous action variation in the OK formulation. The project imposes it as a model condition. These may not be the same variational order.
3. **Missing source/torque terms.** Eq. (29) is the ideal Weyssenhoff equation. A nonideal or boundary spin source would modify it.
4. **Normalization.** The equation is structurally independent of the scalar normalization `S^2`, but any conversion to the project’s `s^2` still needs the full source.

## Verdict

**GATE 2: PASS WITH QUALIFICATIONS** for the structural equation: the project’s transport equation matches BHL Eq. (29) term by term under the standard antisymmetrization convention.

It is **not** a proof that the project’s derivative convention, variational order, or normalization are identical. Those remain unresolved.
