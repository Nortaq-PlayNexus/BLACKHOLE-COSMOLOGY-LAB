# Phase 24 report: recovery of the printed Weyssenhoff spin equation

## Decision

**UNRESOLVED.** The exact index structure of the variational spin equation remains ambiguous.

## Primary-source retrieval

Obukhov and Korotky (1987), DOI `10.1088/0264-9381/4/6/021`:

- Publisher PDF endpoint: previously returned an HTML access page.
- APS/other repositories: no full text located.
- The original paper was **not inspected**.

No equation is attributed to it.

## Book page inspection

Source: Ponomarev, Obukhov and Barvinsky (2017), official PDF, SHA-256 `d74dda36198efac3d454aba66e70bce165c60203f59f2970199d2c960ee53677`.

Printed page 60 corresponds to PDF page 71. Both the embedded text layer and a 300 dpi rendered page image were processed:

- `pdftotext` text layer: `u�ij + �ikj k + �kj ik = 0`
- Tesseract OCR of the 300 dpi image: also garbled in the spin-equation indices.

The surviving structure is a transport term plus two antisymmetric `Omega`-contraction terms. The exact index placement (which index is contracted with `Omega`, and whether `Omega` is spatial-only) cannot be established from the available rendering.

## Printed Lagrangian

The book’s Lagrangian includes:

```text
-epsilon(n,s,sigma^ij)
+ (1/2) sigma^ij g_mu_nu b_i^mu u^nu b_j^?
+ lambda_1 u^mu u_? + lambda_2 u^mu partial_mu s
+ lambda_3 u^mu partial_mu X
+ tau^ab(g_mu_nu b_a^mu b_b^nu - eta_ab)
```

The OCR is reliable for the variable list and the constraint structure, but not for every index pair.

## Established identities

```text
S_mu_nu = (1/2) sigma^ij b_i_mu b_j_nu
S^2 = sigma^2/4
Omega_ij = b_i . D_u b_j = -Omega_ji
Omega_0i = -A_i
D_u b_i^mu = Omega_i^j b_j^mu - A_i u^mu
```

Frenkel follows identically from the spatial triad. Antisymmetric `Omega` preserves `sigma^2`.

## Candidate equations

Two index contractions remain consistent with the surviving OCR:

```text
Candidate A: D_u sigma^ij + sigma^ik Omega^j_k + sigma^kj Omega^i_k = 0
Candidate B: D_u sigma^ij + sigma^ik Omega_k^j + Omega^i_k sigma^kj = 0
```

They differ by the placement of `Omega`’s indices. The source image does not resolve this unambiguously. They give different spacetime precession terms after `S_mu_nu=(1/2)sigma^ij b_i_mu b_j_nu`.

## Consequences

- Exact BHL Eq. (29) equivalence: **UNRESOLVED**.
- Difference tensor `Delta_mu_nu`: **not computed**.
- Frenkel preservation within the triad formulation: **CONFIRMED structurally**.
- `S^2=sigma^2/4`: **CONFIRMED**.
- Phase 15 `s=2`: **CONDITIONAL** on the magnitude law.
- Principal-symbol readiness: **NO**.

## Classification

- Established literature: book variational construction; BHL Eq. (29).
- Independently reproduced: `S^2=sigma^2/4`; antisymmetric `Omega` preserves `sigma^2`.
- Unresolved: exact printed spin equation, BHL equivalence, coefficient conversion.

## Stop condition

Further derivation would require selecting an index contraction without source evidence. That is not permitted.
