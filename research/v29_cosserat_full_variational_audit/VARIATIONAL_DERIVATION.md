# Variational derivation — material-tetrad / Cosserat action

**Scope.** C15 and C18, with the torsion split feeding C16/C17. All results use the project signature `(+---)`, metric-compatible Riemann–Cartan connection `Γ = Γ_LC + K`, and the U-05a torsion conventions. The v28 candidate is:
```text
S_v28 = ∫√-g [ L_fluid(n) + (1/2) S^{ij} Ω_ij - H_spin(S,n) + L_Σ + L_grav ] d^4x
Ω_ij = e_{iμ} u^ν ∇^{RC}_ν e_j^μ,   L_Σ = α Σ^{μν}u^λ K_{μλν},   Σ^{μν}=e_i^μ e_j^ν S^{ij}.
```
v28 omits the explicit fluid current, multipliers and some index/metric conventions. For C18 we introduce a minimal reference completion; this completion is an audit device, not a claim that v28 specified it.

## 1. Conventions and the triad normalization defect

- Signature `(+---)`, `u·u = +1`. A real spacelike triad orthogonal to `u` must satisfy
  `e_i·e_j = -δ_ij`, not `+δ_ij`. v28 wrote `+δ_ij`; this is inconsistent with `(+---)` real vectors and changes signs in metric contractions. All formulas below use `e_i·e_j=-δ_ij`.
- `S^{ij}=-S^{ji}` are independent internal spatial spin components; `e_{iμ}=g_{μν}e_i^ν`.
- `Σ^{μν}=e_i^μ e_j^ν S^{ij}`. Then `Σ^{μν}u_ν=0` identically whenever the triad is orthogonal to `u`.
- `D_u=u^ν∇_ν` is the full RC directional covariant derivative on spacetime vectors; internal component derivatives are ordinary scalar derivatives along `u`.
- `θ = (1/√-g) ∂_μ(√-g u^μ)` is the worldline-volume expansion used in integration by parts along `u`.

## 2. C15 — complete material-frame connection

Let `E_0=u`, `E_i=e_i`. The complete material frame is an orthonormal Lorentz frame with `E_a·E_b=η_ab`. Define the full Ricci-rotation connection coefficients
```text
G_{ab|c} := E_a · ∇_{E_c} E_b ,       G_{ab|c}=-G_{ba|c}.
```
The spatial SO(3) connection along any direction `v^μ` is
```text
A_{ij}(v) := e_{iμ} v^ν ∇_ν e_j^μ ,       A_{ij}(v)=-A_{ji}(v).
```
The candidate angular velocity is only the `u`-component of the spatial block:
```text
Ω_ij := A_{ij}(u) = e_{iμ} u^ν ∇_ν e_j^μ = G_{ij|0}.
```
The full frame connection also contains the boost/acceleration block
```text
ω_{0i}(v) = u_μ v^ν∇_ν e_i^μ ,       ω_{0i}(u) = -a_i ,
a_i := e_i·D_u u = G_{i0|0} .
```
Thus `Ω_ij` is not the complete material-frame connection; it is the spatial-spatial part along `u`. The remaining spatial connection `A_{ij}(e_k)=G_{ij|k}` enters when `u` is varied, and the boost part is fixed by the fluid acceleration.

For an internal spatial covariant derivative, if `T^i` are internal components, `D_u^{int}T^i = u^ν∂_ν T^i + ...` with the appropriate `A`-connection; this must not be confused with the spacetime `D_u` acting on `e_j^μ`, which also produces the normal component `-a_j`.

### 2.1 Exact constrained variation

A variation preserving `u²=1`, `u·e_i=0`, `e_i·e_j=-δ_ij` can be parameterized by `v^k` and antisymmetric `η^k_j` (Euclidean): 
```text
δu = v^k e_k ,       δe_j = v_j u + η^k_j e_k ,       v_j=δ_jk v^k ,   η_ij=δ_ik η^k_j=-η_ji .
```
At fixed connection and metric, direct variation of `Ω_ij=e_i·D_u e_j` gives
```text
δΩ_ij = -D_u η_ij + [Ω,η]_ij + v^k A_{ij}(e_k) + (v_j a_i - v_i a_j)
        + e_{iμ} u^ν δΓ^μ_{νρ} e_j^ρ ,
[Ω,η] := Ωη - ηΩ .
```
The last term is the independent-connection variation; the `v^k A_{ijk}` term is the shift of the direction of differentiation `D_{δu}`, and the acceleration-wedge term comes from keeping `u·e_i=0`.

For a pure internal rotation (`v=0`, `δΓ=0`) this reduces to
```text
δΩ_ij = -D_u η_ij + [Ω,η]_ij .
```
The provisional v28 expression `δΩ = D_u η + [Ω,η]` has the wrong relative sign between the derivative and commutator terms. This is not a convention choice: sending `η→-η` flips both terms, so the relative sign remains wrong. The pointwise first-jet test (`scripts/verify_material_connection.py`) gives:
- general constrained variation vs the formula above: max residual `3.55e-15`;
- pure rotation vs `-D_uη+[Ω,η]`: max residual `4.44e-16`;
- pure rotation vs provisional `D_uη+[Ω,η]`: failure in `20/20` trials.

Index placement matters: `[Ω,η]_ij = Ω_{ik}η^k{}_j-η_{ik}Ω^k{}_j` in the all-lower convention used here; the derivative acts on the internal rotation matrix, not on a spacetime vector.

## 3. C16 — splitting the kinetic term and the torsion source

Split the connection `Ω=Ω^LC+Ω^K`. From the definitions,
```text
Ω^K_ij = e_{iμ} u^ν e_j^ρ K^μ_{νρ}
S^{ij} Ω^K_ij = S^{ij} e_{iμ}e_j^ρ u^ν K^μ_{νρ}
              = Σ^{μρ} u^ν K_{μνρ}
              = Σ^{μν} u^λ K_{μλν} .
```
Hence
```text
(1/2) S^{ij} Ω^K_ij = (1/2) Σ^{μν} u^λ K_{μλν} .
```
The kinetic term therefore already supplies exactly the U-05a Weyssenhoff source channel with coefficient `α_Sigma=1/2`. The identity was checked in rest and boosted frames with a max residual `3.55e-15` (`scripts/torsion_double_counting.py`).

With an additional independent `L_Σ = α Σ^{μν}u^λK_{μλν} = α S^{ij}Ω^K_ij`, the total coefficient of `S^{ij}Ω^K_ij` is
```text
β_src := α + 1/2 .
```
Equivalently, writing the reduced independent components `x=(S12,S13,S23)` and `S^{ij}Ω_ij=2 x·Ω`:
```text
L_torsion = x_a Ω^LC_a + (1+2α) x_a Ω^K_a .
```
Consequences are quantified in `TORSION_COEFFICIENT_AUDIT.md` and `CARTAN_HOLST_VARIATION.md`: with the v28 implied `α=1/2`, the torsion source is doubled for fixed `S` and the torsion-eliminated quadratic spin coefficient is multiplied by `4`; non-double-counted coexistence requires `α=0` (or an explicit renormalization that keeps `β_src=1/2`).

## 4. C18 — reference completion and constrained Euler–Lagrange equations

### 4.1 Reference action with explicit multipliers

To vary the variables named in the directive, use the following minimal completion (metric fixed first; `n` and `J^μ` independent, `φ` enforces particle-number conservation in potential form):
```text
S_ref = ∫√-g { -ρ(n) + (1/2) S^{ij}Ω_ij - H_spin(S,n)
               + α S^{ij}Ω^K_ij
               + J^μ ∂_μ φ
               + (λ_u/2)(u²-1) + λ^i (u·e_i)
               + (1/2) λ^{ij}(e_i·e_j+δ_ij)
               + μ_μ (J^μ - n u^μ)
               + L_grav[g,Γ] } d^4x .
```
Here `λ_u`, `λ^i`, `λ^{ij}` (symmetric) and `μ_μ` are independent multipliers; `L_grav` is the U-05a Einstein–Cartan–Holst density. On the constraint surface the multipliers drop from tangent variations and are fixed by the normal projections. The term `J^μ∂_μφ` yields particle-number conservation and an irrotational fluid completion; it is not a unique fluid action.

### 4.2 Variation with respect to `S^{ij}` (constitutive equation)

Define reduced derivatives `h_a := ∂H_spin/∂x_a` for `x=(S12,S13,S23)`; for a tensor `h_{ij}` whose independent entries are `h_{12}=h_1`, `h_{13}=h_2`, `h_{23}=h_3` (with antisymmetry):
```text
δL/δx_a = 0  =>  Ω^LC_{ij} + (1+2α) Ω^K_{ij} = h_{ij}    (on components 12,13,23) .
```
For `α=0` this is `Ω^RC_ij = h_ij`. With the v28 simultaneous `L_Σ (α=1/2)` the factor is `2` on `Ω^K`, so the provisional relation `Ω_ij=∂h/∂s^{ij}` is not the full variation unless `α=0` and the reduced-component derivative is intended. If `H` is treated with formal full-tensor derivatives, `∂(S_{ij}S^{ij})/∂S^{12}` differs by a factor of `2` from the reduced component derivative; the factor must be stated explicitly. This equation is algebraic in `Ω`; it is not a spin transport equation.

### 4.3 Variation with respect to the material triad (spin transport)

Use the pure-rotation constrained variation `δe_j=η^k_j e_k` (with `S` held fixed), the corrected `δΩ`, and integrate the `-D_uη` term by parts along `u` (dropping the compact-support boundary term; `θ` appears from the measure):
```text
D_u S^{ij} + θ S^{ij}
 = [Ω^LC,S]^{ij} + (1+2α) [Ω^K,S]^{ij} ,
[Ω,S]^{ij} = Ω^{ik} S_k{}^j - S^{ik} Ω_k{}^j    (matrix convention ΩS-SΩ).
```
For the canonical choice `α=0` this is `D_u S^{ij}+θS^{ij}=[Ω,S]^{ij}`. This is the corrected replacement for the provisional `D_u s+[Ω,s]=0`: v28's plus sign is opposite to the commutator term under the explicit generator convention above (and the volume-expansion term was omitted). The boundary term from integration by parts is
`-(1/2) ∮ S^{ij} η_ij u^μ dΣ_μ`; it must be canceled by a boundary condition or counterterm on a bounded region. Variation with respect to the boost part `v^k` and the fluid current constraints gives the fluid/spin force equation discussed in §4.5.

### 4.4 Variation with respect to `n`, `J^μ`, `φ`, `μ_μ`

```text
δφ:       ∇_μ J^μ = 0                      (particle-number conservation)
δJ^μ:     ∂_μ φ + μ_μ = 0  =>  μ_μ = -∂_μ φ
δμ_μ:     J^μ = n u^μ
δn:       -ρ'(n) - ∂_n H_spin - μ_μ u^μ = 0
          =>  μ·u = -ρ'(n) - H_{spin,n} .
```
The potential formulation gives an irrotational fluid; adding vorticity potentials or a different current action is a separate model choice not fixed by v28.

### 4.5 Variation with respect to `u^μ` (fluid/spin force equation)

In a local orthonormal rest frame (`u=(1,0,0,0)`, `e_i=(0,δ_i^a)`), take the boost variation `δu=v^k e_k`, `δe_j=v_j u+η^k_j e_k` (with `η=0`) and use the torsion-free part first; the `Ω^K`/`L_Σ` terms add the corresponding torsion contractions from the same variation formula. The matter variation gives
```text
n μ_k = (1/2) S^{ij} A_{ij}(e_k) + S^i{}_k a_i + (torsion/α terms) ,
```
where `A_{ij}(e_k)=e_{iμ}e_k^ν∇_ν e_j^μ`, `a_i=e_i·D_u u`. Combining with `μ_k=-∂_kφ` and the `n` equation yields the fluid Euler equation with a spin-connection/acceleration force. The normal projections fix `λ_u`; the multipliers `λ^i` and `λ^{ij}` are fixed by the components normal to the triad constraint surface. A noncompact/nonperiodic boundary requires the boundary term above; no boundary stress is claimed here.

### 4.6 Variation with respect to metric/tetrad and independent connection

The connection variation is expanded in `CARTAN_HOLST_VARIATION.md`; the matter hypermomentum source is
```text
δS_m = ∫√-g [ (1/2) T^{mat}_{μν} δg^{μν} + (combination of S^{ij}δΩ_ij + α δL_Σ) ] .
```
The metric/tetrad Euler–Lagrange equation is left in the exact variational form
```text
δS_grav/δg_{μν} + δS_m/δg_{μν} = 0   (or tetrad equivalent),
```
and the independent connection equation is
```text
(2/κ16) A(β) x + β_src b_S = 0 ,
```
with `A(β)=-M_R+(1/(2β))M_E`, `β_src=α+1/2`. Expanding the Einstein–Cartan–Holst metric/tetrad equation and solving it for a nonlinear curved solution is outside this audit; no gravitational solution or conservation claim is made from the formal variation alone.

## 5. Frenkel constraint

With the triad parameterization `Σ^{μν}=e_i^μe_j^νS^{ij}` and `e_i·u=0`, the Frenkel condition `Σ^{μν}u_ν=0` is satisfied identically on the constraint surface. It is **not** true that this solves every variation-level issue:

1. the constraints `u²=1`, `u·e_i=0`, `e_i·e_j=-δ_ij` require multipliers and produce normal forces;
2. a variation of an independent full spin tensor `Σ^{μν}` would need an explicit Frenkel multiplier `ζ_μ Σ^{μν}u_ν`; that is absent in the triad-reduced parameterization;
3. the multiplier equations determine normal components (including boost parts of `e_i`) but do not automatically equate to the independent-connection spin current or Noether identity;
4. `H_spin(S,n)` is unspecified; the Frenkel constraint fixes only the kinematic transverse subspace, not the spin dynamics or magnitude.

## 6. Assumptions, method and limitations

- **Method:** exact pointwise first-jet variation (`verify_material_connection.py`, 20 random Lorentz frames/connections), exact covariant identity checks, symbolic/reduced-component variation, and independent algebraic/numeric cross-checks.
- **Assumptions:** `(+---)`, metric-compatible torsion `Γ=Γ_LC+K`, `u²=1`, real spatial triad `e_i·e_j=-δ_ij`, U-05a contortion/Holst operator, compact support or closed manifold for integration by parts (not globally proven on bounded curved regions).
- **Not derived:** a full nonlinear curved Einstein–Cartan–Holst solution, boundary/junction stress, a unique fluid current completion, microscopic `H_spin`, or a generally covariant Noether/Belinfante theorem for the Weyssenhoff current.
- **Classification:** C15 geometry/variation formula **SYMBOLICALLY + NUMERICALLY VERIFIED** for the corrected formula; provisional v28 formula **FAILED**; C18 explicit EOM **CONDITIONALLY DERIVED** for the reference completion, not a complete v28 variational theory.

Evidence: `validation/MATERIAL_CONNECTION_CHECK.json`, `validation/TORSION_DOUBLE_COUNTING.json`, `validation/CARTAN_HOLST_VARIATION.json`, `validation/SPIN_MODELS.json`.
