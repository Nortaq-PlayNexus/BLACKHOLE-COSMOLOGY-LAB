# Correction register — Workstream C (C15–C25)

All historical corrections remain preserved. This register explicitly revisits statements A–E from the v28 provisional derivation and records new v29 corrections/qualifications. Status words: **CONFIRMED**, **CORRECTED**, **REJECTED**, **CONDITIONAL**.

## A. Triad/material-orientation variation directly produces `D_u s + [Ω,s] = 0`

**Status: REJECTED as written; CORRECTED.**

Mathematical evidence:
1. Under the constrained parameterization
   `δu=v^k e_k`, `δe_j=v_j u+η^k_j e_k`, the complete variation of `Ω_ij=e_i·D_u e_j` is
   ```text
   δΩ_ij = -D_u η_ij + [Ω,η]_ij + v^k A_{ij}(e_k) + (v_j a_i - v_i a_j)
           + e_{iμ}u^ν δΓ^μ_{νρ}e_j^ρ ,       [Ω,η]=Ωη-ηΩ .
   ```
   The provisional `δΩ=D_uη+[Ω,η]` has the opposite sign for the derivative term relative to the commutator and omits the boost/spatial-connection/connection terms. The corrected pure-rotation formula matches direct variation to `4.44e-16`; the provisional formula fails all `20/20` random frame/connection trials (`MATERIAL_CONNECTION_CHECK.json`). The wrong relative sign cannot be repaired by changing `η` convention because `η→-η` flips both terms.
2. Variation of the constrained action with respect to the triad, after integration by parts along `u`, gives the transport equation with the measure expansion `θ` and the commutator sign
   ```text
   D_u S^{ij} + θ S^{ij}
     = [Ω^LC,S]^{ij} + (1+2α)[Ω^K,S]^{ij} ,
   ```
   For the canonical non-double-counted `α=0` choice this is
   `D_u S^{ij}+θS^{ij}=[Ω,S]^{ij}` with `[Ω,S]=ΩS-SΩ`. The provisional v28 plus sign `D_u s+[Ω,s]=0` corresponds to the opposite commutator sign under the explicit generator convention; it also omits `θ` and boundary terms.
3. This is a transport equation derived after using the constrained variation and integration by parts, not a direct algebraic output of the material-orientation variation alone. The spin-density variable and its density weight matter (`S^{ij}` scales as `a^-3` in FLRW, reproduced by `θ`).
4. Consistency check: isotropic quadratic/nonlinear `H` makes `[Ω,S]=0`, so `D_uS^{ij}+θS^{ij}=0` and `S^{ij}∝a^-3` (`SPIN_MODELS.json` residual `1.57e-16`/`0`); anisotropic `H` gives nonzero commutator `0.895` and precession.

Evidence: `VARIATIONAL_DERIVATION.md`, `validation/MATERIAL_CONNECTION_CHECK.json`, `validation/SPIN_MODELS.json`.

## B. Spin-density variation directly produces `Ω_ij = ∂h/∂s^{ij}`

**Status: CORRECTED / CONDITIONAL (CONFIRMED only in a restricted convention).**

Mathematical evidence:
1. Using independent reduced components `x=(S12,S13,S23)` and `(1/2)S^{ij}Ω_ij=x_aΩ_a`, the variation is unambiguous:
   ```text
   Ω^LC_{ij} + (1+2α) Ω^K_{ij} = h_{ij}    on components 12,13,23,
   h_a = ∂H_spin/∂x_a .
   ```
2. Only if the independent `L_Σ` is absent/renormalized (`α=0`) does this reduce to `Ω^RC_ij=h_ij`; with the v28 simultaneous `L_Σ` (`α=1/2`) it is `Ω^LC_ij+2Ω^K_ij=h_ij`, not `Ω_ij=h_ij`. Thus the provisional statement omitted the explicit `Ω^K` contribution of the extra interaction.
3. Derivative convention: for `Q=S_ijS^{ij}=2(x1²+x2²+x3²)`, the reduced derivative is `h_1=∂H/∂x1=4aS12`, whereas the formal full-tensor partial derivative `∂H/∂S^{12}` (holding all tensor slots independent) is `2aS12`. The factor 2 must be stated. The correct general statement uses the antisymmetric reduced gradient (projection onto antisymmetric spin variations), which is what the constrained kinetic pairing selects.
4. This equation is **algebraic** in `Ω`; it determines angular velocity/constitutive response, not spin transport. It does not by itself establish nontrivial precession: both quadratic and nonlinear isotropic models give `Ω∥S` and zero commutator (`SPIN_MODELS.json`).
5. For anisotropic `H` the reduced gradient is not parallel to `S`; this is where nontrivial evolution arises, requiring the extra material direction `m` that v28 did not specify.

Evidence: `VARIATIONAL_DERIVATION.md`, `CONSTITUTIVE_AND_LIMITS.md`, `validation/SPIN_MODELS.json`.

## C. Frenkel constraint is fully solved by triad construction

**Status: PARTIALLY CONFIRMED (kinematic) / CORRECTED (variation-level and dynamics).**

Mathematical evidence:
1. With `Σ^{μν}=e_i^μe_j^νS^{ij}` and the constrained triad `e_i·u=0`, `Σ^{μν}u_ν=0` holds identically on the constraint surface. This is the valid kinematic part.
2. It does **not** mean every variation-level constraint is automatically handled:
   - `u²=1`, `u·e_i=0`, `e_i·e_j=-δ_ij` require explicit multipliers `λ_u`, `λ^i`, `λ^{ij}`; their normal projections contribute constraint forces and fix multipliers, while only tangent components give the physical EOM.
   - A variation of an independent full `Σ^{μν}` would require an explicit Frenkel multiplier term `ζ_μ Σ^{μν}u_ν`; the triad parameterization hides this multiplier but does not remove its variation-level role. The Frenkel constraint can exchange spin components with the frame/boost constraints through those normal forces.
   - `H_spin(S,n)` is unspecified; Frenkel fixes the transverse subspace, not the spin magnitude dynamics or microphysical closure.
3. Moreover v28 wrote `e_i·e_j=+δ_ij`, which is inconsistent with real spacelike vectors in `(+---)`; the correct constraint is `e_i·e_j=-δ_ij`. With the wrong sign, the contraction/sign of `Ω^K` and boost constraints changes; the corrected sign is used in all v29 scripts.
4. The kinematic cancellation of Workstream B (`Δ=0`) does not solve variation-level constraints; it is an on-shell property of the self-consistent torsion/contortion and survives any scaling `T→cT`.

Evidence: `VARIATIONAL_DERIVATION.md` §§1,4,5; `validation/CONSTRAINT_DOF.json` (reduced constraints are second-class, not gauge); `validation/CARTAN_HOLST_VARIATION.json` (Δ=0 under scaling).

## D. RC kinetic term and U-05a interaction can coexist without double-counting

**Status: REJECTED as written; CONDITIONAL only after renormalization.**

Mathematical evidence:
1. Exact identity:
   ```text
   S^{ij}Ω^K_ij = Σ^{μν}u^λK_{μλν}
   ```
   verified to `3.55e-15` in rest/boosted frames. Therefore `(1/2)S^{ij}Ω^K_ij` is exactly the U-05a Weyssenhoff source with `α_Sigma=1/2`.
2. Adding `L_Σ=αΣ^{μν}u^λK_{μλν}` gives total coefficient `β_src=α+1/2`. With v28's `α=1/2`, `β_src=1`: for the same `S`, the torsion solution is doubled (`T_v28=2T_U`) and the torsion-eliminated spin quadratic coefficient is `(1+2α)²=4` times the U-05a/minimal-EC normalization. This is independent of `β` and confirmed by two independent computation paths (`4.44e-16` connection-variation residual; ratios `2.0` and `4.0`).
3. There is no independent tensor structure: the added interaction is a duplicate/rescaling of the same source channel, not a new independent coupling. Non-double-counted coexistence requires `α=0` (remove independent `L_Σ`) or an explicit redefinition/renormalization that keeps `β_src=1/2`. In that case the kinetic term itself supplies the U-05a source.

Evidence: `TORSION_COEFFICIENT_AUDIT.md`, `validation/TORSION_DOUBLE_COUNTING.json`, `validation/CARTAN_HOLST_VARIATION.json`.

## E. Cartan equation remains algebraically identical after adding the material-frame kinetic term

**Status: CORRECTED / CONDITIONAL.**

Mathematical evidence:
1. The equation remains **algebraic** in torsion for every finite nonzero `β` (the operator `A(β)=-M_R+(1/(2β))M_E` is full-rank; no propagating torsion mode added by the material kinetic term). It has the same structural form `(2/κ16)A(β)x+β_src b_S=0`.
2. It is **not** identical to the old U-05a equation with the old `L_Σ(α=1/2)` retained: total source is `b_S` instead of `(1/2)b_S`, so `T_new=2T_U` for the same `S` and the eliminated spin term is quadrupled. Thus the claim is rejected as unconditional.
3. The equation is algebraically identical to U-05a if and only if the total source coefficient is kept `1/2` — most simply `α=0` so the kinetic contortion part replaces `L_Σ` — on a closed manifold or with the Nieh–Yan boundary condition/counterterm. In that case `T=T_U` for the same `S`.
4. Workstream-B's `Δ_{μν}=0` holds for both scalings because `Δ` is linear in `K`; it cannot be used to justify coefficient identity. β limits: `β→∞` finite minimal-EC; `β→0` `T→0`, `L_eff∝β²`, Holst/Nieh–Yan coefficients diverge, `β=0` singular; β→−β even effective coefficients for the tested physical channel (not universal).

Evidence: `CARTAN_HOLST_VARIATION.md`, `validation/CARTAN_HOLST_VARIATION.json`, `validation/TORSION_DOUBLE_COUNTING.json`, `validation/INDEPENDENT_VALIDATION.json`.

## New v29 corrections/qualifications

| ID | Target | Issue | Correction / status |
| --- | --- | --- | --- |
| V29-CORR-01 | v28 triad metric | wrote `e_i·e_j=+δ_ij` | In `(+---)` real spacelike triad must be `e_i·e_j=-δ_ij`; corrected in formulas/scripts |
| V29-CORR-02 | v28 `L_fluid`/current/multipliers | no explicit `J^μ`, `φ`, constraints | Reference completion introduced for C18; v28 remains incomplete/not uniquely specified |
| V29-CORR-03 | Weyssenhoff limit | generic Cosserat action claimed to give ideal Weyssenhoff | Only conditional `α=0`, `H_spin=0`, closed/fixed boundary; generic `H_spin` is not ideal Weyssenhoff |
| V29-CORR-04 | Dirac limit | implied correspondence via spin density | Direct identification rejected (total-antisymmetry mismatch `1/√3` vs 1); controlled coarse-graining OPEN |
| V29-CORR-05 | Stability/DOF claims | no constraint/hyperbolicity audit in v28 | Reduced DOF=3 second-class; full count OPEN; unconditional hyperbolicity FAIL, biaxial saddle counterexample |
| V29-CORR-06 | Boundary variation | v28 omitted Nieh–Yan boundary term | U-05c boundary variation/counterterm required for free torsion boundary; quoted/conditional |
| V29-CORR-07 | Beta/Workstream B | earlier v27 boosted failure was broadcast bug | ERR-14 correction preserved; corrected covariant contraction passes; boosted numerical cancellation `6.34e-16` |

## Preservation of historical errata

The following prior corrections are preserved unchanged and were not overwritten/deleted:
- **ERR-04 / ERR-13**: v26 initial interacting Belinfante counterexample was retracted due to sign error in the `barψ` equation; corrected on-shell flat-space identity passes (`R` max `3.97e-14`). Files: `research/v26_u05d_interacting_counterexample/CORRECTION.md`, `research/integration_2026-12-25/ERRATA_AND_SUPERSESSION_REGISTER.{md,json}`.
- **ERR-14**: v27 boosted-covariance failure was a NumPy broadcasting bug in the contraction; corrected contraction gives `max|Δ|=8.79e-16` over tested boosts/β. Files: `research/v27_cartan_cancellation_proof/README.md`, `scripts/boosted_covariance_check.py`, `ERRATA...`.
- Published v13/v14 archives and all prior workspaces remain untouched; no publication action was taken.

## Overall correction verdict

The v28 screening survives the algebraic-action no-transport obstruction (the kinetic term is not purely algebraic in spin density), but the provisional claims A–E require the corrections above. In particular **A and D are rejected as written, C is only kinematically confirmed, and B/E are conditional on `α=0` plus explicit gradient/constraint conventions**. The candidate is not a complete variational theory.
