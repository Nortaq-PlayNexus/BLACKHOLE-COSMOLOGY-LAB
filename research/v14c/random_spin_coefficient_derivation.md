# Random-spin coefficient derivation

## Chain

```text
s^2 = (1/2)S_ab S^ab
<S_ab> = 0
<S_ab S_cd> = (s^2/3)(h_ac h_bd-h_ad h_bc)
s^2 = (hbar*c*n_f)^2/8
q = kappa*s^2/4
  = kappa*(hbar*c)^2*n_f^2/32.
```

## Origin of each factor

| Factor | Origin | Status |
|---|---|---|
| `1/2` in `s^2` | antisymmetric bivector contraction | DEFINITION |
| isotropic `1/3` | random orientation in three spatial directions | STATISTICAL ASSUMPTION |
| `s^2=sigma_s^2` | trace of `C_ij` | ALGEBRA |
| `(hbar*c*n_f)^2/8` | Poplawski random-spin average | CONDITIONAL |
| `1/4` in `q=kappa s^2/4` | Cartan torsion elimination in the selected convention | CONDITIONAL |

The microscopic spin magnitude, the macroscopic spin density and the ensemble variance are not interchangeable. In the project, `S_ab` is a density-level bivector and `s^2` is its ensemble second moment.

A factor of two can enter through the `1/2` contraction or through the antisymmetrization weight; both are already explicit. The remaining uncertainty is the normalization of `S_ab` and the fermion number-density convention, not an arithmetic slip in the displayed chain.

## Classification

The coefficient is **CONDITIONAL**. It is internally consistent with the Poplawski random-spin reduction. It is not independently derived from the OK or Ray-Smalley action in the available material.
