# Source verification register — U-05a Holst torsion elimination

Accessed 2026-12-25. PDFs were downloaded directly from arXiv to a temporary directory for hash verification and were not committed to this repository. Hashes are SHA-256 of the downloaded files.

| ID | Citation | URL | Bytes | SHA-256 | Used for |
| --- | --- | --- | ---: | --- | --- |
| S1 | G. de Berredo-Peixoto and C. A. de Souza, "On the action for Weyssenhoff spin fluid and the Barbero–Immirzi parameter", arXiv:1506.09071v1 [gr-qc] (2015) | https://arxiv.org/abs/1506.09071 | 118,250 | `afd912978898424ec52cb6866c378eef1528639103a4d0bbe3fa3bf0f4feb4a0` | Holst action with Weyssenhoff fluid and Dirac field; Eqs. (1)–(19), especially torsion equation (11), irreducible decomposition (6),(16),(17), and effective action (18) with `theta = beta^2/(beta^2+1)` |
| S2 | M. Kaźmierczak, "Einstein–Cartan gravity with Holst term and fermions", arXiv:0812.1298v4 (2008; v4 2009) | https://arxiv.org/abs/0812.1298v4 | 224,278 | `9f379abd7d7d5bd6ca735f914239f7bd9bc63676c56e8dfa2cf1c17337dcc8be` | Independent Holst–EC fermion action equations (IV.24)–(IV.37); check of `3k beta^2/[16(1+beta^2)]` and beta -> infinity limit |
| S3 | K. Banerjee, "Some Aspects of Holst and Nieh-Yan Terms in General Relativity with Torsion", arXiv:1002.0669v2 (2010) | https://arxiv.org/abs/1002.0669v2 | 274,348 | `7824832cde096ff24e159a6330cfd48be24e3db3d3ee2be2312abba99fe3924a` | Holst term decomposition into total derivative plus quadratic torsion; torsion field equation / effective stress checks |
| S4 | G. de Berredo-Peixoto, L. Freidel, I. L. Shapiro and C. A. de Souza, "Dirac fields, torsion and Barbero-Immirzi parameter in Cosmology", arXiv:1201.5423v2 (2012) | https://arxiv.org/abs/1201.5423 | 193,284 | `5535121fb7fddaec68354bf4d17017b0bcf47498b43161a04683b362b22a5cb3` | Cosmological Dirac Holst factor `beta^2/(beta^2+1)` context check |

## Source-to-result correspondence

- **S1 Eq. (2):** gravitational action `-R + (1/(2*beta)) epsilon R`.
- **S1 Eq. (3):** `alpha * Sigma^{mu nu} U^lambda K_{mu nu lambda}` Weyssenhoff spin–contortion coupling; in our index convention the non-null channel is `Sigma^{ij} U^0 K_{i0j}` (see `REPORT.md` §2).
- **S1 Eq. (5):** Dirac torsion coupling `(1/8) S_mu J^mu`.
- **S1 Eq. (18):** effective action `kappa theta { alpha^2/4 Sigma^2 + alpha eta epsilon J Sigma U + 6 eta^2 J^2 }`, which the independent component script reproduces with all three terms sharing `theta`.
- **S1 Eq. (19):** random-spin fluid average `2 sigma^2 = <Sigma_{mu nu} Sigma^{mu nu}>`; no new micro-average derivation is claimed here.
- **S2 Eq. (IV.36):** independent fermionic effective term `3k beta^2/[16(1+beta^2)] (J_A^2 - 4V^2 + (4/beta) J_A V)`; for purely axial current the coefficient is `3k theta/16`, matching our Dirac coefficient in project normalization.
- **S3 Eqs. (16)–(18),(26)–(30):** Holst/Nieh–Yan torsion quadratic structure, used only as a cross-check of the gravitational quadratic form.
- **S4 Eq. (2.2):** cosmological Dirac `beta^2/(beta^2+1)` factor context; not used for the Weyssenhoff derivation.

## Verification notes

- The independent script does not import or execute any source PDF, and no source equation is accepted without the direct 24-component calculation.
- Source author lists, titles, identifiers, URLs, byte counts and SHA-256 hashes above were checked against the arXiv API metadata and direct PDF retrieval on 2026-12-25.
- No source PDF is redistributed in this workspace.
