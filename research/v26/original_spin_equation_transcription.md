# Original spin equation transcription

Source: Obukhov and Korotky (1987), CQG 4, 1633-1657, Section 3.

The extracted text around Eq. (3.17) and Eq. (3.31) reads (OCR):

```text
u^a nabla_a p^ij = 2 p^k[i b^j]_l u^a nabla_a b^k?     (3.17)

u^a nabla_a p^ij + p^ik Omega^j_k + p^k? Omega^i_k = 0   (3.31)
```

The indices are OCR-uncertain at the glyph level, but the equation has the structure of Candidate A:

```text
D_u sigma^ij + sigma^ik Omega^j_k + sigma^kj Omega^i_k = 0.
```

Definitions from the paper:

```text
S_ab = u_? S_?_?                   (3.25)
P_m = E u_m - 2 u^a S_am          (3.27)
E = T_ab u^a u^b = u^a P_a      (3.28)
omega_ij = b_i^mu b_j^nu omega_mu_nu   (3.30)
```

Eq. (3.23) defines the spin density and Eq. (3.24) states the Frenkel condition, which the paper says follows automatically from the material-tetrad orthonormality.

## Index-symmetry cross-check

For symmetric `sigma` and antisymmetric `Omega`:

```text
Omega*sigma - sigma*Omega  is symmetric
Omega*sigma + sigma*Omega  is antisymmetric
```

Since `D_u sigma` is symmetric, the commutator form (Candidate A) is the admissible evolution equation. This agrees with the OCR structure of Eq. (3.31). The antisymmetric candidate would be an algebraic constraint, not a transport equation.

## Conservation proposition

The paper's proposition in Section 4 states that the spin is conserved in the sense of its Eq. (4.1) iff the fluid elements have zero acceleration, for Weyssenhoff matter with the Frenkel condition. This concerns the covariant constancy of the spin density tensor along the worldline, not the separate magnitude scaling `D_u S^2+2 Theta S^2=0`. The paper itself notes that the spin density tensor is in general non-conserved while a spin scalar can behave differently.

## Classification

- **PRIMARY SOURCE RECOVERED AND INSPECTED.**
- Candidate A is supported by the original equation structure and by index symmetry.
- Exact glyph-level transcription remains OCR-limited; a page-image check is still desirable.
