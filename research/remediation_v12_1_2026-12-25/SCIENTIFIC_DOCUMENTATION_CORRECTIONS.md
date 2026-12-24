# Scientific documentation corrections (v12.1)

This document corrects three over-scoped or ambiguous descriptions carried into the v12.0.0 candidate: (1) the H-sector rank/nullity interpretation, (2) the spin-transport identity described as "full Weyssenhoff transport", and (3) the bounce described without sufficient scope, energy-condition and normalization caveats. It also records the spin-normalization wording correction. Historical v12.0.0 and earlier files remain **unaltered** as archival evidence; this document and the v12.1 validation outputs are their authoritative successors.

## 1. H-sector: algebraic selection/projection matrices, not physical degrees of freedom

**Superseded / withdrawn wording (v12.0.0 and earlier interpretations):**

- Any reading of the 30×60 / 42×60 ranks as counting physical degrees of freedom, e.g. "30 → 18 physical modes", "12 physical time-evolution modes are removed", or "gauge reduction to 18 DOF".
- Any statement that the 12 restricted directions are gauge modes or are dynamically eliminated by the equations of motion.

**Corrected description.**

- Formal unknowns: `H_{(μα),(ij)}` — 10 symmetric derivative pairs `(μα)` × 6 antisymmetric spin pairs `(ij)` = 60 columns.
- Frenkel row set: 30 equations `H_{(μα),(0j)} = 0`. The resulting 30×60 matrix is a **selection/projection matrix**: after permuting columns into fixed/free blocks it is exactly `[I₃₀ | 0]`. Rank 30, nullity 30. This is an algebraic identity about the row/column indexing, not a dynamical or physical degree-of-freedom count.
- Restricted row set: add 12 rows `H_{(0μ),(ij)} = 0` with `μ = 0,1,2,3` and spatial spin pairs `ij ∈ {12,13,23}`. The 42×60 matrix is again a selection/projection matrix (permutation of `[I₄₂ | 0]`); rank 42, nullity 18. The 18 free columns are exactly the spatial-derivative/spatial-spin block `H_{(ij),(kl)}`.
- The **12 restricted directions** are second-derivative ansatz components `H_{(0μ),(ij)}` set to zero by the flat ideal-transport assumption used in phase 49N/49F-type analyses. They are not gauge directions and not physically counted modes. Whether these second-derivative components are allowed, constrained or propagated in the full torsionful Einstein–Cartan system requires the full field equations and constraint propagation, which remain **C (open)**.
- Consequence: the formal results "30×60 rank 30/nullity 30; restricted 42×60 rank 42/nullity 18" stand (formal/algebraic PASS), but no physical degree-of-freedom claim is made. The 49S curvature-source placement failure (antisymmetric in `(μ,α)` for any connection) is unaffected by this clarification.

**Evidence:** `validation/independent_target_checks_v12_1.json` (T-HSECTOR: `matrix_is_selection_identity_block_up_to_permutation = true`, `nullspace_is_standard_free_columns = true`, `transport_fixed_columns_count = 12`, interpretation string); `PHASE_REGISTER_V12_1.json` row 49N.

## 2. Spin transport: scoped ideal-tetrad/FLRW result, not "full Weyssenhoff transport"

**Superseded / withdrawn wording:**

- "full Weyssenhoff transport", "full transport law", "full local relation" without qualification (including v12.0.0 C-021 and Gaps 2/8 wording), and any implication that the identities below are the complete torsionful transport/conservation law for a Weyssenhoff fluid in an arbitrary spacetime.

**Derived identities and their exact scope.**

Scope assumptions: orthonormal tetrad `{u, b_i}` with `u = e_0`, `η = diag(1,−1,−1,−1)`; ideal tetrad transport `D_u b_i = ω_i{}^j b_j − A_i u`, `D_u u^μ = a^μ = (0, −A_1, −A_2, −A_3)`; spin tensor `S^{μν} = (1/2) σ^{ij} b_i^μ b_j^ν` with Frenkel condition `S^{μν}u_ν = 0`; rotation of the spin components `D_u σ = [ω, σ]` (the opposite sign convention is also checked); no torsion contribution to `D_u` is included (Levi-Civita/tetrad-compatible derivative in the material frame). Under these assumptions:

```text
D_u S^{μν} = 2 u^{[μ} S^{ν]ρ} a_ρ − θ S^{μν},          θ = ∇_λ u^λ
∇_λ (u^λ S^{μν}) = 2 u^{[μ} S^{ν]ρ} a_ρ
```

In FLRW comoving flow (`a_ρ = 0`, `θ = 3H`, `k` arbitrary), these reduce to

```text
D_u S^{μν} = −3H S^{μν},        ∇_λ(u^λ S^{μν}) = 0,
dot S_ij + H S_ij = 0  (lower spatial),   S_ij ∝ a⁻¹, S^{ij} ∝ a⁻⁵, S² ∝ a⁻⁶, σ_ij ∝ a⁻³.
```

These are exact **within the stated ideal-tetrad/FLRW kinematics** (symbolic verification both signatures; 12 randomized numeric trials in the v12.1 T-SPIN check, max residual < 1e-10; 25 trials in the earlier v12.0.0 check). They are not a "full Weyssenhoff transport" statement.

**Terms/ingredients still required for a full Weyssenhoff/torsionful transport and conservation law** (all open, C):

1. Torsion/contortion contributions to the covariant derivative and connection (`Q^λ_{μν} = κ u^λ S_{μν}`); the material derivative must be consistent with the Riemann–Cartan connection, not only the Levi-Civita/tetrad frame.
2. Non-ideal tetrad/material-frame terms when `D_u b_i` is not `ω_i{}^j b_j − A_i u` (additional rotation, expansion, shear, vorticity, or spin-density gradient contributions to `D_u S`).
3. Evolution of the spin-density magnitude and temperature/equation of state (microscopic closure beyond `n_f ∝ a⁻³` and constant per-particle spin).
4. The lower-order derivative-stress tensor `b_{(μα)β}` (and antisymmetric/derivative stress terms in the effective energy-momentum tensor, cf. PBO Eq. (4.7) derivative term).
5. Conservation/Noether identity for total (metric + spin + torsion) sources; the spin-current divergence alone is not the full conservation statement.
6. General accelerated/expanding/rotating flows and inhomogeneous spatial dependence with the Frenkel projection; the FLRW scaling is a special case, not a general solution.

**Evidence:** `validation/independent_target_checks_v12_1.json` (T-SPIN, T-52); `DEPENDENCY_PROPAGATION_V12_1.json` DEP-11.

## 3. Bounce: effective homogeneous fluid truncation with explicit assumptions and caveats

**Superseded / withdrawn wording:**

- Any unqualified "Einstein–Cartan bounce", "regular bounce", "torsion removes the big-bang singularity" or implication that the bounce is a complete torsionful EC solution, an inhomogeneous regular spacetime, or a black-hole interior universe.
- Any presentation of `a_b = 0.2` as a prediction rather than the baseline-convention value for specific benchmark parameters.

**Corrected description.**

- **Model class:** effective homogeneous fluid truncation — perfect fluid (`ρ(a) = ρ_m0 a⁻³ + ρ_r0 a⁻⁴ + ρ_vac`, `p(a) = ρ_r0 a⁻⁴/3 − ρ_vac`) plus an algebraic spin-spin correction `q(a) = α n_f² = α n0² a⁻⁶`, with `ρ_eff = ρ − q`, `p_eff = p − q`, torsion eliminated algebraically and the spin fluid assumed ideal, Frenkel and randomly averaged.
- **Assumptions:** positive `α` (or at least `q > 0` at the bounce), `n_f ∝ a⁻³`, effective continuity `dρ_eff/dt + 3H(ρ_eff+p_eff) = 0`, standard Friedmann/acceleration equations for `ρ_eff, p_eff`, flat `k = 0`, `Λ = 0`, radiation-only benchmark (`ρ_r0 = 1`) for the numerical table; the general formulas retain `ρ_m0, ρ_vac, k, Λ`.
- **Equations:** `H² = κρ_eff/3 − k/a² + Λ/3`; `ä/a = −κ(ρ_eff+3p_eff)/6 + Λ/3 = −κ(ρ+3p−4q)/6 + Λ/3`; at a turning point `H = 0` with `Λ = 0`, the bounce condition is `4q > ρ + 3p` (with `Λ`: `4q > ρ + 3p − 2Λ/κ`); small-`a` limit `a⁶H² → −ακ n0²/3 < 0`.
- **Flat radiation solution:** `a_b = sqrt(q0/ρ_r0)` (derived, not assumed), `q_b = ρ_b`, `ä/a = κq_b/3`, `R = −2κq_b`, `Ric² = K = 12(ä/a)²`, `Weyl² = 0`.
- **Energy conditions at the bounce:** `ρ_eff = 0`, `p_eff = −2ρ_b/3`; hence **NEC** (`ρ_eff+p_eff = −2ρ_b/3 < 0`), **SEC** (`ρ_eff+3p_eff = −2ρ_b < 0`), **WEC** and **DEC** are all violated at the bounce. This is the spin-spin repulsion mechanism; it is not a claim of physical viability or a singularity-theorem resolution in a complete theory.
- **Normalization sensitivity:** the effective model depends on `α` only through `q0 = αn0²`; with `n0²` fixed, `α = κ/32, κ/16, κ/8, 3κ/16` gives `a_b = 0.2, 0.282843, 0.4, 0.489898`, `t_b = 0.185097, 0.192440, 0.201631, 0.206171`, and `ä(b) = 1047.198, 370.240, 130.900, 71.253`. Increasing `α` by `r` raises `a_b` by `√r` and lowers bounce curvature/energy-condition magnitudes. At fixed `α`, rescaling `n0` is degenerate with rescaling `α` in the background. The micro-average value (`1/8`, `1/4`, `3/4`, or PBO printed) is not derived from first principles (Class D).
- **Non-claims:** not a complete torsionful Einstein–Cartan spacetime solution; not an inhomogeneous bounce or stability proof; not strong hyperbolicity; not a black-hole interior cosmology, baby universe, horizon or junction-condition result. Dirac-spinor branch (`p_eff = p + q_D`) has raw continuity residual `6H q_D` and is not assigned bounce numbers here.
- **Baseline reference:** only M1 (`α = κ/32`, `q0 = 0.04`, `ρ_r0 = 1`, `k = 0`, `Λ = 0`) reproduces `a_b = 0.2`, `t_b = 0.1850973`, `ä_b = 1047.19755`; the other conventions give different values.

**Evidence:** `COSMOLOGY_MODELS_V12_1.md`; `validation/cosmology_models_results.json`; `PHASE_REGISTER_V12_1.json` rows 42, 43; DEP-12.

## 4. Spin-normalization wording correction (C-025)

- Withdraw `S² = s² = σ²/8 = (ℏ c n_f)²/8` (v12.0.0 Gap 7 / C-024). Correct: `s_P = 2 S_OK` (Class B conversion); if `s_P² = (ℏ c n_f)²/8`, then `S_proj² = σ_A²/8 = (ℏ c n_f)²/32`, `σ_A² = (ℏ c n_f)²/4`, and `q = κ s_P²/4 = κ S_proj² = κ(ℏ c n_f)²/32 = α n_f²` with `α = κ(ℏ c)²/32`. The numerical `α` is unchanged; only the mixed-convention scalar label was wrong (Class C transcription error in the remediation text).
- Micro-average `1/8` vs `1/4`/`3/4` is Class D (unresolved); random orientation averaging does not explain the factor. See `SPIN_NORMALIZATION_DERIVATION.md`.

## 5. Where the superseded wording appears (retained, not rewritten)

| Historical artifact (retained unchanged) | Superseded element | v12.1 authoritative successor |
| --- | --- | --- |
| `research/remediation_integrity_2026-12-25/THEORETICAL_GAPS_ASSESSMENT.md` | Gap 7 "chain closes", `S²=s²=σ²/8=(ℏcn)²/8`; "full transport relation"; bounce scope | `SPIN_NORMALIZATION_DERIVATION.md`, `COSMOLOGY_MODELS_V12_1.md`, this document |
| `research/remediation_integrity_2026-12-25/CORRECTIONS_AND_RECALCULATION_REGISTER.md` | C-021 "Full transport"; C-023 bounce scope; C-024 mixed normalization | same; `PHASE_REGISTER_V12_1.json` updates rows 42, 43, 48, 49N, 55, 58, 59, 61, 62 |
| `research/remediation_integrity_2026-12-25/FINAL_REMEDIATION_REPORT_2026-12-25.md` | sections calling the H-sector reduction a physical-mode count or the transport "full"; readiness verdict for v12.0.0 | `V12_1_REMEDIATION_REPORT.md`; readiness verdict for v12.1 |
| `research/remediation_integrity_2026-12-25/validation/independent_target_checks.json` | T-HSECTOR `dof_interpretation` wording (rank/nullity physical reading) | `validation/independent_target_checks_v12_1.json` T-HSECTOR |
| `research/remediation_integrity_2026-12-25/validation/theoretical_gap_checks.json` | GAP-07 "S²=s²"; GAP-11-12 single-convention bounce | `validation/normalization_results.json`, `validation/cosmology_models_results.json` |
| `research/remediation_integrity_2026-12-25/tests/test_remediation_regressions.py` and `scripts/independent_target_checks.py` | dependence on excluded corrupt Phase 62 originals (not reproducible from public archive) | `tests/test_v12_1_regressions.py`, `scripts/independent_target_checks_v12_1.py`, `PHASE62_QUARANTINE_RECORD.json` |

The v12.0.0 payload itself remains byte-identical inside the v12.1 archive; its superseded claims are identified here and in the dependency register rather than erased.
