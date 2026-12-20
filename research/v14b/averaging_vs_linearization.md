# Averaging versus linearization

## Definitions

```text
C_abcd = <S_ab S_cd>
<S_ab> = 0
```

The effective quadratic source depends on `C`, not on `<S>`.

## 1. Does isotropic averaging commute with linearization?

For linear terms:

```text
<delta S> = delta<S> = 0
<nabla S> = nabla<S> = 0
```

under a commuting average. So the linear derivative stress has zero mean.

For quadratic terms:

```text
<(S+delta S)^2> = <S^2> + 2<S delta S> + <delta S^2>.
```

The first term is the background `q`. The second is zero if `<delta S>=0`. The third is second order in the perturbation and does not enter the linearized principal symbol. Thus, in the mean-field equations, averaging and linearization commute through first order.

This is a conditional algebraic statement. It does not prove that the ensemble remains isotropic or that `<delta S>=0` under evolution.

## 2. Does averaging before constructing the principal symbol remove modes?

Yes, structurally. The unaveraged spin tensor has orientation modes. In the zero-mean isotropic average, the mean stress contains only `q(n_f)`. The orientation modes are absent from the mean equations unless the average fails or a background polarization exists.

This is a genuine reduction, not an error, provided the ensemble assumptions are the intended physical model.

## 3. Zero-background versus polarized eigenstructure

They differ. Phase 11’s negative controls show that nonzero background spin adds velocity-gradient couplings, and Phase 13 shows the resulting Jordan structure can change. The unpolarized spectrum is not the polarized spectrum.

## 4. Interchange of vanishing-spin and short-wavelength limits

Not established. The principal symbol is a high-frequency limit, while the spin average is a statistical limit over orientations and correlations. If the spin correlation length competes with the wavelength, the two limits need not commute. This is a testable question for a future kinetic model.

## 5. Anisotropic covariance

Anisotropic covariance is trace-free and can generate anisotropic stress. It is incompatible with a single FLRW background. It can add constraint conditions or change directional propagation in an anisotropic background; that background has not been constructed.

## Classification

| Question | Result |
|---|---|
| Average commutes with linearization through first order | CONDITIONAL RESULT |
| Averaging removes orientation modes from the mean equations | DERIVATION |
| Unpolarized and polarized spectra are identical | REJECTED |
| Vanishing-spin and short-wavelength limits commute | UNRESOLVED |
| Anisotropic covariance can add constraints | HYPOTHESIS, not demonstrated |
