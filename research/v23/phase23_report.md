# Phase 23 report: exact spacetime transport and BHL equivalence

## Decision

**UNRESOLVED.**

## Source baseline

- Ponomarev–Obukhov–Barvinsky (2017), Chapter 4.1, pp. 57–61: full PDF inspected.
- BHL arXiv:0706.2367v2 Eq. (29): full text inspected.
- Obukhov–Korotky (1987): primary full text still unavailable.

## Established identities

```text
S_mu_nu = (1/2) sigma^ij b_i_mu b_j_nu
S^2     = (1/2) S_mu_nu S^mu_nu = (1/4) sigma^2
sigma^2 = (1/2) sigma^ij sigma_ij
Omega_ij = b_i . D_u b_j = -Omega_ji
Omega_0i = -A_i
D_u b_i^mu = Omega_i^j b_j^mu - A_i u^mu
```

Frenkel `S_mu_nu u^nu=0` follows identically from the spatial triad.

## What could not be completed

The exact spacetime form of

```text
D_u S_mu_nu
```

depends on the precise `Omega` contraction in the material-frame spin equation. The PDF transcription is OCR-ambiguous at that equation, and the original OK paper is unavailable. Different plausible index contractions give different precession terms. No unique equation was selected.

Consequently the difference tensor

```text
Delta_mu_nu = variational transport - BHL Eq. (29)
```

cannot be computed unambiguously. It is not proven to vanish, and it is not proven to be nonzero.

## Normalisation

The factor

```text
S^2 = sigma^2/4
```

is independently verified. It is a specific-spin versus spacetime-density conversion. Whether the project's `s^2` is `sigma^2` or `S^2` is still not proven.

The effective relations `epsilon_eff=epsilon-c^2 S^2`, `p_eff=p-c^2 S^2` were recorded, but the conversion of `c^2` to the project's `kappa` is unresolved.

## Phase 15

The magnitude identity `D_u S^2+2 Theta S^2=0` is supported by the antisymmetric-`Omega` contraction. The `s=2` reduced theorem remains mathematically valid. Its full derivation from the variational theory is conditional.

## Principal-symbol readiness

Not ready. The exact spin equation and its coefficient conversion are unresolved.

## Answers

1. **Exact variational spacetime transport equation?** Not uniquely derived; index contraction unresolved.
2. **Equivalent to BHL Eq. (29)?** Unresolved.
3. **Frenkel preservation resolved variationally?** Yes, structurally, because the spin tensor is built from the spatial triad.
4. **Phase 15 `s=2` derived?** Supported conditionally by the magnitude law; not fully derived.
5. **Reproduces `q=kappa*s^2/4`?** Not yet; coefficient conversion unresolved.
6. **Closed enough for strong hyperbolicity?** No.

## Classification

- Established literature: book variational construction; BHL Eq. (29).
- Independently reproduced: `S^2=sigma^2/4`; antisymmetric `Omega` preserves `sigma^2`.
- Conditional: magnitude closure and Phase 15 applicability.
- Unresolved: exact transport, BHL equivalence, `c^2` to `kappa` conversion, constrained principal symbol.
