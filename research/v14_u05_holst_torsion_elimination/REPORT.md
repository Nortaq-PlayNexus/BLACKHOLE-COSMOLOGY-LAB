# U-05a — Holst/Barbero–Immirzi term and torsion elimination in Einstein–Cartan gravity

**Status:** additive research workspace on branch `research/v14-u05-holst-torsion-elimination-2026-12-25` (from published v13.0.0 commit `d688eeb`).  
**Decision:** **B — established within the stated algebraic action/convention scope.**  
**Programme status:** U-05 as a whole remains **PARTIAL / NOT_RESOLVED**; this report isolates and resolves the Holst/Immirzi torsion-elimination map, denoted **U-05a**.

## 1. Research question

The published v13 audit listed U-05 as open: a first-principles derivation of torsion elimination and the spin-squared coefficient from a complete Einstein–Cartan action. The minimal Einstein–Cartan action with a Weyssenhoff spin fluid and a Dirac field is well studied, but the project had not analysed the parity-even **Holst/Barbero–Immirzi term**

```text
L_grav = (1/kappa16) [ -R(Gamma) + (1/(2*beta)) eps^{mu nu rho sigma} R_{mu nu rho sigma}(Gamma) ],
kappa16 = 16*pi*G = 2*kappa_project,   kappa_project = 8*pi*G,
```

in the presence of both a Weyssenhoff spin tensor and a Dirac axial current.

This workspace asks:

1. Does the Holst term change the torsion field equation and the torsion-eliminated source terms?
2. What is the exact Barbero–Immirzi (`beta`) dependence of the effective spin-fluid and Dirac terms?
3. What does that imply for the project's minimal-EC baseline
   `alpha0 = kappa_project (hbar c)^2 / 32` and homogeneous bounce scale?
4. Which parts of U-05 remain unresolved after this calculation?

## 2. Action, conventions and sources

Conventions used by the independent script (`scripts/verify_holst_elimination.py`):

```text
signature:                 (+---)
epsilon^{0123} = +1,       epsilon_{0123} = -1
T^rho_{mu nu} = Gamma^rho_{mu nu} - Gamma^rho_{nu mu}
K_{lambda mu nu} = 1/2 ( T_{lambda mu nu} - T_{mu nu lambda} + T_{nu lambda mu} )
R^rho_{sigma mu nu} = d_mu Gamma^rho_{nu sigma} - d_nu Gamma^rho_{mu sigma}
                      + Gamma^rho_{mu lambda} Gamma^lambda_{nu sigma}
                      - Gamma^rho_{nu lambda} Gamma^lambda_{mu sigma}
```

The torsion-dependent action is

```text
S = integral sqrt(-g) [ (1/kappa16)( -R(Gamma) + (1/(2*beta)) eps^{mu nu rho sigma} R_{mu nu rho sigma}(Gamma) )
                        + alpha_Sigma Sigma^{ij} U^0 K_{i 0 j}
                        + eta S_mu J^mu ] + S_metric-matter + L_PF + L_Dirac-connection-independent,
```

with `U^0 = 1` in the comoving frame, Frenkel condition `Sigma^{mu 0} = 0`,
`S^sigma = eps^{sigma mu alpha beta} T_{mu alpha beta}`, and `eta = 1/8` for a minimally coupled Dirac field.
The Weyssenhoff index ordering `K_{i 0 j}` (equivalently `Sigma^{mu nu} U^lambda K_{mu lambda nu}` in our convention) is the channel that reproduces the standard minimal-EC spin term; the superficially similar `K_{ij0}` ordering is a null/pure-constraint channel and is checked as a negative control.

Primary sources and hashes are recorded in `SOURCE_REGISTER.md`. The main result agrees with de Berredo-Peixoto & de Souza, arXiv:1506.09071, Eq. (18), and the Dirac limit agrees with arXiv:0812.1298v4, Eqs. (IV.33)–(IV.37).

## 3. Independent component derivation

Because the metric is held fixed and torsion appears algebraically (no derivatives of torsion after integrating by parts), the torsion-dependent Lagrangian on a constant-torsion background is quadratic in the 24 independent components of `T^rho_{mu nu}`. The script:

1. constructs the 24-component basis of antisymmetric `T^rho_{mu nu}`;
2. computes `R(Gamma)` and `eps^{mu nu rho sigma} R_{mu nu rho sigma}(Gamma)` directly from the contortion/curvature definitions for basis vectors and sums, building symmetric 24x24 quadratic forms `M_R` and `M_E`;
3. forms the gravitational quadratic form for each `beta`:
   `A(beta) = -M_R + (1/(2*beta)) M_E`, normalized by `kappa16` overall;
4. forms linear source vectors for a random Frenkel spin tensor and a random axial current;
5. solves the stationary condition `2 A x + b = 0` and evaluates the on-shell effective action.

No decomposition formula from a paper is assumed; the curvature and contortion identities are evaluated component by component. As a cross-check, the script also verifies the direct identities for `R(Gamma)` and the Holst pseudoscalar on generic random torsion.

## 4. Result

Let

```text
theta(beta) = beta^2 / (1 + beta^2).
```

The independent 24x24 elimination gives, for every tested real nonzero `beta` (including negative values),

```text
L_eff = kappa16 * theta(beta) * [
    (alpha_Sigma^2 / 4) Sigma_{mu nu} Sigma^{mu nu}
    - alpha_Sigma * eta * eps^{mu nu rho sigma} J_mu Sigma_{nu rho} U_sigma
    + 6 eta^2 J_mu J^mu
] + (terms independent of torsion),
```

where the sign of the cross term is fixed by `eps^{0123}=+1` and `J_mu`, `U_sigma` index positions; its magnitude and common `theta` factor are orientation-independent.

### 4.1 Numerical verification (all ratios expected = 1)

The script uses a fixed seed and evaluates eight values `beta in {0.25, 0.5, 1, 2, 10, -1, -2, 10^6}`. All ratios agree to better than `1e-9`; machine-readable values are in `validation/HOLST_ELIMINATION_RESULTS.json`.

| Quantity | Closed form checked | Result |
| --- | --- | --- |
| Weyssenhoff spin term | `(theta/4) Sigma_{mu nu}Sigma^{mu nu}` | PASS, all 8 values |
| Dirac term (`eta=1/8`) | `6 theta eta^2 J_mu J^mu = (3/32) theta J^2` | PASS, all 8 values |
| spin–current cross term | `-theta eps^{mu nu rho sigma} J_mu Sigma_{nu rho} U_sigma` | PASS, all 8 values |
| swapped `K_{ij0}` control channel | zero effective coefficient | PASS, all 8 values |
| `beta -> infinity` | `theta -> 1`: minimal Einstein–Cartan result recovered | PASS |
| `beta -> 0` | `theta -> 0`: torsion-eliminated source terms vanish | PASS |
| `beta -> -beta` | all three coefficients unchanged (even in `beta`) | PASS |

The condition numbers of `A(beta)` are between about 1.44 and 4.00 over these trials, and `M_R`, `M_E` both have rank 24.

## 5. Mapping to the BLACKHOLE COSMOLOGY LAB normalization

### 5.1 Weyssenhoff spin fluid

The project's spin invariant and minimal-EC spin correction are

```text
s^2 = (1/2) Sigma_{mu nu} Sigma^{mu nu},
q_min = (kappa_project / 4) s^2.
```

Since `kappa16 = 2 kappa_project`, choosing the spin-contortion normalization

```text
alpha_Sigma = 1/2
```

maps the Holst result to

```text
q(beta) = theta(beta) * (kappa_project / 4) s^2
        = theta(beta) * q_min.
```

This is the exact consequence of the Holst action at the algebraic torsion-elimination level. In particular, the project's minimal-EC baseline is the **`beta -> infinity` limit** (`theta -> 1`), not a generic finite-`beta` value.

Combining this with the project's random-spin micro-average
`s^2 = (hbar c n_f)^2 / 8` (an explicit convention/assumption retained from the baseline model):

```text
alpha(beta) = theta(beta) * alpha0,
alpha0 = kappa_project (hbar c)^2 / 32,
q(beta) = alpha(beta) n_f^2.
```

Thus the Holst term does not change the tensor structure; it multiplies the entire torsion-mediated spin-fluid correction by `theta(beta) in [0,1)`. The micro-average factor 1/8 remains a separate convention issue and is not derived here.

### 5.2 Dirac branch

With `eta = 1/8`,

```text
L_eff^J = kappa16 theta * 6 * (1/8)^2 J_mu J^mu
        = kappa_project * theta * (3/16) J_mu J^mu.
```

The spinor effective operator is therefore multiplied by the same `theta(beta)`.
Under the project's Dirac source-model normalization `q_D = 9 kappa_project/16 (hbar c n_f)^2` at `theta = 1`, the same averaging convention gives

```text
q_D(beta) = theta(beta) * q_D(infinity).
```

The action-level `theta` factor is exact here; matching it to the project's numerical `q_D` also uses the project's current-averaging convention, so that last identification is conditional.

### 5.3 Homogeneous bounce scale

For the flat radiation benchmark used in the project (`rho = rho0 a^-4`, `n_f = n0 a^-3`, `q = theta alpha0 n_f^2`), the turning point `H = 0` gives `rho = q`:

```text
a_b(beta) = a_b(infinity) * sqrt(theta(beta))
          = a_b(infinity) * |beta| / sqrt(1 + beta^2).
```

For the project M1 reference `a_b(infinity) = 0.2` (dimensionless `a0 = 1`):

| `beta` | `theta` | `a_b` |
| ---: | ---: | ---: |
| 0.25 | 0.0588235294 | 0.0485071250 |
| 0.5 | 0.2 | 0.0894427191 |
| 1 | 0.5 | 0.1414213562 |
| 2 | 0.8 | 0.1788854382 |
| 10 | 0.9900990099 | 0.1990074380 |
| infinity | 1 | 0.2000000000 |

Finite `beta` delays/shrinks the spin-fluid bounce relative to the minimal-EC baseline; `beta -> 0` removes the torsion-mediated correction in this model. No observational determination of `beta` is made.

## 6. What is resolved and what remains open

**Resolved conditionally (B):**

- Adding the Holst term to the algebraic Einstein–Cartan action with a Weyssenhoff fluid and a Dirac field multiplies every torsion-eliminated quadratic source term by `theta = beta^2/(1+beta^2)`.
- The project's minimal-EC baseline `alpha0 = kappa (hbar c)^2 / 32` is recovered for `beta -> infinity`; finite `beta` gives `alpha(beta) = theta alpha0`, and the homogeneous bounce scale scales as `sqrt(theta)`.
- The independent 24-component computation agrees with the effective action reported by de Berredo-Peixoto & de Souza (arXiv:1506.09071) and with the Dirac limit of Kaźmierczak (arXiv:0812.1298v4).

**Still open (U-05 remains PARTIAL/NOT_RESOLVED):**

- a first-principles matter action for the Weyssenhoff fluid itself (a fluid is effective, not a fundamental Lagrangian; `alpha_Sigma = 1/2` is fixed by matching the minimal-EC normalization);
- the project's spin micro-average (`1/8` vs fixed `1/4` vs quantum `3/4`) and the PBO printed-factor inconsistency;
- a complete Noether identity, derivative-stress `b_{mu alpha beta}`, canonical-to-metric Belinfante–Rosenfeld bridge, boundary/Nieh–Yan terms and complete conservation correspondence;
- any quantum-gravity or observational determination of `beta`;
- inhomogeneous collapse/bounce, horizons, junction conditions and black-hole-interior cosmology (U-08);
- independent human peer review.

No complete torsionful Einstein–Cartan solution, regular bounce, black-hole interior, baby universe or observational prediction is claimed.

## 7. Reproduce

```text
python -B -X utf8 research/v14_u05_holst_torsion_elimination/scripts/verify_holst_elimination.py
python -B -X utf8 -m pytest -q -p no:cacheprovider research/v14_u05_holst_torsion_elimination/tests
```

Outputs:

- `validation/HOLST_ELIMINATION_RESULTS.json`
- `validation/pytest_holst.log`
- `SOURCE_REGISTER.md`
