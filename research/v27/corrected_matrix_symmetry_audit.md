# Corrected matrix-symmetry audit

## Correction to Phase 26

For antisymmetric spatial spin density and angular velocity:

```text
sigma^T = -sigma
Omega^T = -Omega
```

Then

```text
[Omega, sigma] = Omega*sigma - sigma*Omega
([Omega, sigma])^T = -[Omega, sigma]       (antisymmetric)

{Omega, sigma} = Omega*sigma + sigma*Omega
({Omega, sigma})^T = +{Omega, sigma}       (symmetric)
```

Phase 26 stated these two properties in reverse. The correction is recorded here; the historical report is preserved.

## Consequence

Since `D_u sigma` has the same symmetry as `sigma`, it is antisymmetric. The admissible evolution term must therefore be antisymmetric. The commutator Candidate A is admissible; the anticommutator Candidate B is not, unless it vanishes identically.

The conclusion that Candidate A is the admissible structure is unchanged, but the reason is corrected. Candidate A is still not proven to be the exact printed equation until the page image is visually confirmed.

## Magnitude

For antisymmetric `sigma` and `Omega`, contraction of `sigma` with the commutator vanishes, so `D_u sigma^2=0` under the commutator form. This is a conditional algebraic result.

## Classification

- **Disproven under stated assumptions:** the Phase 26 symmetry labels.
- **Conditional:** Candidate A as the admissible transport structure.
- **Unresolved:** exact printed equation and BHL equivalence.
