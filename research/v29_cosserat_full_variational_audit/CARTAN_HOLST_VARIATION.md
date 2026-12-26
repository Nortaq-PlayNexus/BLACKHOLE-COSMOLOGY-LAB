# Independent Cartan–Holst variation (C17)

## 1. Gravitational action and conventions

Signature `(+---)`, `ε^{0123}=+1`, `T^ρ{}_{μν}=Γ^ρ{}_{μν}-Γ^ρ{}_{νμ}`, contortion `K_{λμν}=½(T_{λμν}-T_{μνλ}+T_{νλμ})`, curvature `R^ρ{}_{σμν}=∂_μΓ^ρ{}_{νσ}-∂_νΓ^ρ{}_{μσ}+Γ^ρ{}_{μλ}Γ^λ{}_{νσ}-Γ^ρ{}_{νλ}Γ^λ{}_{μσ}`. The U-05a gravitational density is
```text
L_grav = (1/κ16)[ -R(Γ) + (1/(2β)) ε^{μνρσ} R_{μνρσ}(Γ) ],
κ16 = 16πG = 2 κ_project .
```
On a fixed metric background with algebraic torsion, define the 24-component torsion vector `x` and symmetric quadratic matrices `M_R`, `M_E` by
```text
R(Γ)|_tors = x^T M_R x ,    ε^{μνρσ}R_{μνρσ}(Γ)|_tors = x^T M_E x .
```
Both matrices are symmetric and full rank (`rank M_R = rank M_E = 24`), with residual `< 1e-12` in the independent implementation.

## 2. Connection variation

Vary the independent metric-compatible connection, `δΓ=δK`, with fixed metric and fixed matter fields. The variation of the gravitational torsion action is
```text
δS_grav = (1/κ16) ∫ 2 x^T A(β) δx ,       A(β) := -M_R + (1/(2β)) M_E .
```
Now vary the matter kinetic term plus the independent Weyssenhoff interaction. From C16,
```text
L_torsion-matter = (1/2) S^{ij}Ω^K_ij + α S^{ij}Ω^K_ij
                 = (α+1/2) Σ^{μν}u^λ K_{μλν}
                 = β_src Σ^{μν}u^λ K_{μλν},
β_src := α + 1/2 .
```
An independent component calculation in `scripts/cartan_holst_variation.py` directly varies `(1/2)S^{ij}Ω^K_ij` with respect to each of the 24 torsion basis components and in rest and boosted frames reproduces `(1/2)b_cov·δx` with max residual `4.44e-16`. Thus the bulk torsion equation is
```text
(2/κ16) A(β) x + β_src b_S = 0 ,
T(β) = -(κ16 β_src / 2) A(β)^{-1} b_S ,
```
where `b_S` is the U-05a source vector for the physical channel `Σ^{ij}K_{i0j}` in the rest frame and `b_cov` is its covariant `Σ^{μν}u^λK_{μλν}` promotion.

No derivatives of `x` appear; the torsion equation is algebraic. There are no propagating torsion modes in this constant-torsion/algebraic-elimination sector. Nonlinear derivative torsion (if added later) is outside this action.

## 3. Comparison with U-05a and double counting

- **U-05a reference:** with `L_Σ` alone and `α=1/2` (no kinetic contortion term), `β_src=1/2` and `T_U=-(κ16/4)A(β)^{-1}b_S`. The effective spin quadratic term is
  `L_eff = κ16 θ(β)[(α²/4)Σ_{μν}Σ^{μν}]` with `α=1/2`, giving `q(β)=θ(β)κ_project s²/4`, `s²=½Σ²`, matching the minimal-EC normalization.
- **Kinetic term only (`α=0`):** `β_src=1/2`; the same `T_U` and same `q_min` normalization are recovered. This is the non-double-counted embedding of the material kinetic term.
- **v28 as written with both kinetic and `L_Σ(α=1/2)`:** `β_src=1`; `T_v28=2T_U` for the same `S` and the eliminated spin term is `4q_min` (at the same `S`). The Cartan equation is **not** algebraically identical to the U-05a equation unless the source is renormalized (`α=0` or equivalent).
- **Numerical checks:** `cartan_holst_variation.py` gives `||T(α=1/2)||/||T(α=0)||=2.0` and effective-spin ratio `4.0` for all 13 tested `β`; `torsion_double_counting.py` independently confirms the same ratios.
- **Workstream-B result:** Workstream B found `Δ_{μν}=K^λ{}_{λ0}S_{μν}-K^ρ{}_{0μ}S_{ρν}-K^ρ{}_{0ν}S_{μρ}=0` for the rest-frame symbolic baseline and numerical boosted frames. Because `Δ` is linear in `K`, doubling `T` (and hence `K`) gives `Δ_new=2Δ_baseline=0`; both `α=0` and `α=1/2` pass the `Δ=0` check (maximum residual `2.22e-16` in `cartan_holst_variation.py`). Thus the Workstream-B cancellation does not diagnose the double-counting; the normalization factor does.

## 4. β limits

### β → ∞ (minimal Einstein–Cartan / weak Holst)
`A(β)→-M_R`, which is invertible. `T` tends to the finite minimal-EC torsion, `θ→1`, and all normalized matter coefficients approach their minimal-EC values. No irregularity occurs in this limit.

### β → 0 (strong Holst limit)
The Holst coefficient `1/(2β)` diverges. `A(β)` is dominated by `(1/(2β))M_E`; since `M_E` has rank 24, `A(β)` remains invertible for each finite nonzero `β` and the fixed-source torsion solution tends to zero:
```text
T(β) = -(κ16 β_src / 2) [ (1/(2β))M_E - M_R ]^{-1} b_S
     = O(β) → 0 .
```
For the physical Weyssenhoff channel `b_S^T M_E^{-1} b_S=0`; therefore the leading effective source term is not linear in `β` but quadratic:
```text
L_eff ∝ θ(β) ∝ β² ,      ||T|| ∝ |β| .
```
The power-law fit in `torsion_double_counting.py` gives exponent `0.99999` for `||T||` and `1.99998` for the effective spin coefficient over `β=10^-4…10^-2`. At exactly `β=0` the coefficient `1/(2β)` is undefined: the Holst action is singular, not a regular finite-action point. The Nieh–Yan boundary coefficient also diverges.

### β → -β (Holst sign flip)
`A(-β)=-M_R-(1/(2β))M_E`; the Holst term changes sign. For the physical channel, the evaluated effective spin coefficient is even in `β` (`max |L(+β)-L(-β)| = 0` in the tested symmetric pairs), and the torsion norm is likewise equal in the tested pairs. This evenness is a property of the source channel, not a universal statement: a source with nonzero `b^T M_E^{-1}b` (e.g. a generic source outside the physical Weyssenhoff projection) can produce odd contributions. No `β` parity theorem is claimed beyond the tested channel.

### Operator invertibility
A dense scan of `60` `β` values in `[-10^6,-10^-6] ∪ [10^-6,10^6]` gives minimum singular value `0.500`, condition numbers `1.0…4.0`, and no singular `β`. The generalized eigenvalues of `M_E^{-1}M_R` in the sampled computation have real parts `< 1.6e-16` (samples `±0.5 i`), consistent with no real-`β` determinant zero; this is numerical evidence, not a symbolic proof for all real `β`.

## 5. Boundary terms (Nieh–Yan)

U-05c (`research/v16_u05c_nieh_yan_boundary`, separately verified) gives, in these conventions,
```text
ε^{abcd}R_{abcd}(Γ) = -(1/2) ε^{abcd} T^e{}_{ac}T_{ebd} - ∂_c S^c ,
S^c := ε^{cabd}T_{abd} .
```
Hence the Holst density contains the boundary term
```text
-(1/(2β κ16)) ∂_c S^c .
```
On a region `M` with boundary `∂M`,
```text
S_boundary = -(1/(2β κ16)) ∮_{∂M} S^c dΣ_c .
```
If torsion is varied freely on the boundary, the variation contains `δS_boundary`, so stationarity requires either the essential condition `δS^c|∂M=0` or a compensating counterterm
```text
S_ct = +(1/(2β κ16)) ∮_{∂M} S^c dΣ_c
```
(sign orientation-dependent; the necessity of a prescription is independent of orientation). For compactly supported variations or closed/periodic manifolds the boundary term vanishes and the bulk algebraic torsion equation above holds. As `β→0`, both the Holst bulk coefficient and the boundary/counterterm coefficient diverge; the boundary prescription becomes essential in that limit. The curved-boundary densitized form and junction matching are not independently solved here.

## 6. Verdict on C17 and corrections D/E

- **C17 status:** connection variation and algebraic Cartan–Holst equation **DERIVED and numerically cross-checked**, including β limits and the independent-connection source. The candidate as written (`α=1/2` plus kinetic term) **FAILS** the requirement that the Cartan equation be unchanged; with `α=0` on a closed manifold/fixed boundary it is **CONDITIONAL/PASS**.
- **Correction D:** the RC kinetic term and U-05a interaction **cannot coexist without double-counting** at fixed `α=1/2`: the kinetic term itself is the U-05a channel with coefficient `1/2`; adding `α=1/2` doubles the source and quadruples the quartic spin coefficient. Non-double-counted coexistence requires `α=0` or a compensating renormalization. **REJECTED as written.**
- **Correction E:** the Cartan equation is algebraically identical after adding the material-frame kinetic term **only if** the independent `L_Σ` is removed/renormalized so that the total coefficient remains `1/2`. For v28 as written it is not identical (`T_new=2T_U` for the same `S`). **CORRECTED / CONDITIONAL.**

## 7. Assumptions and limitations

- Fixed metric background and constant/algebraic torsion elimination using the U-05a 24×24 operator; no derivative torsion, no propagating torsion.
- Boundary term is quoted from the prior verified U-05c local identity; curved-boundary/junction counterterm is not simulated or proven here.
- No Dirac source is included in the candidate kinetic term; if a Dirac field is added, its axial-current torsion source is a separate channel and mixed Holst parity terms need a separate computation.
- No nonlinear curved Einstein–Cartan–Holst solution or metric/tetrad backreaction is solved.
- Invertibility scan is finite numerical evidence; exact all-real-β proof remains a formal algebraic statement, not independently proven symbolically here.

Evidence: `validation/CARTAN_HOLST_VARIATION.json`, `validation/TORSION_DOUBLE_COUNTING.json`, `validation/INDEPENDENT_VALIDATION.json`; scripts `scripts/cartan_holst_variation.py`, `scripts/torsion_double_counting.py`, `scripts/independent_validation.py`.
