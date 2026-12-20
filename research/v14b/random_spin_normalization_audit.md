# Random-spin normalization audit

## Definitions

```text
S_ab = -S_ba
S_ab*u^b = 0
s^2 = (1/2)*S_ab*S^ab
s^2 = (hbar*c*n_f)^2/8
q = kappa*s^2/4
rho_eff = rho-q
p_eff = p-q
```

## Origin of each ingredient

| Ingredient | Classification | Origin |
|---|---|---|
| `s^2=(1/2)S_ab S^ab` | definition | project convention; BHL Eq. (22) uses the same scalar form |
| `s^2=(hbar*c*n_f)^2/8` | statistical assumption | Popławski random-spin average (arXiv:1410.3881v2 Eq. (8)); not derived from spherical symmetry |
| `q=kappa*s^2/4` | algebraic torsion-elimination coefficient | Cartan equation in the selected convention |
| isotropic `<S_ab S_cd>` tensor | statistical assumption | Phase 7; not a consequence of the action alone |
| `rho_eff=rho-q`, `p_eff=p-q` | conditional effective source | averaged Weyssenhoff reduction |
| `D_u q+2*Theta*q=0` | conditional transport identity | follows from spin transport plus `q proportional to n_f^2` |

## BHL coefficient discrepancy

BHL write

```text
rho_s = rho-kappa*S^2
p_s   = p-κ*S^2.
```

The project writes `rho-q`, `p-q` with `q=κ s^2/4`. If `S^2` were equal to the project’s `s^2`, the coefficients would differ by a factor 4. No proof exists in the inspected material that the spin-density normalizations are equal. The naive identification is rejected.

This is a **normalization reconciliation problem**, not evidence that either source is wrong.

## Questions

1. Does the variational action produce this spin normalization? **UNRESOLVED** for OK/RS; the project’s `(ℏcn)^2/8` is a statistical average.
2. Is the random-spin average additional? **Yes.**
3. Does isotropy follow from the action? **No**; it is imposed as an ensemble assumption.
4. Does the effective density/pressure follow from the averaged tensor? **CONDITIONAL**, given the isotropic second moment and the selected coefficient.
5. Does the scalar spin evolution follow from the full spin equation? **CONDITIONAL**: the ideal density-level transport gives `D_u q+2Θq=0`; the full projected tensor equation is not solved.
6. Can shear or anisotropic covariance change the result? **Yes**, structurally; Phase 12 showed an anisotropic covariance is incompatible with a single FLRW background.
7. Does the stated causal bound survive the unreduced equations? **UNRESOLVED**; it survives the reduced matter block only.

## Gate

**GATE 3: CONDITIONAL.** The project’s normalization is internally consistent with the Popławski random-spin reduction, but it is not shown to follow from the Obukhov–Korotky or Ray–Smalley action.
