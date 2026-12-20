# Phase 28 report

## Decision: VISUAL TRANSCRIPTION CONFIRMED

Eq. (3.31) on printed page 1640 (physical PDF page 9) was rendered at 600 dpi and visually inspected. The printed equation is

```text
u^alpha partial_alpha mu^{ij}
  + mu^{ik} omega^j_{.k}
  + mu^{kj} omega^i_{.k} = 0.
```

Normalized with `sigma^{ij}=mu^{ij}`, `Omega_{ij}=omega_{ij}` and `D_u=u^alpha partial_alpha`:

```text
D_u sigma^{ij}
  + sigma^{ik} Omega^j{}_k
  + sigma^{kj} Omega^i{}_k = 0.
```

This is Candidate A. It is now a source transcription, not an OCR guess.

## Matrix-symmetry correction

For antisymmetric `sigma` and `Omega`:

```text
[Omega, sigma] is antisymmetric
{Omega, sigma} is symmetric
```

The earlier Phase 26 statement was reversed. Phase 27 corrected it. The visually confirmed equation uses the commutator structure.

## What is not yet done

- Exact spacetime transport equation.
- Difference tensor against BHL Eq. (29).
- Coefficient conversion.
- Constrained principal symbol.

## Images

```text
research/v28/equation_331_full_page.png
research/v28/equation_331_crop.png
research/v28/equation_331_context_crop.png
```

## Source

```text
file: C:/Users/PlayNexus/Desktop/bh-lab/Obukhov_Korotky_1987_CQG_4_1633.pdf
sha256: f3b41b5cea093e1d318d56afe288acc110ada1ebda57daff5565d81fed2c840d
```
