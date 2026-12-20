# Normalized transcription

## Definitions

```text
sigma^{ij} := mu^{ij}        specific spin density, antisymmetric
Omega_{ij} := omega_{ij}     material angular velocity, antisymmetric
D_u        := u^alpha partial_alpha   along fluid flow (scalar components)
```

## Literal equation

```text
u^alpha partial_alpha mu^{ij}
  + mu^{ik} omega^j_{.k}
  + mu^{kj} omega^i_{.k} = 0.
```

## Normalized equation

```text
D_u sigma^{ij}
  + sigma^{ik} Omega^j{}_k
  + sigma^{kj} Omega^i{}_k = 0.
```

This is Candidate A. It was confirmed by direct visual inspection, not selected from OCR.

## Symmetry

For antisymmetric `sigma` and `Omega`:

```text
[Omega, sigma]^T = -[Omega, sigma]     (antisymmetric)
{Omega, sigma}^T = +{Omega, sigma}     (symmetric)
```

The terms in Eq. (3.31) are the commutator `[Omega, sigma]` up to sign, hence antisymmetric, matching the antisymmetry of `D_u sigma`.

## Open step

The spacetime transport equation and its comparison with BHL Eq. (29) remain to be derived from this visually confirmed equation.
