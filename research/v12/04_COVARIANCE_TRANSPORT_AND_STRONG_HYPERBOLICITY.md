# Phase 12 — covariance transport, averaging and counterexamples

## 1. Ideal covariance transport

Under the Phase 7 projected transport assumptions,

```text
D_u C_abcd + 2*Theta*C_abcd = 0.
```

Since `D_u n = -Theta*n`, the solution scales as

```text
C_abcd proportional to n^2.
```

A perturbation of the covariance is therefore advective at leading order: it has no spatial derivative in its own principal equation when the background is homogeneous. This is why the covariance modes factorize as zero-speed modes.

## 2. Averaging and correlations

The first moment and second moment are different objects:

```text
<S_ab> = 0
<S_ab S_cd> = Sigma_abcd != 0.
```

Zero mean does not imply zero variance. The variance is the source of `q` and `Pi`.

Correlation terms such as

```text
<S_ab nabla_mu S_cd>
```

survive only if the average does not commute with the derivative, or if there is a nonideal source. Under

```text
<nabla S> = nabla<S> = 0
```

the linear derivative stress has zero mean. A nonzero `<S nabla S>` would require a different observable (for example a spin-gradient stress) or a boundary term; it is not the linear stress audited in Phase 11.

## 3. Counterexample inventory

| Counterexample | Mathematical effect | Physically admissible? |
|---|---|---|
| Isotropic finite variance | Renormalizes `q`; no new nonzero acoustic speed | Conditional on the spin-fluid reduction |
| Traceless anisotropic covariance | Generates anisotropic stress; incompatible with single FLRW | Needs anisotropic background; not constructed |
| Nonzero background polarization | Adds velocity-gradient terms; changes determinant | Depends on a polarized solution; not derived |
| Shear source in covariance equation | `C_x!=0`; changes Schur complement | Requires a constitutive model |
| Noncommuting average | Nonzero averaged spin-gradient source | Requires a microphysical model |
| Boundary spin | Surface source/jump | Junction unresolved |
| Zero-speed Jordan coupling | Defeats strong hyperbolicity | Structural; physical realization not established |

A mathematically valid counterexample is not automatically a physically admissible model. The table keeps the two judgments separate.

## 4. Isotropic variance

Isotropic variance changes the background `q` and hence `rho_eff`, `p_eff` and `W`. It does not create a new derivative mode. It can change the background acceleration and the value of `c_s^2` at a given `rho`, but the principal polynomial has the same form.

## 5. Anisotropic covariance

Anisotropic covariance is trace-free. It can generate a traceless stress and therefore directional pressure differences. A single FLRW scale factor cannot accommodate that stress. Direction-dependent characteristic speeds would require solving the anisotropic background and its full principal symbol; that is not done.

## 6. Non-ideal transport

Relaxation, diffusion, spin-fluid coupling and time-derivative terms can change the principal structure. No constitutive model with justified coefficients is selected. Structural counterexamples show the risk; physical predictions are blocked.

## 7. Boundary spin

A finite material surface can carry spin and torsion jumps. The interior principal symbol does not determine the boundary conditions. The junction problem remains unresolved.

## 8. Classification

```text
isotropic variance:        no new nonzero acoustic speed (conditional)
anisotropic covariance:    algebraic stress; directional analysis blocked
polarization:              can couple; physical model not derived
shear source:              can change principal structure; model not selected
noncommuting average:      can leave a source; microphysics missing
boundary spin:             unresolved
strong hyperbolicity:      not established
```
