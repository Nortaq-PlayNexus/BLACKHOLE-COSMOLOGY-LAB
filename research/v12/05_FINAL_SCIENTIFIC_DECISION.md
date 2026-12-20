# Phase 12 — final scientific decision

## 1. Decision

### **CONDITIONAL**

Finite isotropic spin variance and trace-free anisotropic covariance do not add a nonzero acoustic speed to the local ideal-transport FLRW block of the selected Weyssenhoff model. The variance renormalizes the existing `q(n_f)` coefficient; the anisotropic part is an algebraic background stress. Strong hyperbolicity is **not established** because the zero-speed spin/acoustic sector can contain a Jordan block.

## 2. Required answers

| # | Question | Answer |
|---|---|---|
| 1 | Does finite isotropic spin variance alter the acoustic principal symbol? | Not beyond the existing `q(n_f)` coefficient in the local block. It changes background coefficients, not the derivative structure. |
| 2 | Does anisotropic covariance introduce directional acoustic effects? | Not established. It produces an algebraic anisotropic stress and is inconsistent with a single FLRW background. A directional analysis needs an anisotropic solution. |
| 3 | Does nonzero polarisation couple the spin and acoustic sectors? | Yes, potentially: it can add velocity-gradient terms and change the determinant. The physical polarised model is not derived. |
| 4 | Does non-ideal transport change the characteristic structure? | Potentially yes: a spin time-derivative coupling or a shear source changes the Schur complement. No justified constitutive model is selected. |
| 5 | Is the resulting system strongly hyperbolic? | Not established. The nonzero acoustic speeds are unchanged, but zero-speed Jordan blocks are possible, and the acoustic block already fails in the bounce region. |
| 6 | What assumptions remain unverified? | Ideal projected transport, commuting average, zero background polarisation, isotropic/PSD covariance, no shear source, no boundary spin, and the FLRW background for the anisotropic case. |
| 7 | Does the Phase 9 reduced bound remain valid? | Yes, as the reduced mean-field bound for the nonzero acoustic modes. Phase 12 neither strengthens it into a full EC theorem nor removes it. |
| 8 | Has any conclusion been established for full Einstein–Cartan gravitational collapse? | No. No collapse solution, horizon, junction, regular bounce or baby universe is established. |

## 3. Evidence summary

| Finding | Classification |
|---|---|
| Phase 11 commit and audit verified | CONFIRMED |
| Phase 11 nonzero acoustic factorization | CONFIRMED WITH QUALIFICATIONS |
| Isotropic variance equals the existing q | CONFIRMED |
| PSD covariance conditions | CONFIRMED |
| Anisotropic covariance is trace-free | CONFIRMED |
| Anisotropic stress is incompatible with single FLRW | CONFIRMED |
| Covariance modes are zero-speed under ideal transport | CONFIRMED WITH QUALIFICATIONS |
| Zero-speed Jordan block possible | CONFIRMED mathematically |
| Strong hyperbolicity | NOT ESTABLISHED |
| Non-ideal transport | BLOCKED |
| Full EC collapse | NOT ESTABLISHED |

## 4. What Phase 12 establishes

* The spin covariance decomposes exactly into an isotropic variance and a traceless part.
* Positivity of the covariance imposes constraints on the anisotropic part.
* Isotropic variance is already encoded in `q(n_f)`.
* Anisotropic covariance is a background anisotropic-stress source, not a new derivative mode in the local FLRW block.
* The zero-speed sector is a genuine strong-hyperbolicity risk.

## 5. What Phase 12 does not establish

* a directional acoustic speed in an anisotropic background;
* a physical non-ideal spin-transport model;
* a polarized-background solution;
- a full Einstein–Cartan principal symbol;
* a regular bounce or a baby universe.

## 6. Final statement

> In the declared ideal-transport Weyssenhoff ensemble, finite variance and anisotropic covariance do not change the nonzero acoustic polynomial of the local FLRW block; they change the background stress and can introduce zero-speed degeneracies. Strong hyperbolicity is not established. The Phase 9 reduced bound remains valid within its stated mean-field scope, and no full EC collapse result follows.
