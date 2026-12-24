# Corrections and recalculation register - 2026-12-25 addendum

This addendum does not replace the 2026-12-21 registers (`C-001`..`C-018`,
`FIX-001`..`FIX-008`, `U-001`..`U-016`). It records what the 2026-12-25
independent remediation confirmed and the new/derived results. Historical
reports and defective files remain byte-identical; corrections are additive.

| ID | Target | Previous state | 2026-12-25 finding | Evidence |
| --- | --- | --- | --- | --- |
| C-019 | Phase 52 (3H) | `dot S_ij + 3H S_ij = 0`, `S_ij ~ a^-3` | Confirmed wrong. Correct: `dot S_ij + H S_ij = 0`, `S_ij ~ a^-1`, `S^ij ~ a^-5`, `S^2 ~ a^-6`, material `sigma_ij ~ a^-3`. Error mechanism identified: keeping only the volume connection `Gamma^lambda_{lambda 0}=3H` and dropping the two spin-index connections `-2H S_ij`; upper-index components pick up `+2H` giving `+5H`. | `validation/independent_target_checks.json` T-52 |
| C-020 | Phase 49S placement | Curvature source `b_curv = -(1/2) R^tau_{nu mu alpha} u^nu S_{tau beta}` placed in symmetric H-sector | Confirmed: `R^tau_{nu mu alpha}` is antisymmetric in `(mu,alpha)` for **any** connection, torsion included; symmetric projection is identically zero. Torsion/sign/symmetrization cannot rescue this placement. Alternate index pairing `R^tau_{nu mu beta} u^nu S_{tau alpha}` has nonzero symmetric projection but is a different ansatz requiring its own derivation. | T-49S; generic connection check |
| C-021 | Phase 29 / spin transport | Msg 1389: rotation and acceleration terms cancel, `D_u S=0` for all flows; FLRW scaling used separately | Confirmed false for unprojected local derivative; acceleration gives the Frenkel-preserving `u^mu S^{nu rho}a_rho - u^nu S^{mu rho}a_rho` (25 randomized numeric trials, max residual < 1e-10). Full transport in an expanding frame: `D_u S^{mu nu} = 2 u^{[mu} S^{nu]rho} a_rho - theta S^{mu nu}`, `nabla_lambda(u^lambda S^{mu nu}) = 2 u^{[mu} S^{nu]rho} a_rho`. FLRW scaling (`a=0`, `theta=3H`) follows from the `-theta S` volume term. Historical Phase 29 remains `UNRESOLVED`; `research/v29` not created. | T-SPIN; Gap 8; reassessment |
| C-022 | Conservation/Noether/Belinfante | Listed C: full Noether identity, canonical-to-metric bridge, Belinfante-Rosenfeld reconstruction, conservation correspondence | Flat-space structural identity verified symbolically: `T_B^{mu nu} = T_can^{mu nu} + (1/2) partial_lambda S^{lambda mu nu}` is symmetric under the local Lorentz identity and has the same divergence because `partial_mu partial_lambda S^{lambda mu nu}=0`. Conservation obstruction made exact: `nabla_lambda(u^lambda S^{mu nu}) = 2u^{[mu}S^{nu]rho}a_rho` (vanishes in FLRW, fails for accelerated flow). Curved torsionful/project-action versions remain C. | Gap 4-6, Gap 8 |
| C-023 | Homogeneous EC bounce | No explicit bounce condition; known reference values `a_b=0.2`, `t_b=0.1850973096640289`, `a_ddot=1047.197551173408` | Derived exact condition at a turning point (`H=0`, `Lambda=0`): `4q > rho_tot + 3p_tot`; small-`a` `H^2 -> -infinity` for positive spin (`lim a^6 H^2 = -alpha kappa n0^2/3 < 0`). Reproduced the reference bounce: `a_b=0.1999999999999667`, `t_b=0.1850973096622456` (quadrature) / `0.1850973096622496` (ODE), `a_ddot=1047.197551197818`. 19/19 random admissible turning points satisfy bounce acceleration. Homogeneous ODE constraint exactly preserved. B-scope (homogeneous effective model), not full inhomogeneous EC bounce. | Gap 3, Gap 11-12; T-52 |
| C-024 | Spin normalization / constitutive closure | Open: closure of spin 4-vector, `S^2` vs `s^2`, source convention | Under `S^{mu nu}=eps^{mu nu rho sigma}u_rho s_sigma`, `S^2 = (1/2)S_{mu nu}S^{mu nu}=s.s`, and Def A `S^2=sigma^2/8`: `sigma^2=(hbar c n_f)^2`, `s^2=S^2=(hbar c n_f)^2/8`, `q=kappa s^2/4=kappa(hbar c)^2 n_f^2/32=alpha n_f^2`. Flagged convention issue: `(hbar c n_f)^2/8` is half the naive isotropic spin-1/2 value `(hbar c n_f)^2/4`; the 1/8 convention is inherited, not derived. Source-variable equivalence (OK/PBO/BHL, dotted index) remains C. | Gap 1, Gap 7 |

## Confirmed unchanged (already-corrected items from 2026-12-21)

- C-007 (49S -> 49T projection mismatch): confirmed and strengthened (C-020).
- C-008 (49N enumeration scope): confirmed; 49N rank 30/nullity 30 independently reproduced (SymPy, 3 mod primes, float SVD, transpose invariant).
- C-009 (49X Hessian): confirmed; 49X/49Y status FAIL/PASS as per audit.
- C-010 (54 a^4 invariant): confirmed; `S^2 = sigma^2/8` (Def A) / `tilde_sigma^2/4` (Def B) both signatures, `a^4` cancels; old formula is `4*a^4` times the correct one. Phase 54 FAIL (superseded).
- C-011/C-012 (56/57 superseded premises): confirmed; 56 and 57 marked FAIL (premise/claim superseded), 58/59 PASS.
- C-014 (torsion commutator term): confirmed.
- C-016/C-017 (Phase 29 normalization/acceleration): confirmed and extended (C-021).
- C-018 (Phase 62 original corruption/hard-code): confirmed; originals unchanged (`1386bff1...` 301-NUL JSON; `2cceebe8...` hard-coded script). Successor re-executed and matches archived JSON; exponents `-1,-5,-6,-3` independent of signature.

## Newly recorded unresolved flag

- `s^2=(hbar c n_f)^2/8` vs `(hbar c n_f)^2/4` (factor 2) - convention inherited from sources; requires source-level derivation or explicit convention statement (C).
